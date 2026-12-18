# 流感·防护（`xmy_flu_guard`）

| 项 | 内容 |
|---|---|
| 模板 ID | `xmy_flu_guard` |
| 名称 | 流感·防护 |
| 分类 | 行业专业 |
| 主色 | `#BADFFB` |
| 适用 | 浅蓝网格与医护插画，适合流感预防、健康提示与门诊科普 |
| 风格 | 插画满版 |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/4764.html |
| 成品 HTML | `references/xmyeditor/html/xmy_flu_guard.html` |
| 体量 | 34,161 字符 · 311 个 section · 0 张表 · 42 个 img · 2 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#BADFFB` | 27 | 底色×17 / 描边×10 |
| `#FFCB8A` | 16 | 底色×16 |
| `#FFFFFF` | 14 | 底色×11 / 描边×3 |
| `#D8EFFE` | 11 | 底色×10 / 描边×1 |
| `#509EFF` | 9 | 底色×9 |
| `#FB8A6A` | 3 | 底色×3 |
| `#5096C6` | 3 | 底色×2 / 描边×1 |
| `#9DC4DF` | 2 | 描边×2 |

## 结构大纲（按字号 ≥18px 的板块标题提取）

01. 科学预防流感
02. 呵护身体健康

## 套用方式

1. 读 `references/xmyeditor/html/xmy_flu_guard.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
