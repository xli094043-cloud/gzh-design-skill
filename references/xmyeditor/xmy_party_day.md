# 主题党日活动（`xmy_party_day`）

| 项 | 内容 |
|---|---|
| 模板 ID | `xmy_party_day` |
| 名称 | 主题党日活动 |
| 分类 | 思政教育 |
| 主色 | `#FFB533` |
| 适用 | 红金城市剪影 + 和平鸽，适合主题党日、支部活动与全会精神学习 |
| 风格 | 红金庄重 |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/6443.html |
| 成品 HTML | `references/xmyeditor/html/xmy_party_day.html` |
| 体量 | 27,755 字符 · 174 个 section · 0 张表 · 40 个 img · 10 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#FFFFFF` | 10 | 文字×5 / 底色×3 / 描边×2 |
| `#FFB533` | 7 | 描边×5 / 底色×2 |
| `#EA180B` | 5 | 底色×4 / 描边×1 |
| `#FEF4EB` | 4 | 底色×4 |
| `#000000` | 2 | 文字×2 |
| `#F0574E` | 1 | 描边×1 |
| `#EF4F45` | 1 | 描边×1 |

## 结构大纲（按字号 ≥18px 的板块标题提取）

01. 十届七次全会精神
02. 坚持共享发展·增进人民福祉
03. 不忘初心使命

## 套用方式

1. 读 `references/xmyeditor/html/xmy_party_day.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
