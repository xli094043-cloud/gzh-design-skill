# 建党节·七一（`xmy_party_founding`）

| 项 | 内容 |
|---|---|
| 模板 ID | `xmy_party_founding` |
| 名称 | 建党节·七一 |
| 分类 | 思政教育 |
| 主色 | `#FEB953` |
| 适用 | 红船金徽，适合七一建党节、党史教育与主题党日 |
| 风格 | 红金庄重 |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/117.html |
| 成品 HTML | `references/xmyeditor/html/xmy_party_founding.html` |
| 体量 | 19,797 字符 · 148 个 section · 0 张表 · 10 个 img · 1 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#FFFFFF` | 4 | 文字×4 |
| `#FEB953` | 2 | 描边×1 / 底色×1 |
| `#CF201B` | 1 | 底色×1 |

## 结构大纲（按字号 ≥18px 的板块标题提取）

01. 建党节相关活动
02. 节日历史
03. 最后说一句：党生日快乐

## 套用方式

1. 读 `references/xmyeditor/html/xmy_party_founding.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
