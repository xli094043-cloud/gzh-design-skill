# 记下这一年细碎的朝夕（`xmy_year_end_notes`）

| 项 | 内容 |
|---|---|
| 模板 ID | `xmy_year_end_notes` |
| 名称 | 记下这一年细碎的朝夕 |
| 分类 | 人文干货 |
| 主色 | `#60412D` |
| 适用 | 奶油手账 + 纸飞机，适合年末总结、个人记录与成长复盘 |
| 风格 | 手账奶油 |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/13614.html |
| 成品 HTML | `references/xmyeditor/html/xmy_year_end_notes.html` |
| 体量 | 41,487 字符 · 244 个 section · 0 张表 · 65 个 img · 22 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#000000` | 17 | 文字×17 |
| `#FFFFFF` | 7 | 文字×6 / 底色×1 |
| `#60412D` | 3 | 文字×3 |
| `#FFFCF6` | 3 | 底色×3 |
| `#AA8E7B` | 2 | 文字×2 |
| `#A3C3BB` | 2 | 底色×2 |
| `#60412A` | 2 | 文字×2 |
| `#FBF1E1` | 1 | 底色×1 |

## 结构大纲（按字号 ≥18px 的板块标题提取）

01. 记下这一年
02. 写给自己的年末记录
03. 盘点这一年
04. 我们都经历了什么
05. 和自己的对话
06. 从诚实的记录开始

## 套用方式

1. 读 `references/xmyeditor/html/xmy_year_end_notes.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
