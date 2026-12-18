# 低温冰冻天气安全提示（`xmy_cold_safety`）

| 项 | 内容 |
|---|---|
| 模板 ID | `xmy_cold_safety` |
| 名称 | 低温冰冻天气安全提示 |
| 分类 | 通知安全 |
| 主色 | `#5A90C5` |
| 适用 | 冰雪蓝 + 警示图形，适合极端天气预案、寒潮提示与校园安全 |
| 风格 | 冰雪警示 |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/13720.html |
| 成品 HTML | `references/xmyeditor/html/xmy_cold_safety.html` |
| 体量 | 34,948 字符 · 214 个 section · 0 张表 · 57 个 img · 15 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#FFFFFF` | 16 | 底色×9 / 文字×7 |
| `#000000` | 11 | 文字×11 |
| `#5990C6` | 4 | 底色×4 |
| `#5A90C5` | 3 | 文字×3 |
| `#1F6098` | 2 | 文字×2 |
| `#FEF9F3` | 2 | 底色×2 |
| `#FD9C55` | 1 | 底色×1 |

## 结构大纲（按字号 ≥18px 的板块标题提取）

01. 防寒防冻
02. 气温骤降，路面结冰，寒风刺骨
03. 出行安全，步步为营
04. 居家防护，温暖有度

## 套用方式

1. 读 `references/xmyeditor/html/xmy_cold_safety.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
