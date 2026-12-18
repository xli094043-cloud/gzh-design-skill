#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""xmyeditor_sync.py — 从小墨鹰编辑器同步成品模板到 references/xmyeditor/

站点是 SPA，服务端不渲染正文，直接打官方接口：
    列表  POST https://wmapi.xmyeditor.com/api/template/lists   form: page, cateid
    详情  POST https://wmapi.xmyeditor.com/api/template/getinfo form: id

用法：
    python scripts/xmyeditor_sync.py --dry-run           # 只抓取与统计，不写盘
    python scripts/xmyeditor_sync.py                     # 按 REGISTRY 全量重抓并覆盖
    python scripts/xmyeditor_sync.py --ids 13674 13692   # 只重抓指定源 id
    python scripts/xmyeditor_sync.py --list 138 175      # 列出分类下候选（前 3 页）

规整六步（与 references/xmyeditor-index.md 描述一致）：
    1 只取 #xmyBackground 起的正文片段
    2 div → section
    3 属性白名单（只留 style/src/alt/colspan/rowspan/width/height + svg 必要属性）
    4 所有文本节点包 <span leaf="">
    5 剔除 position:fixed|absolute|sticky、float、display:grid、var(--x)
    6 img 补 max-width:100%;height:auto;display:block

维护提示：REGISTRY 是「源 id → 成品 slug」的唯一映射。新增模板时加一行，并在
references/xmyeditor-index.md 补表格行；改 slug 会让已有引用断链，不要随意改。
"""
import argparse
import html as H
import json
import os
import re
import subprocess
import sys
import urllib.parse
import urllib.request
from collections import Counter
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEST = os.path.join(ROOT, 'references', 'xmyeditor')
API_LIST = 'https://wmapi.xmyeditor.com/api/template/lists'
API_INFO = 'https://wmapi.xmyeditor.com/api/template/getinfo'
HEADERS = {
    'User-Agent': ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
                   '(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'),
    'Origin': 'https://www.xmyeditor.com',
    'X-Requested-With': 'XMLHttpRequest',
    'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8',
}

# 源 id: (slug, 中文名, 仓库分类, 适用场景, 风格)
REGISTRY = {
    '13674': ('xmy_solstice_dumpling', '冬至·饺子', '节日节气',
              '暖橘夜空 + 夹起的饺子插画，适合冬至习俗、节气科普与餐饮推文', '插画满版'),
    '13692': ('xmy_newyear_gala', '元旦·欢歌', '节日节气',
              '奶油底 + 彩旗与烟花小羊，适合元旦联欢、跨年祝福与活动通知', '插画满版'),
    '10120': ('xmy_summer_rural', '盛夏·三下乡', '活动营销',
              '浅蓝叶影与阳光，适合三下乡调研、暑期实践与青春主题纪实', '插画满版'),
    '13706': ('xmy_kids_family', '亲子·暖约', '活动营销',
              '奶油底 + 云朵与圆点几何，适合幼儿园亲子活动与家园共育', '几何云朵'),
    '13680': ('xmy_winter_research', '冬日·教研', '活动营销',
              '冰雪蓝 + 暖橙块面，适合教研活动纪实与校园一周动态', '块面几何'),
    '8645': ('xmy_crayon_youth', '蜡笔·绽放', '活动营销',
             '蜡笔涂鸦与纸飞机，适合青春活动、教育共育与轻快叙事', '蜡笔涂鸦'),
    '13633': ('xmy_party_annual', '党建·年度总结', '行业专业',
              '红金长城与光晕，适合党建工作总结、政务简报与主题教育', '红金庄重'),
    '13418': ('xmy_ai_classroom', 'AI·课堂', '行业专业',
              '薄荷青 + 屏幕与机械臂插画，适合 AI 教育、智慧课堂与科技资讯', '插画满版'),
    '4764': ('xmy_flu_guard', '流感·防护', '行业专业',
             '浅蓝网格与医护插画，适合流感预防、健康提示与门诊科普', '插画满版'),
    '5592': ('xmy_anti_fraud', '反诈·防线', '行业专业',
             '科技蓝 + 手机盾牌插画，适合反诈宣传、校园安全与知识科普', '插画满版'),
    '5791': ('xmy_snow_police', '扫雪·最美警', '行业专业',
             '砖墙雪景与民警插画，适合公安动态、扫雪除冰与一线纪实', '插画满版'),
    '13569': ('xmy_winter_essay', '冬有私语', '人文干货',
              '灰蓝撕纸纹 + 留白长句，适合散文随笔、年末记录与情绪叙事', '撕纸留白'),
    # ---- 思政教育（高校思政 / 党团 / 爱国主义 / 时政理论）----
    '4649': ('xmy_youth_newera', '争做新时代好青年', '思政教育',
             '青绿山水 + 行走青年插画，适合青年思政引领、主题教育与青春誓言', '扁平插画'),
    '11439': ('xmy_patriot_129', '铭记一二九·爱国约', '思政教育',
              '水彩长城 + 红绸号角剪影，适合一二九纪念、爱国主义教育与红色研学', '剪纸水彩'),
    '9785': ('xmy_may4_youth', '五四·青春之我', '思政教育',
             '红旗 + 号角与金色 54，适合五四青年节、青春榜样与团日活动', '扁平插画'),
    '5231': ('xmy_party_history_quiz', '党史知识问答', '思政教育',
              '红底信笺 + 星标标题，问答式交互排版，适合党史竞赛、思政测验与理论学习打卡', '红金信笺'),
    '5369': ('xmy_party_history_column', '党史学习专栏', '思政教育',
              '红旗号角 + 飞鸽光晕，适合党史学习专栏、红色故事连载与四史教育', '红金号角'),
    '10486': ('xmy_military_training', '军魂铸品格', '思政教育',
              '迷彩军帽 + 红绸与靶心，适合军训纪实、国防教育与征兵宣传', '扁平插画'),
    '6596': ('xmy_two_sessions', '学习贯彻两会精神', '思政教育',
             '红金穹顶 + 白鸽华表，适合两会精神学习、形势政策课与专题宣讲', '红金庄重'),
    '12889': ('xmy_integrity_bamboo', '清风润初心·廉洁', '思政教育',
              '水墨竹石 + 朱印留白，适合廉洁教育、党性修养与作风建设', '水墨留白'),
    '6443': ('xmy_party_day', '主题党日活动', '思政教育',
             '红金城市剪影 + 和平鸽，适合主题党日、支部活动与全会精神学习', '红金庄重'),
    '12022': ('xmy_volunteer_day', '青年志愿者服务日', '思政教育',
              '蓝天红马甲志愿者插画，适合志愿服务、学雷锋与文明实践', '扁平插画'),
    '12823': ('xmy_iron_soul_guard', '铁血铸魂·丹心卫国', '思政教育',
              '铁血军旅 + 红旗猎猎，适合国防教育、征兵宣传与军训动员', '红金庄重'),
    '5019': ('xmy_theme_education', '牢记使命·主题教育', '思政教育',
              '红金主视觉 + 党徽光晕，适合主题教育、中心组学习与专题党课', '红金庄重'),
    '11148': ('xmy_party_build_summary', '党建工作总结报告', '思政教育',
              '红金版式 + 数据块，适合党建工作总结、支部述职与年度汇报', '红金庄重'),
    '12661': ('xmy_party_flag_walk', '岁月映初心·党旗伴我行', '思政教育',
              '党旗 + 红色岁月意象，适合支部风采、党员故事与初心教育', '红金庄重'),
    '13032': ('xmy_national_day', '喜迎国庆·盛世欢歌', '思政教育',
              '中国红金 + 山河礼赞，适合国庆主题活动、爱国教育与节日庆典', '红金庄重'),
    '117': ('xmy_party_founding', '建党节·七一', '思政教育',
              '红船金徽，适合七一建党节、党史教育与主题党日', '红金庄重'),
    # ---- 校园育人 ----
    '13318': ('xmy_mind_relief', '给大学生的心理减负指南', '校园育人',
              '向日葵 + 便签信纸，适合心理健康教育、减压讲座与心理普查宣传', '暖黄插画'),
    '13313': ('xmy_book_encounter', '在书香里重逢滚烫年华', '校园育人',
              '书页与光影，适合读书节、书香校园与好书推荐', '暖调书页'),
    '6703': ('xmy_training_graduation', '培训结业汇报', '校园育人',
              '淡蓝几何 + 圆点圈层，适合培训结业、入学教育与成果汇报', '几何简约'),
    '13213': ('xmy_honor_harvest', '喜获硕果·同心笃行', '校园育人',
              '红金礼花与绸光，适合表彰大会、喜报战报与年度成果', '红金礼花'),
    # ---- 通知安全 ----
    '13640': ('xmy_newyear_notice', '元旦放假通知', '通知安全',
              '红底手绘羊 + 日历，适合放假通知、温馨提示与节日值班安排', '手绘喜庆'),
    '13720': ('xmy_cold_safety', '低温冰冻天气安全提示', '通知安全',
              '冰雪蓝 + 警示图形，适合极端天气预案、寒潮提示与校园安全', '冰雪警示'),
    '8402': ('xmy_law_first_class', '开学法制第一课', '通知安全',
              '法治蓝 + 校园场景，适合法治教育、开学第一课与安全宣讲', '法治蓝调'),
    # ---- 行业专业 ----
    '12818': ('xmy_tech_newera', '智启时代新篇', '行业专业',
              '蓝紫渐变城市 + 数据网络，适合科技前沿、数字化建设与产业观察', '科技渐变'),
    '13429': ('xmy_ai_teaching', 'AI 如何重塑日常教学', '行业专业',
              '浅绿科技 + 教学场景，适合 AI 教育、教研创新与智慧校园', '科技插画'),
    '7069': ('xmy_health_class', '健康知识·科普课堂', '行业专业',
              '医护绿蓝 + 科普卡片，适合健康知识、疾病预防与校园卫生', '医护科普'),
    '9418': ('xmy_community_snow', '社区清雪志愿服务', '行业专业',
              '雪景社区 + 志愿红，适合社区服务、扫雪除冰与文明实践', '雪景插画'),
    # ---- 人文干货 ----
    '13614': ('xmy_year_end_notes', '记下这一年细碎的朝夕', '人文干货',
              '奶油手账 + 纸飞机，适合年末总结、个人记录与成长复盘', '手账奶油'),
    '13712': ('xmy_year_letter', '岁末信笺·写给时光', '人文干货',
              '信笺与暖光，适合年末致信、回顾与祝福长文', '信笺暖光'),
    '13572': ('xmy_blank_space', '留一点空白 给生活余地', '人文干货',
              '极简留白 + 细线，适合生活随笔、慢生活与情绪表达', '极简留白'),
}

VOID = {'img', 'br', 'hr', 'input', 'source', 'path', 'polygon', 'circle', 'rect',
        'line', 'stop', 'use', 'ellipse'}
TAG_MAP = {'div': 'section'}
ATTR_KEEP = {'style', 'src', 'alt', 'colspan', 'rowspan', 'width', 'height'}
SVG_ATTR_KEEP = {'viewbox', 'fill', 'stroke', 'd', 'points', 'transform', 'opacity',
                 'cx', 'cy', 'r', 'x', 'y', 'x1', 'y1', 'x2', 'y2', 'rx', 'ry',
                 'gradientunits', 'offset', 'stop-color', 'stop-opacity',
                 'stroke-width', 'stroke-linecap', 'stroke-linejoin', 'fill-rule',
                 'clip-rule', 'fill-opacity', 'stroke-opacity', 'font-size',
                 'text-anchor', 'xmlns', 'xlink:href', 'href', 'preserveaspectratio'}
SVG_TAGS = {'svg', 'g', 'path', 'polygon', 'circle', 'rect', 'line', 'stop', 'use',
            'lineargradient', 'radialgradient', 'ellipse'}
BAD_STYLE = [
    (re.compile(r'position\s*:\s*(fixed|absolute|sticky)\s*;?', re.I), ''),
    (re.compile(r'float\s*:\s*(left|right|none)\s*;?', re.I), ''),
    (re.compile(r'display\s*:\s*grid\s*;?', re.I), ''),
    (re.compile(r'var\(\s*--[^)]*\)', re.I), ''),
]
CJK = '\u4e00-\u9fa5'
# 中文语境：汉字 + 中文标点。半角标点只要贴着其中任一侧就转全角。
ZH = CJK + '，。！？：；、》《”“‘’（）…—～·'
FW = {',': '，', '.': '。', '!': '！', '?': '？', ':': '：', ';': '；',
      '(': '（', ')': '）'}
# 模板自带的素材使用说明块（不是正文，入库前整块剔除）
NOTE_MARKS = ('使用说明', '小墨鹰编辑器', 'CCO无版权图', '会员可商用', '获取更多精彩资讯')


# ---------------------------------------------------------------- 抓取
def post(url, data, referer):
    body = urllib.parse.urlencode(data).encode()
    req = urllib.request.Request(url, data=body, headers=dict(HEADERS, Referer=referer))
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode('utf-8'))


def fetch_list(page, cateid=''):
    js = post(API_LIST, {'page': page, 'cateid': cateid},
              'https://www.xmyeditor.com/fulltemplate/')
    data = js.get('data') or {}
    return data.get('list') or data.get('data') or []


def fetch_one(tid):
    js = post(API_INFO, {'id': tid}, f'https://www.xmyeditor.com/tplinfo/{tid}.html')
    data = js.get('data') or {}
    code = data.get('code') or ''
    if not code:
        raise RuntimeError(f'getinfo 未返回正文（{js.get("msg")}）')
    return code, data


# ---------------------------------------------------------------- 规整
def clean_style(style):
    if not style:
        return style
    s = style
    for pat, rep in BAD_STYLE:
        s = pat.sub(rep, s)
    return re.sub(r';\s*;+', ';', s).strip()


def fullwidth(text):
    """把贴着中文语境的半角标点转全角，避开英文、数字、URL。"""
    for half, full in FW.items():
        text = re.sub(f'([{ZH}])\\{half}', lambda m, f=full: m.group(1) + f, text)
        text = re.sub(f'\\{half}([{ZH}])', lambda m, f=full: f + m.group(1), text)
    # 英文直引号：成对的先转，剩下的按语境补
    if '"' in text or "'" in text:
        text = re.sub(r'"([^"<>]{1,80})"', lambda m: '“' + m.group(1) + '”', text)
        text = re.sub(r"(?<![A-Za-z0-9])'([^'<>\n]{1,60})'(?![A-Za-z0-9])",
                      lambda m: '‘' + m.group(1) + '’', text)
        text = re.sub(f'(?<=[{ZH}])"', '”', text)
        text = re.sub(f'"(?=[{ZH}])', '“', text)
        text = re.sub(f"(?<=[{ZH}])'", '’', text)
        text = re.sub(f"'(?=[{ZH}])", '‘', text)
    return text


def strip_notes(src):
    """删掉模板自带的「使用说明 / 素材版权 / 扫码关注」块：整块上提到最外层独生 section 再摘除。"""
    for _ in range(6):
        if not any(k in src for k in NOTE_MARKS):
            break
        spans, stack = {}, []
        for m in re.finditer(r'<section\b[^>]*>|</section>', src):
            if m.group(0).startswith('</'):
                if stack:
                    s = stack.pop()
                    spans[s] = m.end()
            else:
                stack.append(m.start())
        nodes = sorted(((s, e) for s, e in spans.items()))
        texts = {s: re.sub(r'<[^>]+>', '', src[s:e]).strip() for s, e in nodes}

        def parent_of(start):
            cands = [(s, e) for s, e in nodes if s < start < e]
            return max(cands, key=lambda x: x[0]) if cands else None

        # 取「最小的、含标记的」section 作为删除起点
        cands = [(s, e) for s, e in nodes if any(k in texts[s] for k in NOTE_MARKS)]
        target = min(cands, key=lambda x: x[1] - x[0]) if cands else None
        while target:
            p = parent_of(target[0])
            if p and texts.get(p[0], '') == texts[target[0]]:
                target = p
            else:
                break
        if not target:
            break
        src = src[:target[0]] + src[target[1]:]
    return src


def extract_body(src):
    m = re.search(r'<div[^>]*id="xmyBackground"[^>]*>', src, re.I)
    return src[m.start():] if m else src


class Normalizer(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.stack, self.stats = [], [], {'div': 0, 'img': 0, 'svg': 0}

    def _attrs(self, tag, attrs):
        keep = ATTR_KEEP | (SVG_ATTR_KEEP if tag in SVG_TAGS else set())
        out = []
        for k, v in attrs:
            lk = k.lower()
            if lk not in keep or v is None:
                continue
            if lk == 'style':
                v = clean_style(v)
                if not v:
                    continue
            out.append((k, v))
        if tag == 'img':
            style = dict(out).get('style', '')
            if 'max-width' not in style:
                style = (style.rstrip(';') + ';' if style else '') + \
                        'max-width:100%;height:auto;display:block'
                out = [(k, v) for k, v in out if k != 'style'] + [('style', style)]
        return out

    @staticmethod
    def _emit(tag, attrs):
        return f'<{tag}' + ''.join(
            f' {k}="{H.escape(str(v), quote=True)}"' for k, v in attrs) + '>'

    def handle_starttag(self, tag, attrs):
        raw = tag.lower()
        t = TAG_MAP.get(raw, raw)
        if raw == 'div':
            self.stats['div'] += 1
        if t == 'img':
            self.stats['img'] += 1
        if t == 'svg':
            self.stats['svg'] += 1
        self.out.append(self._emit(t, self._attrs(raw, attrs)))
        if raw not in VOID:
            self.stack.append(t)

    def handle_startendtag(self, tag, attrs):
        raw = tag.lower()
        self.out.append(self._emit(raw, self._attrs(raw, attrs)))

    def handle_endtag(self, tag):
        t = TAG_MAP.get(tag.lower(), tag.lower())
        if t in VOID:
            return
        if self.stack and self.stack[-1] == t:
            self.stack.pop()
            self.out.append(f'</{t}>')
        elif t in self.stack:
            while self.stack:
                top = self.stack.pop()
                self.out.append(f'</{top}>')
                if top == t:
                    break

    def handle_data(self, data):
        if not data:
            return
        if not data.strip():
            self.out.append(data)
            return
        self.out.append(f'<span leaf="">{H.escape(fullwidth(data), quote=False)}</span>')

    def result(self):
        return re.sub(r'\n{3,}', '\n\n', ''.join(self.out)).strip()


def normalize(src):
    p = Normalizer()
    p.feed(extract_body(src))
    p.close()
    return strip_notes(p.result()), p.stats


# ---------------------------------------------------------------- 统计与说明文件
HEX = re.compile(r'#([0-9A-Fa-f]{6}|[0-9A-Fa-f]{3})\b')


def palette(src):
    cnt, use = Counter(), {}
    for m in re.finditer(r'(background(?:-color)?|(?<![-a-z])color|border(?:-[a-z]+)?(?:-color)?)'
                         r'\s*:\s*([^;"\']*)', src):
        kind = m.group(1)
        where = '底色' if kind.startswith('background') else ('文字' if kind == 'color' else '描边')
        for h in HEX.findall(m.group(2)):
            c = '#' + h.upper()
            if len(c) == 4:
                c = '#' + ''.join(x * 2 for x in c[1:])
            cnt[c] += 1
            use.setdefault(c, Counter())[where] += 1
    rows = [f'| `{c}` | {n} | ' + ' / '.join(f'{k}×{v}' for k, v in use[c].most_common()) + ' |'
            for c, n in cnt.most_common(8)]

    def vivid(c):
        r, g, b = int(c[1:3], 16), int(c[3:5], 16), int(c[5:7], 16)
        return max(r, g, b) - min(r, g, b) >= 24 and max(r, g, b) >= 60

    # 主色优先取「文字/描边」里的高频彩色，插画装饰色不当主色
    def ink(c):
        u = use.get(c, Counter())
        return u.get('文字', 0) * 2 + u.get('描边', 0)

    ordered = sorted(cnt, key=lambda c: (-ink(c), -cnt[c]))
    main = next((c for c in ordered if vivid(c) and ink(c) > 0), None) \
        or next((c for c in ordered if vivid(c)), '#333333')
    return rows, main


def outline(src, limit=8):
    hits, seen = [], set()
    for m in re.finditer(r'font-size:\s*(\d+(?:\.\d+)?)px', src):
        if float(m.group(1)) < 18:
            continue
        t = re.search(r'<span leaf="">([^<]{2,30})</span>', src[m.end():m.end() + 500])
        if t and t.group(1).strip() not in seen:
            txt = t.group(1).strip()
            if re.search(f'[{CJK}]', txt):
                seen.add(txt)
                hits.append(txt)
        if len(hits) >= limit:
            break
    return hits


MD = """# {name}（`{slug}`）

