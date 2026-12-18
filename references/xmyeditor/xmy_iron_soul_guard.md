# 铁血铸魂·丹心卫国（`xmy_iron_soul_guard`）

| 项 | 内容 |
|---|---|
| 模板 ID | `xmy_iron_soul_guard` |
| 名称 | 铁血铸魂·丹心卫国 |
| 分类 | 思政教育 |
| 主色 | `#FFDCAF` |
| 适用 | 铁血军旅 + 红旗猎猎，适合国防教育、征兵宣传与军训动员 |
| 风格 | 红金庄重 |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/12823.html |
| 成品 HTML | `references/xmyeditor/html/xmy_iron_soul_guard.html` |
| 体量 | 38,831 字符 · 258 个 section · 0 张表 · 22 个 img · 0 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#FFFFFF` | 11 | 文字×11 |
| `#D8855E` | 8 | 描边×8 |
| `#FFDCAF` | 7 | 文字×7 |
| `#7F0404` | 6 | 底色×6 |
| `#F08E35` | 6 | 底色×6 |
| `#981813` | 6 | 底色×6 |
| `#8F0606` | 5 | 底色×5 |
| `#FFC98D` | 4 | 底色×4 |

## 结构大纲（按字号 ≥18px 的板块标题提取）

01. 八月一日
02. 建军节
03. 铁血铸魂，丹心卫国

## 套用方式

1. 读 `references/xmyeditor/html/xmy_iron_soul_guard.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
