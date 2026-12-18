# 冬有私语（`xmy_winter_essay`）

| 项 | 内容 |
|---|---|
| 模板 ID | `xmy_winter_essay` |
| 名称 | 冬有私语 |
| 分类 | 人文干货 |
| 主色 | `#8FA0AF` |
| 适用 | 灰蓝撕纸纹 + 留白长句，适合散文随笔、年末记录与情绪叙事 |
| 风格 | 撕纸留白 |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/13569.html |
| 成品 HTML | `references/xmyeditor/html/xmy_winter_essay.html` |
| 体量 | 36,898 字符 · 199 个 section · 0 张表 · 32 个 img · 23 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#FFFFFF` | 14 | 底色×7 / 文字×7 |
| `#333333` | 14 | 文字×13 / 描边×1 |
| `#000000` | 4 | 文字×4 |
| `#3F3832` | 3 | 文字×3 |
| `#393937` | 1 | 底色×1 |
| `#1E2020` | 1 | 文字×1 |
| `#5E5E5E` | 1 | 文字×1 |
| `#C5CCD2` | 1 | 底色×1 |

## 结构大纲（按字号 ≥18px 的板块标题提取）

01. 冬有私语
02. 收集冬天细碎温柔
03. 冬日烟火，最抚凡人心
04. 冬日风物，自有其诗意

## 套用方式

1. 读 `references/xmyeditor/html/xmy_winter_essay.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
