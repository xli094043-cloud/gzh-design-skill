# 扫雪·最美警（`xmy_snow_police`）

| 项 | 内容 |
|---|---|
| 模板 ID | `xmy_snow_police` |
| 名称 | 扫雪·最美警 |
| 分类 | 行业专业 |
| 主色 | `#C2D8FF` |
| 适用 | 砖墙雪景与民警插画，适合公安动态、扫雪除冰与一线纪实 |
| 风格 | 插画满版 |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/5791.html |
| 成品 HTML | `references/xmyeditor/html/xmy_snow_police.html` |
| 体量 | 42,741 字符 · 309 个 section · 0 张表 · 44 个 img · 7 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#3362B4` | 32 | 底色×30 / 描边×2 |
| `#C2D8FF` | 16 | 底色×12 / 描边×4 |
| `#FFFFFF` | 11 | 底色×10 / 文字×1 |
| `#E4ECFF` | 3 | 描边×3 |
| `#85A1D3` | 3 | 描边×3 |
| `#819ED1` | 3 | 底色×3 |
| `#90A2C2` | 2 | 描边×2 |
| `#99B1D9` | 2 | 描边×2 |

## 结构大纲（按字号 ≥18px 的板块标题提取）

01. 全警动员
02. 不畏严寒积极行动
03. 相互配合 齐心协力
04. 扫雪除冰行动完成
05. 大家表示作为人民警察，

## 套用方式

1. 读 `references/xmyeditor/html/xmy_snow_police.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
