# 清风润初心·廉洁（`xmy_integrity_bamboo`）

| 项 | 内容 |
|---|---|
| 模板 ID | `xmy_integrity_bamboo` |
| 名称 | 清风润初心·廉洁 |
| 分类 | 思政教育 |
| 主色 | `#406F5F` |
| 适用 | 水墨竹石 + 朱印留白，适合廉洁教育、党性修养与作风建设 |
| 风格 | 水墨留白 |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/12889.html |
| 成品 HTML | `references/xmyeditor/html/xmy_integrity_bamboo.html` |
| 体量 | 39,742 字符 · 265 个 section · 0 张表 · 32 个 img · 6 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#000000` | 26 | 文字×26 |
| `#4B7260` | 8 | 底色×8 |
| `#C5E3D7` | 7 | 底色×7 |
| `#FFFFFF` | 5 | 底色×4 / 文字×1 |
| `#406F5F` | 4 | 描边×4 |
| `#BCD9D7` | 3 | 底色×3 |
| `#476B5D` | 2 | 描边×2 |
| `#729986` | 2 | 底色×2 |

## 结构大纲（按字号 ≥18px 的板块标题提取）

01. 理解廉洁文化的深层内核
02. 探索宣传教育的路径

## 套用方式

1. 读 `references/xmyeditor/html/xmy_integrity_bamboo.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
