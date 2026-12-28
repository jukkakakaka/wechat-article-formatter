# 暗夜极客 · anye

**适用**：深度技术、科幻、极客文化、行业深度拆解。白底页面 + 深色强调卡片，冷、锐、终端感。
**样张**：`references/styles/anye_geek.html` · `examples/eval-1-tech.html`

## 令牌

```text
PRIMARY        #a78bfa
PRIMARY_DARK   #6d4fd1
PRIMARY_SOFT   #f3efff
BG             #ffffff
SURFACE        #f7f8fa
TITLE          #111111
TEXT           #333333
MUTED          #6b7280
BORDER         #e5e7eb
ACCENT         #22d3ee
CODE_BG        #1e1e2e
CODE_TEXT      #e2e8f0
RADIUS         8px
FONT_HEAD      FONT_SANS（加粗）
FONT_BODY      FONT_SANS
FONT_MONO      FONT_MONO（终端标签、编号、代码）
```

**注意**：页面底色仍为白色 `#ffffff`，深色只放在局部 `td` 卡片（`CODE_BG #1e1e2e`）里；不要做整页黑底。

## 行内标记

| 用途 | style 写法 |
|------|-----------|
| 关键词下划线（每段 0–1 处） | `border-bottom-width: 2px; border-bottom-style: solid; border-bottom-color: #a78bfa; font-weight: bold; color: #111111;` |
| 锚点加粗（全文 ≤5） | `color: #6d4fd1; font-weight: bold;` |
| 浅底高亮（原文 `==xx==`，每段 ≤1） | `background-color: #f3efff; color: #6d4fd1; padding-left: 4px; padding-right: 4px; border-radius: 3px;` |
| 术语首现（仅首次） | `color: #6d4fd1;` |

## 标志组件

### 章节标题（终端注释编号 + 标题）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 28px; margin-bottom: 12px;">
  <tr>
    <td style="border: none;">
      <p style="margin: 0; margin-bottom: 4px; font-size: 11px; line-height: 1.5; color: #6d4fd1; letter-spacing: 0.1em; font-family: 'Courier New',Courier,monospace;"><span leaf="">// 01</span></p>
      <p style="margin: 0; font-size: 18px; font-weight: bold; color: #111111; line-height: 1.5; letter-spacing: 0.02em;"><span leaf="">章节标题</span></p>
    </td>
  </tr>
</table>
```

### 深色强调卡（结论 / 终端输出）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 16px; margin-bottom: 16px; border-collapse: separate; border-spacing: 0; border-radius: 8px;">
  <tr>
    <td style="width: 3px; background-color: #a78bfa; border: none; border-radius: 8px 0 0 8px;"><span leaf=""><br></span></td>
    <td style="background-color: #1e1e2e; border: none; border-radius: 0 8px 8px 0; padding-top: 16px; padding-right: 18px; padding-bottom: 16px; padding-left: 16px; text-align: left;">
      <p style="margin: 0; font-size: 15px; font-weight: bold; line-height: 1.75; color: #e2e8f0;"><span leaf="">需要强调的结论原文</span></p>
      <p style="margin: 6px 0 0; font-size: 13px; line-height: 1.7; color: #a78bfa; font-family: 'Courier New',Courier,monospace;"><span leaf="">explain: 补充说明原文</span></p>
    </td>
  </tr>
</table>
```

## 完整文章骨架

1. 标题区：2.1 居中标题（21px 加粗 `#111111`），标题下 `&gt; &gt; &gt;` 等宽紫色小装饰
2. 导语：原文开头 `>` → 4.3 引言卡（`#f3efff` 底）；长文首段导语卡 2.3
3. 目录卡 2.4（章节 ≥ 3 且长文时可选）
4. 正文章节：本包「章节标题」→ 正文 3.4 + 关键词下划线 → 本包「深色强调卡」→ 要点卡 5.1（浅灰描边）→ 代码块 9.1（`CODE_BG #1e1e2e`）→ 提示条 9.2
5. 参考资料 10.2（有外链时，`PRIMARY_DARK` 做序号）
6. 签名区 11.2（`#f3efff` 底 + 顶部 2px 紫线，圆角 8px）
7. 行动区 11.1（仅原文已有引导时，紫底白字圆角 24px）

## 文章类型 → 配方

| 文章类型 | 核心组合 | 点缀 |
|----------|----------|------|
| 深度技术 / 原理拆解 | 居中标题 · 导语卡 · 章节标题 · 正文 · 深色强调卡 · 代码块 9.1 | 提示条、目录卡 |
| 极客工具 / 硬核评测 | 居中标题 · 章节标题 · 深色强调卡（结论）· 要点卡 · 数据条 | 代码块、列表 |
| 科幻 / 未来议题 | 居中标题 · 引言卡 · 章节标题 · 正文 · 深色金句卡 | 符号线（`◆`）、细线 |
| 安全 / 架构 / 踩坑复盘 | 居中标题 · 章节标题 · 代码块 · 提示条 · 要点卡 | 警示条、深色终端卡 |
| 行业深度分析 | 居中标题 · 导语卡 · 章节标题 · 数据表 6.1 · 深色结论卡 | 目录卡、引用 |

## Markdown → 排版映射

| Markdown | 用哪个 | 本风格处理 |
|----------|--------|------------|
| `# 标题` | 标题区 2.1 | 21px 加粗居中 `#111111`，下方 `&gt; &gt; &gt;` 紫色等宽装饰（字距 8px） |
| `## 章节` | 本包章节标题 | 等宽 `// 01` 紫色小标 + 18px 加粗标题 |
| `### 子标题` | 3.1 左竖条小标题 | 竖条 `PRIMARY`，16px 加粗 |
| 开头 `>` | 4.3 引言卡 | `#f3efff` 底，圆角 8px |
| 正文 `>` | 4.1 引用块 | `SURFACE #f7f8fa` 底 + 左 3px 紫线 |
| `**加粗**` | 锚点加粗 | `PRIMARY_DARK #6d4fd1` 加粗，≤5 处 |
| `==高亮==` | 浅底高亮 | `#f3efff` 底 + `#6d4fd1` 字 |
| `++下划线++` / 自动标记 | 关键词下划线 | 2px 荧光紫底边 + 加粗，每段 ≤1 处 |
| ` ```代码``` ` | 9.1 代码块 | 深底 `#1e1e2e`、字 `#e2e8f0`，逐行 `<p>`，缩进全角空格，圆角 8px |
| `` `行内代码` `` | 9.4 行内代码 | `#f3efff` 底 + `#6d4fd1` 等宽字 |
| `![说明](url)` | 7.1 单图 | 圆角 8px，有说明才加图注 |
| `[text](url)` | 10.1 + 10.2 | 上标 `[n]` + 文末参考资料 |
| `- 列表` | 3.7 列表 | 前缀可用 `▸`，色 `PRIMARY` |
| `1. 步骤` | 5.3 编号步骤卡 | 序号用等宽 `PRIMARY_DARK` |
| 表格 | 6.1 数据表 | 表头 `#f3efff` 底 + `#6d4fd1` 字；数据差用 6.2 数据条 |
| `---` | 8.1 细线 / 8.2 符号线 | `◆` 居中，色 `PRIMARY` / `ACCENT` |
| 文末 | 11.2 签名区 | `#f3efff` 底 + 顶部 2px 紫线，圆角 8px |
