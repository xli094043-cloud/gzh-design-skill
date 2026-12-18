# 开学法制第一课（`xmy_law_first_class`）

| 项 | 内容 |
|---|---|
| 模板 ID | `xmy_law_first_class` |
| 名称 | 开学法制第一课 |
| 分类 | 通知安全 |
| 主色 | `#4E9FE1` |
| 适用 | 法治蓝 + 校园场景，适合法治教育、开学第一课与安全宣讲 |
| 风格 | 法治蓝调 |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/8402.html |
| 成品 HTML | `references/xmyeditor/html/xmy_law_first_class.html` |
| 体量 | 34,108 字符 · 254 个 section · 0 张表 · 27 个 img · 7 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#4173A8` | 24 | 底色×23 / 描边×1 |
| `#FFFFFF` | 11 | 底色×11 |
| `#B1D7FE` | 10 | 底色×10 |
| `#4E9FE1` | 3 | 描边×3 |
| `#4173A6` | 3 | 描边×3 |
| `#D4FCFE` | 2 | 底色×2 |
| `#FFF9D9` | 2 | 底色×2 |
| `#F2FBFF` | 1 | 底色×1 |

## 结构大纲（按字号 ≥18px 的板块标题提取）

01. 法治进校园
02. 安全伴我行
03. 法治宣传进校园
04. 设计师 | 李富贵

## 套用方式

1. 读 `references/xmyeditor/html/xmy_law_first_class.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
