# 冬至·饺子（`xmy_solstice_dumpling`）

| 项 | 内容 |
|---|---|
| 模板 ID | `xmy_solstice_dumpling` |
| 名称 | 冬至·饺子 |
| 分类 | 节日节气 |
| 主色 | `#06386A` |
| 适用 | 暖橘夜空 + 夹起的饺子插画，适合冬至习俗、节气科普与餐饮推文 |
| 风格 | 插画满版 |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/13674.html |
| 成品 HTML | `references/xmyeditor/html/xmy_solstice_dumpling.html` |
| 体量 | 32,422 字符 · 214 个 section · 0 张表 · 41 个 img · 6 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#06386A` | 14 | 文字×10 / 底色×4 |
| `#333333` | 12 | 文字×11 / 描边×1 |
| `#FFFFFF` | 11 | 底色×7 / 文字×4 |
| `#7BAFED` | 7 | 描边×7 |
| `#5891D6` | 6 | 底色×6 |
| `#ABCEF8` | 4 | 底色×4 |
| `#063869` | 2 | 底色×2 |
| `#CBE3FF` | 2 | 底色×2 |

## 结构大纲（按字号 ≥18px 的板块标题提取）

01. 人间小团圆
02. 冬至大如年
03. 冬至的来历
04. 冬至的习俗

## 套用方式

1. 读 `references/xmyeditor/html/xmy_solstice_dumpling.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
