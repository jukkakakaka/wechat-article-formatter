# 简约职场 · jianyue

**适用**：职场方法、管理思考、自我提升、职业规划。极简、克制、字阶清楚。
**样张**：`references/styles/jianyue_zhichang.html`

## 令牌

```text
PRIMARY        #2b5fad
PRIMARY_DARK   #1f4a8c
PRIMARY_SOFT   #f0f4fb
BG             #ffffff
SURFACE        #f6f8fb
TITLE          #1a1a1a
TEXT           #444444
MUTED          #8a8f96
BORDER         #e0e0e0
ACCENT         #333333
RADIUS         0px
FONT_HEAD      FONT_SANS（加粗）
FONT_BODY      FONT_SANS
FONT_MONO      FONT_MONO（序号）
```

## 行内标记

| 用途 | style 写法 |
|------|-----------|
| 关键词下划线（每段 0–1 处） | `border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: #2b5fad; font-weight: bold; color: #2b5fad;` |
| 锚点加粗（全文 ≤5） | `color: #1f4a8c; font-weight: bold;` |
| 浅底高亮（原文 `==xx==`，每段 ≤1） | `background-color: #f0f4fb; color: #1f4a8c; padding-left: 4px; padding-right: 4px;` |
| 术语首现（仅首次） | `color: #1f4a8c;` |

## 标志组件

### 章节标题（大号蓝色序号 + 细竖线）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 30px; margin-bottom: 14px;">
  <tr>
    <td style="width: 38px; border: none; vertical-align: middle;">
      <p style="margin: 0; font-size: 22px; font-weight: bold; color: #2b5fad; line-height: 1.4; font-family: 'PingFang SC','Microsoft YaHei',sans-serif;"><span leaf="">01</span></p>
    </td>
    <td style="border: none; vertical-align: middle; padding-left: 12px; border-left-width: 1px; border-left-style: solid; border-left-color: #e0e0e0;">
      <p style="margin: 0; font-size: 17px; font-weight: bold; color: #1a1a1a; line-height: 1.5; letter-spacing: 0.03em;"><span leaf="">章节标题</span></p>
    </td>
  </tr>
</table>
```

### 蓝线信息框（要点 / 结论）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 18px; margin-bottom: 18px;">
  <tr>
    <td style="background-color: #f0f4fb; border: none; border-left-width: 3px; border-left-style: solid; border-left-color: #2b5fad; padding-top: 12px; padding-right: 16px; padding-bottom: 12px; padding-left: 16px;">
      <p style="margin: 0; margin-bottom: 4px; font-size: 14px; font-weight: bold; color: #1f4a8c; line-height: 1.6;"><span leaf="">核心要点</span></p>
      <p style="margin: 0; font-size: 14px; line-height: 1.75; color: #333333; text-align: left;"><span leaf="">简要的关键信息或结论性句子放在这里，让读者一眼抓住重点。</span></p>
    </td>
  </tr>
</table>
```

## 完整文章骨架

1. 标题区：2.1 居中标题（24px 加粗 `#1a1a1a`）
2. 导语：原文开头 `>` → 4.3 引言卡（`PRIMARY_SOFT #f0f4fb` 底，直角）；或长文首段导语卡 2.3
3. 目录卡 2.4（章节 ≥ 3 且长文时可选，直角）
4. 正文章节：本包「章节标题」→ 正文 3.4（15px / 行高 1.9、**无首行缩进**）→ 本包「蓝线信息框」→ 3.6 下划线强调 → 细线 8.1 → 步骤卡 5.3（必要时）
5. 参考资料 10.2（有外链时）
6. 签名区 11.2（`#f0f4fb` 底 + 顶部 2px 蓝线，直角）
7. 行动区 11.1（仅原文已有引导时，直角或小圆角）

## 文章类型 → 配方

| 文章类型 | 核心组合 | 点缀 |
|----------|----------|------|
| 职场方法论 | 居中标题 · 导语卡 · 章节标题 · 正文 · 蓝线信息框 | 细线、目录卡 |
| 管理 / 领导力思考 | 居中标题 · 章节标题 · 正文 · 引用 4.1 · 信息框 | 细线 |
| 个人成长 / 复盘 | 居中标题 · 导语段 · 章节标题（序号）· 正文 · 要点卡 | 细线、下划线强调 |
| 职业规划 / 求职指南 | 居中标题 · 章节标题 · 步骤卡 5.3 · 信息框 · 列表 | 目录卡、提示条 |
| 书评 / 观点随笔 | 居中标题 · 引言卡 · 正文 · 引用 · 信息框 | 细线 |

## Markdown → 排版映射

| Markdown | 用哪个 | 本风格处理 |
|----------|--------|------------|
| `# 标题` | 标题区 2.1 | 24px 加粗居中 `#1a1a1a`，字距 0.02em |
| `## 章节` | 本包章节标题 | 蓝色 22px 序号 + 1px 细竖线 + 17px 标题 |
| `### 子标题` | 3.1 左竖条小标题 | 竖条 `PRIMARY`，16px 加粗 |
| 开头 `>` | 4.3 引言卡 | `#f0f4fb` 底，直角 |
| 正文 `>` | 4.1 引用块 | `SURFACE #f6f8fb` 底 + 左 3px 蓝线 |
| `**加粗**` | 锚点加粗 | `PRIMARY_DARK` 加粗，≤5 处 |
| `==高亮==` | 浅底高亮 | `#f0f4fb` 底 + `#1f4a8c` 字 |
| `++下划线++` / 自动标记 | 关键词下划线 | 1px 蓝线底边 + 蓝色加粗，每段 ≤1 处 |
| ` ```代码``` ` | 9.1 代码块 | `SURFACE #f6f8fb` 底 + `#1f4a8c` 字，细边框，直角 |
| `` `行内代码` `` | 9.4 行内代码 | `#f0f4fb` 底 + `#1f4a8c` 字 |
| `![说明](url)` | 7.1 单图 | 直角，有说明才加图注 |
| `[text](url)` | 10.1 + 10.2 | 上标 `[n]` + 文末参考资料 |
| `- 列表` | 3.7 列表 | 用 `·` 前缀，行高 1.9 |
| `1. 步骤` | 5.3 编号步骤卡 | 序号用蓝色加粗，不加底色徽章 |
| 表格 | 6.1 数据表 | 仅横线分隔，无底色或表头浅灰 |
| `---` | 8.1 细线 | `BORDER #e0e0e0`，上下 20px |
| 文末 | 11.2 签名区 | `#f0f4fb` 底 + 顶部 2px 蓝线，直角 |
