# 元旦·欢歌（`xmy_newyear_gala`）

| 项 | 内容 |
|---|---|
| 模板 ID | `xmy_newyear_gala` |
| 名称 | 元旦·欢歌 |
| 分类 | 节日节气 |
| 主色 | `#F4571F` |
| 适用 | 奶油底 + 彩旗与烟花小羊，适合元旦联欢、跨年祝福与活动通知 |
| 风格 | 插画满版 |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/13692.html |
| 成品 HTML | `references/xmyeditor/html/xmy_newyear_gala.html` |
| 体量 | 29,617 字符 · 212 个 section · 0 张表 · 40 个 img · 2 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#FFFFFF` | 28 | 底色×20 / 文字×8 |
| `#F4571F` | 21 | 描边×15 / 底色×4 / 文字×2 |
| `#333333` | 12 | 文字×11 / 描边×1 |
| `#F3571E` | 3 | 底色×3 |
| `#F45720` | 3 | 底色×3 |
| `#FEEED4` | 2 | 底色×2 |
| `#E73C1D` | 1 | 文字×1 |

## 结构大纲（按字号 ≥18px 的板块标题提取）

01. 逐光赴新岁
02. 元旦联欢晚会精彩上线
03. 光影交织 共启新章
04. 元旦快乐
05. 欢歌笑语 凝聚温暖

## 套用方式

1. 读 `references/xmyeditor/html/xmy_newyear_gala.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
