# 蜡笔·绽放（`xmy_crayon_youth`）

| 项 | 内容 |
|---|---|
| 模板 ID | `xmy_crayon_youth` |
| 名称 | 蜡笔·绽放 |
| 分类 | 活动营销 |
| 主色 | `#FFC95C` |
| 适用 | 蜡笔涂鸦与纸飞机，适合青春活动、教育共育与轻快叙事 |
| 风格 | 蜡笔涂鸦 |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/8645.html |
| 成品 HTML | `references/xmyeditor/html/xmy_crayon_youth.html` |
| 体量 | 37,213 字符 · 221 个 section · 0 张表 · 64 个 img · 4 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#FFC95C` | 3 | 描边×2 / 文字×1 |
| `#6B97C8` | 2 | 文字×2 |
| `#FFFFE8` | 1 | 描边×1 |

## 结构大纲（按字号 ≥18px 的板块标题提取）

01. 携手赴秋约
02. 共育护成长

## 套用方式

1. 读 `references/xmyeditor/html/xmy_crayon_youth.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