| 项 | 内容 |
|---|---|
| 模板 ID | `{slug}` |
| 名称 | {name} |
| 分类 | {cate} |
| 主色 | `{main}` |
| 适用 | {scene} |
| 风格 | {style} |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/{sid}.html |
| 成品 HTML | `references/xmyeditor/html/{slug}.html` |
| 体量 | {chars:,} 字符 · {secs} 个 section · {tables} 张表 · {imgs} 个 img · {bgs} 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
{rows}

## 结构大纲（按字号 ≥18px 的板块标题提取）

{outline}

## 套用方式

1. 读 `references/xmyeditor/html/{slug}.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
"""


def write_one(sid, meta, raw, dry):
    slug, name, cate, scene, style = meta
    src, stats = normalize(raw)
    rows, main = palette(src)
    items = outline(src)
    md = MD.format(name=name, slug=slug, cate=cate, main=main, scene=scene, style=style,
                   sid=sid, chars=len(src), secs=src.count('<section'),
                   tables=src.count('<table'), imgs=src.count('<img'),
                   bgs=len(re.findall(r'background[^;]*url\(', src)),
                   rows='\n'.join(rows),
                   outline='\n'.join(f'{i:02d}. {t}' for i, t in enumerate(items, 1))
                   or '以整版插画分块，标题集中在封面与转场，无固定小节名。')
    if not dry:
        os.makedirs(os.path.join(DEST, 'html'), exist_ok=True)
        with open(os.path.join(DEST, 'html', f'{slug}.html'), 'w', encoding='utf-8') as f:
            f.write(src + '\n')
        with open(os.path.join(DEST, f'{slug}.md'), 'w', encoding='utf-8') as f:
            f.write(md)
    return len(src), stats


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--ids', nargs='*')
    ap.add_argument('--list', nargs='*', help='列出分类下的模板 id 与标题')
    args = ap.parse_args()

    if args.list is not None:
        for cateid in args.list:
            seen = set()
            for page in range(1, 4):
                for it in fetch_list(page, cateid):
                    tid = str(it.get('id'))
                    if tid not in seen:
                        seen.add(tid)
                        print(tid, it.get('title'))
        return

    targets = args.ids or list(REGISTRY)
    ok = fail = 0
    for sid in targets:
        meta = REGISTRY.get(str(sid))
        if not meta:
            print(f'SKIP {sid}：REGISTRY 未登记，先 --list 找到它再补 REGISTRY')
            continue
        try:
            raw, data = fetch_one(sid)
            size, stats = write_one(str(sid), meta, raw, args.dry_run)
            print(f'OK   {sid} {meta[0]} {size} 字符 · div→section {stats["div"]} · img {stats["img"]}')
            ok += 1
        except Exception as e:
            print(f'FAIL {sid}: {e}')
            fail += 1

    if not args.dry_run:
        script = os.path.join(ROOT, 'scripts', 'validate_gzh_html.py')
        if os.path.exists(script):
            for sid in targets:
                meta = REGISTRY.get(str(sid))
                if meta and subprocess.call(
                        [sys.executable, script, os.path.join(DEST, 'html', f'{meta[0]}.html')],
                        stdout=subprocess.DEVNULL) != 0:
                    print(f'⚠️  validate 未通过：{meta[0]}')
                    fail += 1
    print(f'\n完成：ok={ok} fail={fail}')


if __name__ == '__main__':
    main()
