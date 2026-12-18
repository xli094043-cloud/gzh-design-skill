# 社区清雪志愿服务（`xmy_community_snow`）

| 项 | 内容 |
|---|---|
| 模板 ID | `xmy_community_snow` |
| 名称 | 社区清雪志愿服务 |
| 分类 | 行业专业 |
| 主色 | `#ACD7FD` |
| 适用 | 雪景社区 + 志愿红，适合社区服务、扫雪除冰与文明实践 |
| 风格 | 雪景插画 |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/9418.html |
| 成品 HTML | `references/xmyeditor/html/xmy_community_snow.html` |
| 体量 | 23,108 字符 · 163 个 section · 0 张表 · 29 个 img · 4 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#ACD7FD` | 7 | 描边×7 |
| `#FFFFFF` | 6 | 底色×6 |
| `#FFBC9B` | 4 | 底色×4 |
| `#88C6FC` | 4 | 底色×4 |
| `#AEBAFF` | 4 | 底色×4 |
| `#B5BAFE` | 4 | 底色×4 |
| `#FFE4C9` | 3 | 底色×3 |
| `#86C6FB` | 3 | 底色×3 |

## 结构大纲（按字号 ≥18px 的板块标题提取）

01. 清除冰雪“有速度”
02. 守护民生“有温度”
03. 破冰除雪暖民心

## 套用方式

1. 读 `references/xmyeditor/html/xmy_community_snow.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
