# 冬日·教研（`xmy_winter_research`）

| 项 | 内容 |
|---|---|
| 模板 ID | `xmy_winter_research` |
| 名称 | 冬日·教研 |
| 分类 | 活动营销 |
| 主色 | `#4596CC` |
| 适用 | 冰雪蓝 + 暖橙块面，适合教研活动纪实与校园一周动态 |
| 风格 | 块面几何 |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/13680.html |
| 成品 HTML | `references/xmyeditor/html/xmy_winter_research.html` |
| 体量 | 54,537 字符 · 209 个 section · 0 张表 · 36 个 img · 6 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#4596CC` | 17 | 文字×9 / 描边×7 / 底色×1 |
| `#333333` | 16 | 文字×15 / 描边×1 |
| `#FFFFFF` | 9 | 文字×5 / 底色×4 |
| `#CFECFF` | 8 | 底色×8 |
| `#97CCEE` | 6 | 描边×4 / 底色×2 |
| `#EF7366` | 5 | 文字×5 |
| `#FFE3B1` | 4 | 底色×4 |

## 结构大纲（按字号 ≥18px 的板块标题提取）

01. 深耕冬日教研
02. 语文专场
03. 温馨的回忆与理性的批判
04. 在细节中读懂深沉父爱
05. 英语专场
06. 设计师 | 陈十一
07. 使用说明：

## 套用方式

1. 读 `references/xmyeditor/html/xmy_winter_research.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
