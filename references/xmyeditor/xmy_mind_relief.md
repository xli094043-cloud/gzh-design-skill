# 给大学生的心理减负指南（`xmy_mind_relief`）

| 项 | 内容 |
|---|---|
| 模板 ID | `xmy_mind_relief` |
| 名称 | 给大学生的心理减负指南 |
| 分类 | 校园育人 |
| 主色 | `#FCC757` |
| 适用 | 向日葵 + 便签信纸，适合心理健康教育、减压讲座与心理普查宣传 |
| 风格 | 暖黄插画 |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/13318.html |
| 成品 HTML | `references/xmyeditor/html/xmy_mind_relief.html` |
| 体量 | 77,582 字符 · 230 个 section · 0 张表 · 39 个 img · 10 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#000000` | 23 | 文字×23 |
| `#FCC757` | 18 | 描边×18 |
| `#FFFFFF` | 16 | 底色×9 / 文字×7 |
| `#B76432` | 6 | 文字×5 / 底色×1 |
| `#FFFDEC` | 3 | 底色×3 |
| `#FDEB99` | 2 | 底色×2 |
| `#FFD770` | 2 | 描边×2 |
| `#FEF1E0` | 2 | 底色×2 |

## 结构大纲（按字号 ≥18px 的板块标题提取）

01. 卸下心理包袱
02. 认清包袱来源
03. 学会情绪卸载

## 套用方式

1. 读 `references/xmyeditor/html/xmy_mind_relief.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
