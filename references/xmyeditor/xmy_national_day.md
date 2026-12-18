# 喜迎国庆·盛世欢歌（`xmy_national_day`）

| 项 | 内容 |
|---|---|
| 模板 ID | `xmy_national_day` |
| 名称 | 喜迎国庆·盛世欢歌 |
| 分类 | 思政教育 |
| 主色 | `#C00E0E` |
| 适用 | 中国红金 + 山河礼赞，适合国庆主题活动、爱国教育与节日庆典 |
| 风格 | 红金庄重 |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/13032.html |
| 成品 HTML | `references/xmyeditor/html/xmy_national_day.html` |
| 体量 | 65,037 字符 · 382 个 section · 0 张表 · 75 个 img · 3 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#FFFFFF` | 31 | 文字×28 / 底色×3 |
| `#C00E0E` | 25 | 底色×14 / 描边×8 / 文字×3 |
| `#FDEFC8` | 13 | 底色×13 |
| `#333333` | 11 | 文字×11 |
| `#1A1A1A` | 10 | 文字×10 |
| `#FFDA72` | 7 | 底色×7 |
| `#000000` | 4 | 文字×4 |
| `#F5431B` | 4 | 底色×4 |

## 结构大纲（按字号 ≥18px 的板块标题提取）

01. 盛世华诞
02. 国庆节
03. 放假通知
04. 七十七载峥嵘路
05. 万家灯火映初心

## 套用方式

1. 读 `references/xmyeditor/html/xmy_national_day.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
