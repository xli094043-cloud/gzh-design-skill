# 党史学习专栏（`xmy_party_history_column`）

| 项 | 内容 |
|---|---|
| 模板 ID | `xmy_party_history_column` |
| 名称 | 党史学习专栏 |
| 分类 | 思政教育 |
| 主色 | `#F16353` |
| 适用 | 红旗号角 + 飞鸽光晕，适合党史学习专栏、红色故事连载与四史教育 |
| 风格 | 红金号角 |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/5369.html |
| 成品 HTML | `references/xmyeditor/html/xmy_party_history_column.html` |
| 体量 | 45,138 字符 · 307 个 section · 0 张表 · 60 个 img · 10 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#ED321D` | 16 | 底色×12 / 描边×3 / 文字×1 |
| `#FFFFFF` | 14 | 底色×7 / 文字×7 |
| `#FFBC21` | 11 | 底色×10 / 描边×1 |
| `#FFF7E8` | 7 | 底色×7 |
| `#F16353` | 6 | 描边×6 |
| `#FFF9EE` | 6 | 底色×6 |
| `#FFBC22` | 6 | 底色×6 |
| `#FFFEFD` | 5 | 底色×5 |

## 结构大纲（按字号 ≥18px 的板块标题提取）

01. 党史学习
02. 党史基本知识
03. 党史教育意义
04. 党史教育重点

## 套用方式

1. 读 `references/xmyeditor/html/xmy_party_history_column.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
