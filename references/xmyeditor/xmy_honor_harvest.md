# 喜获硕果·同心笃行（`xmy_honor_harvest`）

| 项 | 内容 |
|---|---|
| 模板 ID | `xmy_honor_harvest` |
| 名称 | 喜获硕果·同心笃行 |
| 分类 | 校园育人 |
| 主色 | `#FDD48B` |
| 适用 | 红金礼花与绸光，适合表彰大会、喜报战报与年度成果 |
| 风格 | 红金礼花 |
| 来源 | 小墨鹰编辑器 https://www.xmyeditor.com/tplinfo/13213.html |
| 成品 HTML | `references/xmyeditor/html/xmy_honor_harvest.html` |
| 体量 | 31,438 字符 · 209 个 section · 0 张表 · 28 个 img · 8 处背景图 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#FDD48B` | 32 | 描边×18 / 底色×10 / 文字×4 |
| `#FFFFFF` | 9 | 底色×5 / 文字×4 |
| `#A20803` | 7 | 底色×4 / 文字×3 |
| `#333333` | 7 | 文字×7 |
| `#FBF2D3` | 6 | 文字×6 |
| `#FDF5DF` | 5 | 描边×5 |
| `#F7DC76` | 5 | 描边×5 |
| `#E19F52` | 4 | 底色×4 |

## 结构大纲（按字号 ≥18px 的板块标题提取）

01. 喜获硕果
02. 同心笃行
03. 热烈祝贺
04. 捷报频传 硕果盈枝
05. 林昭远
06. 大客户事业部 销售总监
07. 苏晚晴
08. 华东区域 高级销售经理

## 套用方式

1. 读 `references/xmyeditor/html/xmy_honor_harvest.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无 class/id）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 配图位置沿用原模板的 `<img>` 与 `background:url(...)` 槽位，换成自己的图床链接即可（原图是 xmyeditor 外链，可能失效，务必替换）。
4. 渐变只出现在装饰背景块，正文与卡片一律用主题内纯色，避免触发公众号 darkmode 结构检测。
5. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
