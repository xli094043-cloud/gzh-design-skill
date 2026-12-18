# 在书香里重逢滚烫年华（`xmy_book_encounter`）

| 项 | 内容 |
|---|---|
| 模板 ID | `xmy_book_encounter` |
| 名称 | 在书香里重逢滚烫年华 |
| 分类 | 校园育人 |
| 主色 | `#5EC5EA` |
| 适用 | 书页与光影，适合读书节、书香校园与好书推荐 |
| 风格 | 暖调书页 |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/13313.html |
| 成品 HTML | `references/xmyeditor/html/xmy_book_encounter.html` |
| 体量 | 19,148 字符 · 138 个 section · 0 张表 · 25 个 img · 3 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#34363C` | 10 | 文字×10 |
| `#A8E5FF` | 8 | 底色×8 |
| `#FFFFFF` | 6 | 底色×6 |
| `#606060` | 6 | 文字×6 |
| `#E3F5FF` | 4 | 底色×4 |
| `#5EC5EA` | 2 | 描边×2 |
| `#F9FEFF` | 1 | 底色×1 |
| `#D2EFFF` | 1 | 描边×1 |

## 结构大纲（按字号 ≥18px 的板块标题提取）

01. 青大校园读书会
02. 以书为笺，写下青春的注脚
03. 以声会友，听见灵魂的共振

## 套用方式

1. 读 `references/xmyeditor/html/xmy_book_encounter.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
