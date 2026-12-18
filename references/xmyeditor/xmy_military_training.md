# 军魂铸品格（`xmy_military_training`）

| 项 | 内容 |
|---|---|
| 模板 ID | `xmy_military_training` |
| 名称 | 军魂铸品格 |
| 分类 | 思政教育 |
| 主色 | `#657C4E` |
| 适用 | 迷彩军帽 + 红绸与靶心，适合军训纪实、国防教育与征兵宣传 |
| 风格 | 扁平插画 |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/10486.html |
| 成品 HTML | `references/xmyeditor/html/xmy_military_training.html` |
| 体量 | 24,406 字符 · 178 个 section · 0 张表 · 36 个 img · 1 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#000000` | 11 | 文字×11 |
| `#7BAD72` | 9 | 底色×9 |
| `#FFFFFF` | 6 | 底色×4 / 文字×2 |
| `#668736` | 3 | 描边×3 |
| `#7BAC72` | 3 | 底色×2 / 文字×1 |
| `#657C4E` | 2 | 文字×2 |
| `#FED24F` | 2 | 底色×2 |
| `#F8F5C2` | 1 | 底色×1 |

## 结构大纲（按字号 ≥18px 的板块标题提取）

01. 军魂铸品格
02. 青春有担当
03. 设计师 | 木木

## 套用方式

1. 读 `references/xmyeditor/html/xmy_military_training.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
