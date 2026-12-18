# 青年志愿者服务日（`xmy_volunteer_day`）

| 项 | 内容 |
|---|---|
| 模板 ID | `xmy_volunteer_day` |
| 名称 | 青年志愿者服务日 |
| 分类 | 思政教育 |
| 主色 | `#DF4636` |
| 适用 | 蓝天红马甲志愿者插画，适合志愿服务、学雷锋与文明实践 |
| 风格 | 扁平插画 |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/12022.html |
| 成品 HTML | `references/xmyeditor/html/xmy_volunteer_day.html` |
| 体量 | 22,388 字符 · 157 个 section · 0 张表 · 23 个 img · 3 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#FFFFFF` | 17 | 底色×9 / 文字×8 |
| `#F3C3B4` | 14 | 底色×14 |
| `#333333` | 9 | 文字×9 |
| `#FFE1B0` | 8 | 底色×8 |
| `#FA5B4D` | 7 | 底色×7 |
| `#F5A798` | 4 | 描边×4 |
| `#DF4636` | 4 | 文字×4 |
| `#F0F3E3` | 2 | 底色×2 |

## 结构大纲（按字号 ≥18px 的板块标题提取）

01. 中国青年志
02. 青春最美的底色
03. 设计师 | 杨辉

## 套用方式

1. 读 `references/xmyeditor/html/xmy_volunteer_day.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
