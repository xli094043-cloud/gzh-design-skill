# 盛夏·三下乡（`xmy_summer_rural`）

| 项 | 内容 |
|---|---|
| 模板 ID | `xmy_summer_rural` |
| 名称 | 盛夏·三下乡 |
| 分类 | 活动营销 |
| 主色 | `#B8ECFF` |
| 适用 | 浅蓝叶影与阳光，适合三下乡调研、暑期实践与青春主题纪实 |
| 风格 | 插画满版 |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/10120.html |
| 成品 HTML | `references/xmyeditor/html/xmy_summer_rural.html` |
| 体量 | 29,058 字符 · 212 个 section · 0 张表 · 38 个 img · 2 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#B8ECFF` | 11 | 描边×7 / 底色×4 |
| `#77BCF0` | 11 | 描边×6 / 底色×5 |
| `#FFFFFF` | 5 | 底色×5 |
| `#76BDEE` | 5 | 底色×5 |
| `#EBF9FF` | 2 | 底色×2 |
| `#D2E9FA` | 1 | 底色×1 |
| `#9ED1F7` | 1 | 底色×1 |
| `#333333` | 1 | 描边×1 |

## 结构大纲（按字号 ≥18px 的板块标题提取）

01. “乡”约盛夏

## 套用方式

1. 读 `references/xmyeditor/html/xmy_summer_rural.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
