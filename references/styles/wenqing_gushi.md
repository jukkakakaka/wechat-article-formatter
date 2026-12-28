# 温情故事 · wenqing

**适用**：亲情、成长、纪念、生活感悟类随笔。慢、暖、留白多，像一封写给读者的信。
**样张**：`references/styles/wenqing_gushi.html` · `examples/eval-2-warmth.html`

## 令牌

```text
PRIMARY        #e8845a
PRIMARY_DARK   #c8643c
PRIMARY_SOFT   #fdf1e8
BG             #fdf8f2
SURFACE        #fbeee3
TITLE          #5a4335
TEXT           #4a3f37
MUTED          #8a7a6d
BORDER         #f0dcc8
ACCENT         #d4a373
RADIUS         14px
FONT_HEAD      FONT_SERIF（标题/引句衬线）
FONT_BODY      FONT_SANS
FONT_MONO      FONT_MONO
```

## 行内标记

| 用途 | style 写法 |
|------|-----------|
| 关键词下划线（每段 0–1 处） | `border-bottom-width: 2px; border-bottom-style: solid; border-bottom-color: #e8845a; font-weight: bold; color: #5a4335;` |
| 锚点加粗（全文 ≤5） | `color: #c8643c; font-weight: bold;` |
| 浅底高亮（原文 `==xx==`，每段 ≤1） | `background-color: #fbeee3; color: #5a4335; padding-left: 4px; padding-right: 4px; border-radius: 4px;` |
| 术语首现（仅首次） | `color: #c8643c;` |

## 标志组件

### 章节标题（居中衬线 + 小号橙字编号）

```html
<p style="margin-top: 30px; margin-bottom: 14px; font-size: 12px; line-height: 1.5; letter-spacing: 0.2em; color: #e8845a; text-align: center; font-family: 'Courier New',Courier,monospace;"><span leaf="">01</span></p>
<p style="margin-top: 0; margin-bottom: 16px; font-size: 19px; font-weight: bold; color: #5a4335; text-align: center; line-height: 1.6; letter-spacing: 0.06em; font-family: 'Songti SC','STSong','SimSun',serif;"><span leaf="">章节标题</span></p>
```

### 圆角柔和引用卡

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 20px; margin-bottom: 20px; border-collapse: separate; border-spacing: 0; border-radius: 14px;">
  <tr>
    <td style="background-color: #fbeee3; border: none; border-left-width: 4px; border-left-style: solid; border-left-color: #e8845a; border-radius: 14px; padding-top: 16px; padding-right: 18px; padding-bottom: 16px; padding-left: 18px;">
      <p style="margin: 0; font-size: 15px; line-height: 1.95; color: #5a4335; text-align: center; font-style: italic; letter-spacing: 0.03em;"><span leaf="">“引用的那句话放在这里，句子会更轻，也更慢。”</span></p>
    </td>
  </tr>
</table>
```

## 完整文章骨架

1. 标题区：2.1 居中标题（22px 衬线、字距 0.06em）
2. 导语：长文把原文首段放进 2.3 导语卡（面包白 `#fbeee3` 圆角）或 4.3 引言卡
3. 正文章节：本包「章节标题」→ 首行缩进段落 3.5（16px / 行高 2.0）→ 圆角柔和引用卡（本包）→ 单图 7.1
4. 分割：分割线 8.2（`· · ✦ · ·`，`ACCENT #d4a373`）或 8.1 细线
5. 参考资料 10.2（有外链时，颜色用 `MUTED`）
6. 签名区 11.2（浅橙底，圆角 14px）
7. 行动区 11.1（仅原文已有引导时，按钮圆角 24px，底色 `PRIMARY`）

## 文章类型 → 配方

| 文章类型 | 核心组合 | 点缀 |
|----------|----------|------|
| 亲情 / 成长随笔 | 居中标题 · 首行缩进段落 · 引用卡 · 单图 | 符号分割线 |
| 纪念 / 回忆散文 | 居中标题 · 导语卡 · 首行缩进段落 ×N · 引用卡 | 细线、图注 |
| 生活感悟 / 日记体 | 居中标题 · 导语段 · 章节标题 · 引用卡 | 符号分割线 |
| 写给某人的信 | 居中标题 · 引言卡（带落款）· 正文段落 · 引用 | 细线 |
| 人物小传 / 口述整理 | 居中标题 · 章节标题 · 正文 · 引用（人物原话） | 图注、分割线 |

## Markdown → 排版映射

| Markdown | 用哪个 | 本风格处理 |
|----------|--------|------------|
| `# 标题` | 标题区 2.1 | 22px 衬线加粗居中，颜色 `TITLE #5a4335`，字距 0.06em |
| `## 章节` | 本包章节标题 | 12px 橙色等宽编号在上，19px 衬线标题在下居中 |
| `### 子标题` | 3.3 居中细线标题 | 17px 衬线，可保留 `—` 装饰 |
| 开头 `>` | 4.3 引言卡 | 浅橙底 `#fdf1e8` 圆角 14px，居中排版 |
| 正文 `>` | 本包引用卡 | `#fbeee3` 底 + 左 4px 橙线 + 斜体居中 |
| `**加粗**` | 锚点加粗 | `PRIMARY_DARK` 加粗，≤5 处 |
| `==高亮==` | 浅底高亮 | `#fbeee3` 底、`#5a4335` 字 |
| `++下划线++` / 自动标记 | 关键词下划线 | 2px 橙线底边 + 加粗，每段最多 1 处 |
| ` ```代码``` ` | 9.1 浅色代码块 | 底 `SURFACE #fbeee3`、字 `TEXT`，用 `CODE_TEXT` 不另设深底 |
| `` `行内代码` `` | 9.4 行内代码 | `#fbeee3` 底 + 橙棕字 |
| `![说明](url)` | 7.1 单图 | 圆角 14px，有说明才加图注 |
| `[text](url)` | 10.1 + 10.2 | 上标 `[n]` + 文末参考资料 |
| `- 列表` / `1. 步骤` | 3.7 列表 / 5.1 要点卡 | 不用步骤序号徽章，用圆角浅橙要点卡 |
| 表格 | 6.1 数据表 | 尽量拆成要点卡或纯段落；必须保留时表头用 `#fbeee3` |
| `---` | 8.2 符号分割线 | `· · ✦ · ·`，色 `ACCENT #d4a373` |
| 文末 | 11.2 签名区 | `#fdf1e8` 底 + 顶部 2px 橙线，圆角 14px |
