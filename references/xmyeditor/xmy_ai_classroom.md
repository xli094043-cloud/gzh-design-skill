# AI·课堂（`xmy_ai_classroom`）

| 项 | 内容 |
|---|---|
| 模板 ID | `xmy_ai_classroom` |
| 名称 | AI·课堂 |
| 分类 | 行业专业 |
| 主色 | `#0196B1` |
| 适用 | 薄荷青 + 屏幕与机械臂插画，适合 AI 教育、智慧课堂与科技资讯 |
| 风格 | 插画满版 |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/13418.html |
| 成品 HTML | `references/xmyeditor/html/xmy_ai_classroom.html` |
| 体量 | 29,615 字符 · 198 个 section · 0 张表 · 34 个 img · 3 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#606060` | 14 | 文字×13 / 描边×1 |
| `#0196B1` | 13 | 文字×11 / 描边×2 |
| `#75C9CC` | 12 | 底色×8 / 描边×4 |
| `#FFFFFF` | 7 | 底色×7 |
| `#FDFCFB` | 1 | 底色×1 |
| `#61B5B5` | 1 | 描边×1 |
| `#FFD882` | 1 | 文字×1 |

## 结构大纲（按字号 ≥18px 的板块标题提取）

01. AI赋能课堂
02. 智启教学新篇
03. 备课革命
04. 课堂互动

## 套用方式

1. 读 `references/xmyeditor/html/xmy_ai_classroom.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
