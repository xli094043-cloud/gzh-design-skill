# 党史知识问答（`xmy_party_history_quiz`）

| 项 | 内容 |
|---|---|
| 模板 ID | `xmy_party_history_quiz` |
| 名称 | 党史知识问答 |
| 分类 | 思政教育 |
| 主色 | `#EC3623` |
| 适用 | 红底信笺 + 星标标题，问答式交互排版，适合党史竞赛、思政测验与理论学习打卡 |
| 风格 | 红金信笺 |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/5231.html |
| 成品 HTML | `references/xmyeditor/html/xmy_party_history_quiz.html` |
| 体量 | 60,025 字符 · 391 个 section · 0 张表 · 42 个 img · 1 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#F72C13` | 18 | 底色×17 / 描边×1 |
| `#FFFFFF` | 18 | 底色×15 / 文字×3 |
| `#FFE1A6` | 15 | 底色×15 |
| `#FFF8E1` | 12 | 底色×12 |
| `#FFF3E0` | 11 | 底色×11 |
| `#EC3623` | 10 | 描边×10 |
| `#EC3620` | 8 | 底色×5 / 描边×3 |
| `#FFD409` | 7 | 底色×7 |

## 结构大纲（按字号 ≥18px 的板块标题提取）

01. 八一·特辑
02. 党史知识问答

## 套用方式

1. 读 `references/xmyeditor/html/xmy_party_history_quiz.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
