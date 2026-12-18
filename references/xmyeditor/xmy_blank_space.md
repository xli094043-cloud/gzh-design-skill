# 留一点空白 给生活余地（`xmy_blank_space`）

| 项 | 内容 |
|---|---|
| 模板 ID | `xmy_blank_space` |
| 名称 | 留一点空白 给生活余地 |
| 分类 | 人文干货 |
| 主色 | `#F8EEE0` |
| 适用 | 极简留白 + 细线，适合生活随笔、慢生活与情绪表达 |
| 风格 | 极简留白 |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/13572.html |
| 成品 HTML | `references/xmyeditor/html/xmy_blank_space.html` |
| 体量 | 26,093 字符 · 156 个 section · 0 张表 · 8 个 img · 5 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#463B2F` | 31 | 底色×12 / 文字×11 / 描边×8 |
| `#000000` | 8 | 底色×8 |
| `#606060` | 7 | 文字×7 |
| `#FFF9F3` | 4 | 底色×4 |
| `#FFF6EB` | 3 | 底色×3 |
| `#F8EEE0` | 3 | 底色×3 |
| `#F7EDDF` | 2 | 底色×2 |
| `#FFFAF4` | 1 | 底色×1 |

## 结构大纲（按字号 ≥18px 的板块标题提取）

01. 留一点空白
02. 留白处，自有天地
03. 留白 是给生活腾出呼吸的余地
04. 留白 是给关系留出亲密的距离
05. 留白，是给成长留出试错的空间

## 套用方式

1. 读 `references/xmyeditor/html/xmy_blank_space.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
