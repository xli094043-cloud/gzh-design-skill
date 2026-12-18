# 健康知识·科普课堂（`xmy_health_class`）

| 项 | 内容 |
|---|---|
| 模板 ID | `xmy_health_class` |
| 名称 | 健康知识·科普课堂 |
| 分类 | 行业专业 |
| 主色 | `#0161B9` |
| 适用 | 医护绿蓝 + 科普卡片，适合健康知识、疾病预防与校园卫生 |
| 风格 | 医护科普 |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/7069.html |
| 成品 HTML | `references/xmyeditor/html/xmy_health_class.html` |
| 体量 | 27,219 字符 · 190 个 section · 0 张表 · 34 个 img · 4 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#0161B9` | 15 | 描边×13 / 文字×2 |
| `#FFFFFF` | 11 | 底色×7 / 文字×4 |
| `#6AA4F8` | 10 | 底色×6 / 描边×4 |
| `#0871D5` | 5 | 底色×5 |
| `#8AC2FF` | 3 | 描边×3 |
| `#E3F4FF` | 3 | 底色×3 |
| `#00346C` | 3 | 描边×3 |
| `#0463BB` | 1 | 底色×1 |

## 结构大纲（按字号 ≥18px 的板块标题提取）

01. 健康知识
02. 普及健康知识
03. 点击文字，点击样式工具条【+1】可+1
04. 设计师 | 杨辉

## 套用方式

1. 读 `references/xmyeditor/html/xmy_health_class.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
