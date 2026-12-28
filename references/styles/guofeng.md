# 国风雅韵 · guofeng

**适用**：节气、诗词、历史、茶酒器物、国潮品牌。宣纸底色、朱砂点睛、端庄留白。
**样张**：`references/styles/guofeng.html`

## 令牌

```text
PRIMARY        #c0392b
PRIMARY_DARK   #a52f22
PRIMARY_SOFT   #ede8df
BG             #f5f0e8
SURFACE        #ede8df
TITLE          #2c2c2c
TEXT           #3a3028
MUTED          #7a6a5c
BORDER         #ddcfbc
ACCENT         #b08954
RADIUS         2px
FONT_HEAD      FONT_SERIF（标题/引句衬线）
FONT_BODY      FONT_SANS
FONT_MONO      FONT_MONO
```

**章节编号**：中文大写数字 `壹 贰 叁 肆 伍 陆 柒 捌 玖 拾`，结语章用 `∞`。

## 行内标记

| 用途 | style 写法 |
|------|-----------|
| 关键词下划线（每段 0–1 处） | `border-bottom-width: 2px; border-bottom-style: solid; border-bottom-color: #c0392b; font-weight: bold;` |
| 锚点加粗（全文 ≤5） | `color: #a52f22; font-weight: bold;` |
| 浅底高亮（原文 `==xx==`，每段 ≤1） | `background-color: #ede8df; color: #a52f22; padding-left: 4px; padding-right: 4px;` |
| 术语首现（仅首次） | `color: #a52f22;` |

## 标志组件

### 章节标题（朱砂印章编号 + 衬线标题）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 28px; margin-bottom: 14px;">
  <tr>
    <td style="width: 30px; border: none; vertical-align: middle;">
      <table border="0" cellpadding="0" cellspacing="0" style="border-collapse: separate; border-spacing: 0;">
        <tr>
          <td style="width: 24px; height: 24px; background-color: #c0392b; border: none; border-radius: 2px; color: #ffffff; font-size: 13px; font-weight: bold; text-align: center; line-height: 24px; font-family: 'Songti SC','STSong','SimSun',serif;"><span leaf="">壹</span></td>
        </tr>
      </table>
    </td>
    <td style="border: none; vertical-align: middle; padding-left: 12px;">
      <p style="margin: 0; font-size: 19px; font-weight: bold; color: #2c2c2c; line-height: 1.5; letter-spacing: 0.08em; font-family: 'Songti SC','STSong','SimSun',serif;"><span leaf="">章节标题</span></p>
    </td>
  </tr>
</table>
```

### 古典引用块（双侧朱砂细线 + 居中枢）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 20px; margin-bottom: 20px; border-collapse: separate; border-spacing: 0; border-left-width: 3px; border-left-style: solid; border-left-color: #c0392b; border-right-width: 3px; border-right-style: solid; border-right-color: #c0392b;">
  <tr>
    <td style="background-color: #ede8df; border: none; padding-top: 16px; padding-right: 20px; padding-bottom: 16px; padding-left: 20px;">
      <p style="margin: 0; font-size: 15px; line-height: 1.9; color: #5a4a3a; text-align: center; font-style: italic; font-family: 'Songti SC','STSong','SimSun',serif;"><span leaf="">「引用的古诗词或金句放在这里，居中呈现更有仪式感」</span></p>
    </td>
  </tr>
</table>
```

## 完整文章骨架

1. 标题区：2.1 居中标题（22px 衬线、字距 0.1em，色 `TITLE`），可配原文自带的副题
2. 导语：原文开头 `>` → 4.3 引言卡（`SURFACE #ede8df` 底，圆角 2px）或首段直接进入正文
3. 正文章节：本包「章节标题」（编号 `壹 贰 叁…`）→ 首行缩进段落 3.5（16px / 行高 2.0）→ 本包「古典引用块」→ 单图 7.1
4. 分割：符号分割线 8.2（`❧ ✦ ❧`，朱砂色，字距 12px）或细线 8.1（`BORDER #ddcfbc`）
5. 参考资料 10.2（有外链时）
6. 签名区 11.2（`SURFACE` 底 + 顶部 2px 朱砂线，圆角 2px）
7. 行动区 11.1（仅原文已有引导时，按钮底色用 `PRIMARY`，圆角 2px）

## 文章类型 → 配方

| 文章类型 | 核心组合 | 点缀 |
|----------|----------|------|
| 节气 / 岁时记 | 居中标题 · 首行缩进段落 · 古典引用块 · 符号分割 | 单图、图注 |
| 诗词 / 古文解读 | 居中标题 · 古典引用块（原诗）· 章节标题 · 首行缩进段落 | 细线、符号线 |
| 历史 / 人物故事 | 居中标题 · 引言卡 · 章节标题 · 首行缩进段落 · 引用 | 单图、细线 |
| 茶酒器物 / 匠人手记 | 居中标题 · 首行缩进段落 · 要点卡（浅宣纸底） | 图注、符号线 |
| 国潮品牌 / 产品叙事 | 居中标题 · 引言卡 · 章节标题 · 要点卡 · 引用 | 数据条、细线 |

## Markdown → 排版映射

| Markdown | 用哪个 | 本风格处理 |
|----------|--------|------------|
| `# 标题` | 标题区 2.1 | 22px 衬线加粗居中 `#2c2c2c`，字距 0.1em |
| `## 章节` | 本包章节标题 | 24px 朱砂印章编号（壹/贰/叁…）+ 19px 衬线标题 |
| `### 子标题` | 3.3 居中细线标题 | 17px 衬线、字距 0.08em |
| 开头 `>` | 4.3 引言卡 | `#ede8df` 底 + 左 3px 朱砂线，不强制居中 |
| 正文 `>` | 本包古典引用块 | 左右 3px 朱砂线 + 宣纸底 + 衬线斜体居中 |
| `**加粗**` | 锚点加粗 | `#a52f22` 加粗，≤5 处 |
| `==高亮==` | 浅底高亮 | `#ede8df` 底 + `#a52f22` 字 |
| `++下划线++` / 自动标记 | 关键词下划线 | 2px 朱砂底边 + 加粗，每段 ≤1 处 |
| ` ```代码``` ` | 9.1 代码块 | 一般不用；偶有用 `CODE_BG #2b2620`、`CODE_TEXT #f1e9db`，圆角 2px |
| `` `行内代码` `` | 9.4 行内代码 | `#ede8df` 底 + `#a52f22` 字 |
| `![说明](url)` | 7.1 单图 | 圆角 2px，说明居中、`MUTED` 色 |
| `[text](url)` | 10.1 + 10.2 | 上标 `[n]` + 文末参考资料 |
| `- 列表` / `1. 步骤` | 3.7 列表 / 5.1 要点卡 | 用 `·` 或要点卡，不用彩色序号徽章 |
| 表格 | 6.1 数据表 | 1px 细线、浅宣纸底表头，无圆角 |
| `---` | 8.2 符号分割线 | `❧ ✦ ❧`，朱砂色，字距 12px |
| 文末 | 11.2 签名区 | `#ede8df` 底 + 顶部 2px 朱砂线，圆角 2px |
