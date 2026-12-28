# 文艺清新 · wenyi

**适用**：旅行、读书、美食、散文、生活方式。淡、松、留白多，像一页手账或书页。
**样张**：`references/styles/wenyi_qingxin.html`

## 令牌

```text
PRIMARY        #7ec8a4
PRIMARY_DARK   #4e9f7c
PRIMARY_SOFT   #eef7f1
BG             #fbfaf3
SURFACE        #f4f8f1
TITLE          #2f4038
TEXT           #3d4a42
MUTED          #8b9a90
BORDER         #dfe8da
ACCENT         #c7a76a
RADIUS         2px
FONT_HEAD      FONT_SERIF（标题/引句衬线）
FONT_BODY      FONT_SANS
FONT_MONO      FONT_MONO
```

## 行内标记

| 用途 | style 写法 |
|------|-----------|
| 关键词下划线（每段 0–1 处） | `border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: #7ec8a4; font-weight: bold; color: #2f4038;` |
| 锚点加粗（全文 ≤5） | `color: #4e9f7c; font-weight: bold;` |
| 浅底高亮（原文 `==xx==`，每段 ≤1） | `background-color: #eef7f1; color: #2f4038; padding-left: 4px; padding-right: 4px;` |
| 术语首现（仅首次） | `color: #4e9f7c;` |

## 标志组件

### 章节标题（居中衬线 + 上方小号绿字编号）

```html
<p style="margin-top: 32px; margin-bottom: 4px; font-size: 12px; line-height: 1.5; letter-spacing: 0.2em; color: #4e9f7c; text-align: center; font-family: 'Courier New',Courier,monospace;"><span leaf="">01</span></p>
<p style="margin-top: 0; margin-bottom: 16px; font-size: 19px; font-weight: bold; color: #2f4038; text-align: center; line-height: 1.6; letter-spacing: 0.08em; font-family: 'Songti SC','STSong','SimSun',serif;"><span leaf="">章节标题</span></p>
```

### 居中引句（上下细线）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 22px; margin-bottom: 22px; border-collapse: separate; border-spacing: 0; border-top-width: 1px; border-top-style: solid; border-top-color: #dfe8da; border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: #dfe8da;">
  <tr>
    <td style="border: none; padding-top: 16px; padding-right: 12px; padding-bottom: 16px; padding-left: 12px;">
      <p style="margin: 0; font-size: 15px; line-height: 2.0; color: #2f4038; text-align: center; letter-spacing: 0.05em; font-family: 'Songti SC','STSong','SimSun',serif;"><span leaf="">「引句原文放在这里，左右留白，让它自己呼吸。」</span></p>
    </td>
  </tr>
</table>
```

## 完整文章骨架

1. 标题区：2.1 居中标题（21px 衬线、字距 0.08em），下方居中装饰 `— · —`（`PRIMARY` 色）
2. 导语：长文用 2.3 导语卡（`#eef7f1` 底，圆角 2px）
3. 正文章节：本包「章节标题」→ 首行缩进段落 3.5（16px / 行高 2.05 / 字距 0.03em）→ 居中引句（本包）→ 极细描边浅卡 5.1 → 单图 7.1
4. 分割：细线 8.1（`BORDER #dfe8da`）或符号线 `— · —`（`PRIMARY`）
5. 参考资料 10.2（有外链时）
6. 签名区 11.2（`#eef7f1` 底，细顶线，圆角 2px）
7. 行动区 11.1（仅原文已有，按钮底色可用 `PRIMARY_DARK`）

## 文章类型 → 配方

| 文章类型 | 核心组合 | 点缀 |
|----------|----------|------|
| 旅行 / 游记 | 居中标题 · 首行缩进段落 · 居中引句 · 单图 | 细线、图注 |
| 读书笔记 / 书评 | 居中标题 · 导语卡 · 章节标题 · 居中引句（摘录） | 细线、极细描边卡 |
| 美食 / 器物随笔 | 居中标题 · 首行缩进段落 · 浅卡（小贴士） | 符号线、图注 |
| 生活切片 / 日记 | 居中标题 · 首行缩进段落 ×N · 居中引句 | 细线、装饰符号 |
| 摄影 / 图文合集 | 居中标题 · 图注 · 短引句 · 单图 ×N | 双图并排 7.2、细线 |

## Markdown → 排版映射

| Markdown | 用哪个 | 本风格处理 |
|----------|--------|------------|
| `# 标题` | 标题区 2.1 | 21px 衬线加粗居中 `#2f4038`，下方 `— · —` 装饰（`PRIMARY`） |
| `## 章节` | 本包章节标题 | 上方 12px 绿字编号 + 19px 衬线标题居中 |
| `### 子标题` | 3.3 居中细线标题 | 17px 衬线，不加粗 |
| 开头 `>` | 4.3 引言卡 | `#eef7f1` 底，圆角 2px |
| 正文 `>` | 本包居中引句 | 上下 1px 细线，衬线居中，`「」` 保留原文 |
| `**加粗**` | 锚点加粗 | `PRIMARY_DARK` 加粗，≤5 处 |
| `==高亮==` | 浅底高亮 | `#eef7f1` 底、`#2f4038` 字 |
| `++下划线++` / 自动标记 | 关键词下划线 | 1px 薄荷绿底边 + 加粗，每段 ≤1 处 |
| ` ```代码``` ` | 9.1 代码块 | 用 `SURFACE #f4f8f1` 浅底 + `TEXT` 字，圆角 2px |
| `` `行内代码` `` | 9.4 行内代码 | `#eef7f1` 底 + `PRIMARY_DARK` 字 |
| `![说明](url)` | 7.1 单图 | 圆角 2px，说明用 `MUTED` 居中 |
| `[text](url)` | 10.1 + 10.2 | 上标 `[n]` + 文末参考资料 |
| `- 列表` / `1. 步骤` | 3.7 列表 / 5.1 浅卡 | 避免重色徽章，列表用 `·` 前缀 |
| 表格 | 6.1 数据表 | 尽量转列表或浅卡；必须保留时用 1px 细线，无底色表头 |
| `---` | 8.1 细线 / 符号线 | 细线或 `— · —` |
| 文末 | 11.2 签名区 | `#eef7f1` 底 + 顶部 1px 细线，圆角 2px |
