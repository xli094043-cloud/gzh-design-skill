# 培训结业汇报（`xmy_training_graduation`）

| 项 | 内容 |
|---|---|
| 模板 ID | `xmy_training_graduation` |
| 名称 | 培训结业汇报 |
| 分类 | 校园育人 |
| 主色 | `#5997BE` |
| 适用 | 淡蓝几何 + 圆点圈层，适合培训结业、入学教育与成果汇报 |
| 风格 | 几何简约 |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/6703.html |
| 成品 HTML | `references/xmyeditor/html/xmy_training_graduation.html` |
| 体量 | 26,496 字符 · 161 个 section · 0 张表 · 27 个 img · 2 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#5997BE` | 6 | 描边×5 / 底色×1 |
| `#EEDFA4` | 5 | 底色×5 |
| `#5897C0` | 2 | 文字×2 |
| `#ACCBDF` | 2 | 描边×2 |
| `#D0EBFE` | 2 | 底色×2 |

## 结构大纲（按字号 ≥18px 的板块标题提取）

01. 培训结业汇报暨
02. 新力相合 后浪甬进

## 套用方式

1. 读 `references/xmyeditor/html/xmy_training_graduation.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
