# 争做新时代好青年（`xmy_youth_newera`）

| 项 | 内容 |
|---|---|
| 模板 ID | `xmy_youth_newera` |
| 名称 | 争做新时代好青年 |
| 分类 | 思政教育 |
| 主色 | `#FE6557` |
| 适用 | 青绿山水 + 行走青年插画，适合青年思政引领、主题教育与青春誓言 |
| 风格 | 扁平插画 |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/4649.html |
| 成品 HTML | `references/xmyeditor/html/xmy_youth_newera.html` |
| 体量 | 37,193 字符 · 266 个 section · 0 张表 · 59 个 img · 2 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#FF5E4C` | 15 | 底色×12 / 描边×2 / 文字×1 |
| `#FFFFFF` | 11 | 底色×11 |
| `#FE6557` | 6 | 描边×6 |
| `#FFC691` | 5 | 描边×5 |
| `#FF8274` | 5 | 描边×3 / 底色×2 |
| `#FFEBD8` | 4 | 底色×4 |
| `#FFC4C6` | 4 | 底色×4 |
| `#FEE080` | 4 | 底色×3 / 描边×1 |

## 结构大纲（按字号 ≥18px 的板块标题提取）

01. 青春瞩目放光彩
02. 争做新时代
03. 彰显青春活力

## 套用方式

1. 读 `references/xmyeditor/html/xmy_youth_newera.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
