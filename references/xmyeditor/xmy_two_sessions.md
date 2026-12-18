# 学习贯彻两会精神（`xmy_two_sessions`）

| 项 | 内容 |
|---|---|
| 模板 ID | `xmy_two_sessions` |
| 名称 | 学习贯彻两会精神 |
| 分类 | 思政教育 |
| 主色 | `#FEB953` |
| 适用 | 红金穹顶 + 白鸽华表，适合两会精神学习、形势政策课与专题宣讲 |
| 风格 | 红金庄重 |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/6596.html |
| 成品 HTML | `references/xmyeditor/html/xmy_two_sessions.html` |
| 体量 | 31,434 字符 · 231 个 section · 0 张表 · 42 个 img · 4 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#FEB953` | 23 | 底色×15 / 描边×8 |
| `#CF201B` | 13 | 底色×9 / 描边×4 |
| `#EF2621` | 8 | 底色×7 / 描边×1 |
| `#FBAF4F` | 8 | 底色×8 |
| `#FFFFFF` | 6 | 底色×6 |
| `#FFE8DA` | 5 | 底色×5 |
| `#000000` | 3 | 文字×3 |
| `#BB0106` | 1 | 底色×1 |

## 结构大纲（按字号 ≥18px 的板块标题提取）

01. 专题会议学习
02. 学习两会精神专题会议
03. 学习党史不忘初心
04. 峥嵘岁月辉煌历程

## 套用方式

1. 读 `references/xmyeditor/html/xmy_two_sessions.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
