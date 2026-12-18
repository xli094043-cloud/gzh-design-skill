# 牢记使命·主题教育（`xmy_theme_education`）

| 项 | 内容 |
|---|---|
| 模板 ID | `xmy_theme_education` |
| 名称 | 牢记使命·主题教育 |
| 分类 | 思政教育 |
| 主色 | `#FFD440` |
| 适用 | 红金主视觉 + 党徽光晕，适合主题教育、中心组学习与专题党课 |
| 风格 | 红金庄重 |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/5019.html |
| 成品 HTML | `references/xmyeditor/html/xmy_theme_education.html` |
| 体量 | 46,470 字符 · 405 个 section · 0 张表 · 49 个 img · 1 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#E64136` | 49 | 底色×48 / 描边×1 |
| `#FFC1BD` | 21 | 底色×17 / 描边×4 |
| `#FFDA60` | 20 | 底色×19 / 描边×1 |
| `#FFD440` | 20 | 描边×12 / 底色×8 |
| `#FFFFFF` | 10 | 底色×10 |
| `#FFEEED` | 7 | 底色×7 |
| `#D3D3D3` | 3 | 描边×2 / 底色×1 |
| `#333333` | 1 | 文字×1 |

## 结构大纲（按字号 ≥18px 的板块标题提取）

01. 不忘初心赴前程
02. 前言
03. 工作督办会
04. 主题教育工作
05. 工作会议精神

## 套用方式

1. 读 `references/xmyeditor/html/xmy_theme_education.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
