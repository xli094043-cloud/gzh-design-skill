# 党建工作总结报告（`xmy_party_build_summary`）

| 项 | 内容 |
|---|---|
| 模板 ID | `xmy_party_build_summary` |
| 名称 | 党建工作总结报告 |
| 分类 | 思政教育 |
| 主色 | `#EEAA93` |
| 适用 | 红金版式 + 数据块，适合党建工作总结、支部述职与年度汇报 |
| 风格 | 红金庄重 |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/11148.html |
| 成品 HTML | `references/xmyeditor/html/xmy_party_build_summary.html` |
| 体量 | 22,985 字符 · 180 个 section · 0 张表 · 30 个 img · 0 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#FFFFFF` | 17 | 文字×11 / 底色×6 |
| `#333333` | 11 | 文字×11 |
| `#D52C0D` | 10 | 底色×10 |
| `#FEF7F5` | 4 | 底色×4 |
| `#FDA750` | 4 | 底色×4 |
| `#FFD464` | 4 | 底色×4 |
| `#FFF8E6` | 2 | 底色×2 |
| `#EF9F91` | 2 | 底色×2 |

## 结构大纲（按字号 ≥18px 的板块标题提取）

01. 回望奋斗路
02. 砥砺新征程
03. 党建工作总结报告
04. 强化理论学习
05. 加强组织建设
06. 规范党内组织生活
07. 设计师 | 陈十一

## 套用方式

1. 读 `references/xmyeditor/html/xmy_party_build_summary.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
