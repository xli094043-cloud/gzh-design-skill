# 元旦放假通知（`xmy_newyear_notice`）

| 项 | 内容 |
|---|---|
| 模板 ID | `xmy_newyear_notice` |
| 名称 | 元旦放假通知 |
| 分类 | 通知安全 |
| 主色 | `#E23026` |
| 适用 | 红底手绘羊 + 日历，适合放假通知、温馨提示与节日值班安排 |
| 风格 | 手绘喜庆 |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/13640.html |
| 成品 HTML | `references/xmyeditor/html/xmy_newyear_notice.html` |
| 体量 | 51,586 字符 · 348 个 section · 0 张表 · 43 个 img · 11 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#333333` | 29 | 文字×29 |
| `#E23026` | 27 | 文字×22 / 底色×4 / 描边×1 |
| `#FFC673` | 26 | 底色×12 / 描边×9 / 文字×5 |
| `#FFFFFF` | 12 | 文字×10 / 底色×2 |
| `#FDEEDB` | 5 | 底色×3 / 文字×2 |
| `#BC7966` | 3 | 描边×3 |

## 结构大纲（按字号 ≥18px 的板块标题提取）

01. 元旦
02. 及温馨提示
03. 2027年
04. 1月1日
05. 新年Buff
06. 吉羊加持
07. 元旦放假通知
08. 放假安全提示

## 套用方式

1. 读 `references/xmyeditor/html/xmy_newyear_notice.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
