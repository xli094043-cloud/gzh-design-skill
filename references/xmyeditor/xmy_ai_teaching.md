# AI 如何重塑日常教学（`xmy_ai_teaching`）

| 项 | 内容 |
|---|---|
| 模板 ID | `xmy_ai_teaching` |
| 名称 | AI 如何重塑日常教学 |
| 分类 | 行业专业 |
| 主色 | `#136D42` |
| 适用 | 浅绿科技 + 教学场景，适合 AI 教育、教研创新与智慧校园 |
| 风格 | 科技插画 |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/13429.html |
| 成品 HTML | `references/xmyeditor/html/xmy_ai_teaching.html` |
| 体量 | 25,465 字符 · 175 个 section · 0 张表 · 28 个 img · 1 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#136D42` | 12 | 描边×12 |
| `#2D7D56` | 10 | 文字×6 / 底色×4 |
| `#FFFFFF` | 8 | 底色×7 / 文字×1 |
| `#333333` | 8 | 文字×8 |
| `#96BE52` | 6 | 底色×6 |
| `#54A57B` | 6 | 底色×6 |
| `#FDD333` | 3 | 底色×3 |
| `#F6BB23` | 3 | 底色×3 |

## 结构大纲（按字号 ≥18px 的板块标题提取）

01. 智教相伴启新程
02. AI正在成为课堂标配
03. AI如何解决日常教学
04. 设计师 | 杨辉

## 套用方式

1. 读 `references/xmyeditor/html/xmy_ai_teaching.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
