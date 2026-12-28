# 通用组件库

里面都是可粘贴的**内联样式 HTML 片段**，不依赖外部样式表、不依赖 class，所有风格共用。
用法：按 `references/style-index.md` 找到当前风格，再读它的 `references/styles/{id}.md` 取令牌值与方法；把 `{{PRIMARY}}`、`{{BG}}` 这类占位符整体替换成色值；组件外层的留白、字号可以微调，但**颜色体系和圆角只取自同一套风格**。

通用约定（不遵守会被 `scripts/check_article.py` 拦下）：

- 正文只用 `<p>`、`<table>`、`<tr>`、`<td>`、`<span>`、`<strong>`、`<section>`、`<img>`；**不要 `<div>`、不要 `class`/`id`、不要 `<style>`**。
- **每一段可见文字都要包在 `<span leaf="">…</span>` 里**；嵌套在 `<strong>`、带样式的 `<span>`、表格单元格里的文字也一样。空的装饰元素（色条、细线）内部写 `<span leaf=""><br></span>`，不要留裸空格。
- 所有 `<table>` 都带 `border="0" cellpadding="0" cellspacing="0"`，所有 `<td>` 都写 `border: none;`。
- 带圆角的 `<table>` 必须同时写 `border-collapse: separate; border-spacing: 0;`。
- 宽度用百分比或 350px 以内的固定值；段落统一 `text-align: left`，需要居中时只给标题、图注、引用这类单独声明。最外层容器要带不透明底色（写在外层 `td` 上）。
- 一个 `<p>` 里只用一种字号；不要给 `<strong>` 写 `font-size` 或 `border-bottom`（高亮/下划线放外层 `<span>`）。
- 占位文字只用于示意，实际写稿时只填原文里的字；原文没有的标题、图注、说明一律不补。例外是签名区（用 `{{作者名}}` 占位）、文末「参考资料」与目录卡标签「本文看点」这类功能性标题。

---

## 1. 页面外壳

### 1.1 外层容器（用 `<section>`，底色写在自己身上）

```html
<section style="background-color: {{BG}}; padding-top: 26px; padding-right: 18px; padding-bottom: 26px; padding-left: 18px; font-family: {{FONT_BODY}}; color: {{TEXT}}; text-align: left;">
  <!-- 以下所有正文组件都放在这个 section 里 -->
</section>
```

说明：

- **根容器必须用 `<section>`，不要用 `<table>` 包整篇**：目录条是横向滑动（`display:flex; overflow-x:auto`），一旦放进 `td`，表格会按内容的 min-content 撑宽，手机预览立刻横向溢出。
- 底色放在这个 `section` 的 `background-color` 上（不透明色），不要依赖粘贴目标默认底色。
- 深色大面积区块放在内层 `td` 里；不要做整页深色背景。

---

## 2. 标题与导语

### 2.1 文章标题（居中）

```html
<p style="font-size: 22px; font-weight: bold; color: {{TITLE}}; text-align: center; line-height: 1.5; letter-spacing: 0.02em; margin-top: 4px; margin-bottom: 18px; font-family: {{FONT_HEAD}};"><span leaf="">文章标题</span></p>
```

### 2.2 文章标题（左对齐 + 主色竖条）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 4px; margin-bottom: 18px;">
  <tr>
    <td style="border: none; border-left-width: 4px; border-left-style: solid; border-left-color: {{PRIMARY}}; padding-left: 12px;">
      <p style="margin: 0; font-size: 21px; font-weight: bold; color: {{TITLE}}; line-height: 1.5; font-family: {{FONT_HEAD}};"><span leaf="">文章标题</span></p>
    </td>
  </tr>
</table>
```

### 2.3 导语卡（把原文开头一段放进浅底卡片，不另写摘要）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 0; margin-bottom: 22px; border-collapse: separate; border-spacing: 0; border-radius: {{RADIUS}};">
  <tr>
    <td style="background-color: {{PRIMARY_SOFT}}; border: none; border-radius: {{RADIUS}}; padding-top: 14px; padding-right: 16px; padding-bottom: 14px; padding-left: 16px;">
      <p style="margin: 0; font-size: 15px; line-height: 1.85; color: {{TEXT}}; text-align: left;"><span leaf="">原文开头的段落文字</span></p>
    </td>
  </tr>
</table>
```

### 2.4 目录卡（横向滑动卡片条，章节 ≥ 3 时可选）

```html
<section style="margin: 0 0 22px; text-align: left;">
  <table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-bottom: 10px;">
    <tr>
      <td style="width: 3px; background-color: {{PRIMARY}}; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
      <td style="border: none; padding-left: 8px; font-size: 13px; font-weight: bold; color: {{TITLE}}; letter-spacing: 0.1em; line-height: 1.5; text-align: left;"><span leaf="">目录</span><span style="color: {{MUTED}}; font-weight: normal; font-size: 10px; font-family: {{FONT_MONO}}; letter-spacing: 0.12em;"><span leaf="">　CONTENTS</span></span></td>
      <td style="border: none; font-size: 10px; font-weight: bold; color: {{PRIMARY}}; letter-spacing: 0.04em; line-height: 1.5; text-align: right;"><span leaf="">左右滑动 →</span></td>
    </tr>
  </table>
  <section style="display: flex; overflow-x: auto; -webkit-overflow-scrolling: touch; padding-top: 2px; padding-bottom: 8px; text-align: left;">
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: {{PRIMARY}}; border: none; border-radius: {{RADIUS}}; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #ffffff; font-family: {{FONT_MONO}}; line-height: 1.4; text-align: left;"><span leaf="">PART 01</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #ffffff; line-height: 1.45; text-align: left;"><span leaf="">{{第一章短标题}}</span></p>
        <p style="margin: 0; font-size: 10px; color: {{PRIMARY_SOFT}}; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: {{BORDER}}; border-radius: {{RADIUS}}; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px;  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: {{PRIMARY}}; font-family: {{FONT_MONO}}; line-height: 1.4; text-align: left;"><span leaf="">PART 02</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: {{TITLE}}; line-height: 1.45; text-align: left;"><span leaf="">{{第二章短标题}}</span></p>
        <p style="margin: 0; font-size: 10px; color: {{MUTED}}; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: {{BORDER}}; border-radius: {{RADIUS}}; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px;  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: {{PRIMARY}}; font-family: {{FONT_MONO}}; line-height: 1.4; text-align: left;"><span leaf="">PART 03</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: {{TITLE}}; line-height: 1.45; text-align: left;"><span leaf="">{{第三章短标题}}</span></p>
        <p style="margin: 0; font-size: 10px; color: {{MUTED}}; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标}}</span></p>
      </section>
  </section>
</section>
```

> 6 张卡依次排开（`flex-shrink: 0; width: 112px`），**flex 默认 stretch，卡片自动等高**；外层 `overflow-x: auto` 实现横向滑动，右上角必须有「左右滑动 →」提示。
> **前提：整篇根容器必须是 `<section>`（见 1.1），目录条不能放进 `<td>` 里**——表格单元格会按内容撑宽，导致手机预览横向溢出。
> `strict` 档删掉关键词小标那一行、标题用完整原标题；`light/bold` 档可把长原标题拆成「短标题 + 小标」（如「换个思路」+「先搬家 · 再清空」）。首卡主色实底高亮，其余白底描边 + 轻阴影。放在封面与开头引言之后、前言正文之前；章节少于 3 个不做。

---

## 3. 章节与正文

### 3.1 章节标题 · 左竖条（通用）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 28px; margin-bottom: 12px;">
  <tr>
    <td style="border: none; border-left-width: 3px; border-left-style: solid; border-left-color: {{PRIMARY}}; padding-left: 10px;">
      <p style="margin: 0; font-size: 18px; font-weight: bold; color: {{TITLE}}; line-height: 1.5; letter-spacing: 0.03em; font-family: {{FONT_HEAD}};"><span leaf="">章节标题</span></p>
    </td>
  </tr>
</table>
```

### 3.2 章节标题 · 大号序号（简约职场 / 科技极客）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 28px; margin-bottom: 12px;">
  <tr>
    <td style="width: 38px; border: none; vertical-align: middle;">
      <p style="margin: 0; font-size: 22px; font-weight: bold; color: {{PRIMARY}}; font-family: {{FONT_MONO}}; line-height: 1.4;"><span leaf="">01</span></p>
    </td>
    <td style="border: none; vertical-align: middle; padding-left: 10px; border-left-width: 1px; border-left-style: solid; border-left-color: {{BORDER}};">
      <p style="margin: 0; font-size: 17px; font-weight: bold; color: {{TITLE}}; line-height: 1.5;"><span leaf="">章节标题</span></p>
    </td>
  </tr>
</table>
```

> 序号只加在原文 `##` 级标题前，按出现顺序 `01 02 03…`；结语类末章可用 `∞`。**标题文字本身一个都不改**。

### 3.3 章节标题 · 居中细线（文艺清新 / 温情故事 / 国风）

```html
<p style="margin-top: 30px; margin-bottom: 14px; font-size: 18px; font-weight: bold; color: {{TITLE}}; text-align: center; letter-spacing: 0.08em; line-height: 1.6; font-family: {{FONT_HEAD}};"><span leaf="">— 章节标题 —</span></p>
```

### 3.4 正文段落

```html
<p style="margin-top: 0; margin-bottom: 14px; font-size: 15px; line-height: 1.85; color: {{TEXT}}; text-align: left; letter-spacing: 0.01em;"><span leaf="">正文段落原文。</span></p>
```

### 3.5 首行缩进段落（国风 / 温情故事）

```html
<p style="margin-top: 0; margin-bottom: 16px; font-size: 16px; line-height: 2.0; color: {{TEXT}}; text-indent: 2em; text-align: left;"><span leaf="">正文段落原文。</span></p>
```

### 3.6 行内强调（三选一，同一篇不超过两种）

```html
<!-- 主色加粗：用于全文最关键的 3–5 处 -->
<strong style="color: {{PRIMARY_DARK}}; font-weight: bold;"><span leaf="">关键词句</span></strong>

<!-- 浅底高亮：用于术语、结论短句 -->
<span style="background-color: {{PRIMARY_SOFT}}; color: {{PRIMARY_DARK}}; padding-left: 4px; padding-right: 4px; border-radius: 2px;"><span leaf="">关键词句</span></span>

<!-- 下划线：克制标注，一行最多两处 -->
<span style="border-bottom-width: 2px; border-bottom-style: solid; border-bottom-color: {{PRIMARY}};"><span leaf="">关键词句</span></span>
```

> 行内标签的上下 `padding` 在微信里不可靠，别用 `padding-top/bottom` 做底纹高度；底纹只做左右留白即可。行内标签要做成块状请改用 `<section>` 或 table 单元格，而不是给 `<span>` 加 `display: inline-block`。
>
> **标记克制规则**：关键词下划线（上一条第三种）每段最多 1 处，宁可空着也别硬划；带下划线的段落不超过总段落的 75%；主色加粗锚点全篇 ≤ 5 处；术语首次出现用纯色主色（`{{PRIMARY_DARK}}`，不加粗不划线），重复出现不再标。

### 3.7 无序列表（原文是列表时才用）

```html
<p style="margin-top: 0; margin-bottom: 8px; font-size: 15px; line-height: 1.8; color: {{TEXT}}; padding-left: 18px; text-indent: -18px; text-align: left;"><span leaf="">· 列表第一项原文</span></p>
<p style="margin-top: 0; margin-bottom: 8px; font-size: 15px; line-height: 1.8; color: {{TEXT}}; padding-left: 18px; text-indent: -18px; text-align: left;"><span leaf="">· 列表第二项原文</span></p>
```

---

## 4. 引用与金句

### 4.1 左粗线引用块

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 18px; margin-bottom: 18px; border-collapse: separate; border-spacing: 0;">
  <tr>
    <td style="background-color: {{SURFACE}}; border: none; border-left-width: 4px; border-left-style: solid; border-left-color: {{PRIMARY}}; padding-top: 12px; padding-right: 16px; padding-bottom: 12px; padding-left: 16px;">
      <p style="margin: 0; font-size: 15px; line-height: 1.85; color: {{TEXT}}; text-align: left;"><span leaf="">引用原文。</span></p>
    </td>
  </tr>
</table>
```

### 4.2 居中金句（文艺 / 温情 / 国风）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 20px; margin-bottom: 20px; border-collapse: separate; border-spacing: 0; border-top-width: 1px; border-top-style: solid; border-top-color: {{BORDER}}; border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: {{BORDER}};">
  <tr>
    <td style="border: none; padding-top: 16px; padding-right: 12px; padding-bottom: 16px; padding-left: 12px;">
      <p style="margin: 0; font-size: 15px; line-height: 1.95; color: {{TITLE}}; text-align: center; letter-spacing: 0.04em; font-family: {{FONT_HEAD}};"><span leaf="">「金句原文」</span></p>
    </td>
  </tr>
</table>
```

> 引号是否保留以原文为准，原文没有引号不要主动加。

### 4.3 开头引言卡（文章开头的 `>` 引用块）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 0; margin-bottom: 22px; border-collapse: separate; border-spacing: 0; border-radius: {{RADIUS}};">
  <tr>
    <td style="background-color: {{PRIMARY_SOFT}}; border: none; border-radius: {{RADIUS}}; padding-top: 16px; padding-right: 18px; padding-bottom: 16px; padding-left: 18px;">
      <p style="margin: 0; margin-bottom: 8px; font-size: 15px; line-height: 1.9; color: {{TITLE}}; text-align: left; font-family: {{FONT_HEAD}};"><span leaf="">开头引言原文。</span></p>
      <p style="margin: 0; font-size: 13px; line-height: 1.6; color: {{MUTED}}; text-align: right;"><span leaf="">—— 作者名</span></p>
    </td>
  </tr>
</table>
```

> 落款只写原文有的署名或用户提供的名字；没有就删掉第二行，不要写固定人名。

---

## 5. 卡片与步骤

### 5.1 要点卡（浅底 / 描边二选一）

```html
<!-- 浅底卡 -->
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 16px; margin-bottom: 16px; border-collapse: separate; border-spacing: 0; border-radius: {{RADIUS}};">
  <tr>
    <td style="background-color: {{SURFACE}}; border: none; border-radius: {{RADIUS}}; padding-top: 14px; padding-right: 16px; padding-bottom: 14px; padding-left: 16px;">
      <p style="margin: 0; font-size: 15px; line-height: 1.8; color: {{TEXT}}; text-align: left;"><span leaf="">卡片里的原文。</span></p>
    </td>
  </tr>
</table>

<!-- 描边卡 -->
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 16px; margin-bottom: 16px; border-collapse: separate; border-spacing: 0; border-radius: {{RADIUS}}; border-width: 1px; border-style: solid; border-color: {{BORDER}};">
  <tr>
    <td style="background-color: {{BG}}; border: none; border-radius: {{RADIUS}}; padding-top: 14px; padding-right: 16px; padding-bottom: 14px; padding-left: 16px;">
      <p style="margin: 0; font-size: 15px; line-height: 1.8; color: {{TEXT}}; text-align: left;"><span leaf="">卡片里的原文。</span></p>
    </td>
  </tr>
</table>
```

### 5.2 深色强调卡（结论 / 代码输出；暗夜极客、科技极客、商务精英）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 16px; margin-bottom: 16px; border-collapse: separate; border-spacing: 0; border-radius: {{RADIUS}};">
  <tr>
    <td style="background-color: {{CODE_BG}}; border: none; border-radius: {{RADIUS}}; padding-top: 16px; padding-right: 18px; padding-bottom: 16px; padding-left: 18px; text-align: left;">
      <p style="margin: 0; font-size: 15px; line-height: 1.75; color: {{CODE_TEXT}}; font-weight: bold;"><span leaf="">需要强调的结论原文</span></p>
    </td>
  </tr>
</table>
```

### 5.3 编号步骤卡

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 12px; margin-bottom: 12px; border-collapse: separate; border-spacing: 0; border-radius: {{RADIUS}};">
  <tr>
    <td style="width: 34px; border: none; vertical-align: top; padding-top: 12px; padding-bottom: 12px; padding-left: 12px;">
      <table border="0" cellpadding="0" cellspacing="0" style="border-collapse: separate; border-spacing: 0;">
        <tr>
          <td style="background-color: {{PRIMARY}}; color: #ffffff; border: none; border-radius: {{RADIUS}}; width: 24px; height: 24px; text-align: center; font-size: 13px; font-weight: bold; line-height: 24px;"><span leaf="">1</span></td>
        </tr>
      </table>
    </td>
    <td style="background-color: {{SURFACE}}; border: none; border-radius: {{RADIUS}}; padding-top: 12px; padding-right: 14px; padding-bottom: 12px; padding-left: 4px;">
      <p style="margin: 0; font-size: 15px; line-height: 1.75; color: {{TEXT}}; text-align: left;"><span leaf="">步骤原文（原文自带序号时不要重复写数字）。</span></p>
    </td>
  </tr>
</table>
```

---

## 6. 数据展示

### 6.1 原生数据表格

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 16px; margin-bottom: 16px; border-collapse: collapse;">
  <tr>
    <td style="background-color: {{PRIMARY_SOFT}}; border: none; padding-top: 9px; padding-right: 8px; padding-bottom: 9px; padding-left: 8px; font-size: 13px; font-weight: bold; color: {{PRIMARY_DARK}}; line-height: 1.6; text-align: left;"><span leaf="">列名一</span></td>
    <td style="background-color: {{PRIMARY_SOFT}}; border: none; padding-top: 9px; padding-right: 8px; padding-bottom: 9px; padding-left: 8px; font-size: 13px; font-weight: bold; color: {{PRIMARY_DARK}}; line-height: 1.6; text-align: left;"><span leaf="">列名二</span></td>
  </tr>
  <tr>
    <td style="border: none; border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: {{BORDER}}; padding-top: 9px; padding-right: 8px; padding-bottom: 9px; padding-left: 8px; font-size: 14px; color: {{TEXT}}; line-height: 1.6; text-align: left;"><span leaf="">数据一</span></td>
    <td style="border: none; border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: {{BORDER}}; padding-top: 9px; padding-right: 8px; padding-bottom: 9px; padding-left: 8px; font-size: 14px; color: {{TEXT}}; line-height: 1.6; text-align: left;"><span leaf="">数据二</span></td>
  </tr>
</table>
```

### 6.2 三栏数据条

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 16px; margin-bottom: 16px; border-collapse: separate; border-spacing: 6px;">
  <tr>
    <td style="width: 33.33%; background-color: {{SURFACE}}; border: none; border-radius: {{RADIUS}}; padding-top: 14px; padding-right: 8px; padding-bottom: 14px; padding-left: 8px; text-align: center;">
      <p style="margin: 0; font-size: 21px; font-weight: bold; color: {{PRIMARY_DARK}}; line-height: 1.4; font-family: {{FONT_MONO}};"><span leaf="">42%</span></p>
      <p style="margin: 4px 0 0; font-size: 12px; color: {{MUTED}}; line-height: 1.5;"><span leaf="">指标说明</span></p>
    </td>
    <td style="width: 33.33%; background-color: {{SURFACE}}; border: none; border-radius: {{RADIUS}}; padding-top: 14px; padding-right: 8px; padding-bottom: 14px; padding-left: 8px; text-align: center;">
      <p style="margin: 0; font-size: 21px; font-weight: bold; color: {{PRIMARY_DARK}}; line-height: 1.4; font-family: {{FONT_MONO}};"><span leaf="">1,280</span></p>
      <p style="margin: 4px 0 0; font-size: 12px; color: {{MUTED}}; line-height: 1.5;"><span leaf="">指标说明</span></p>
    </td>
    <td style="width: 33.33%; background-color: {{SURFACE}}; border: none; border-radius: {{RADIUS}}; padding-top: 14px; padding-right: 8px; padding-bottom: 14px; padding-left: 8px; text-align: center;">
      <p style="margin: 0; font-size: 21px; font-weight: bold; color: {{PRIMARY_DARK}}; line-height: 1.4; font-family: {{FONT_MONO}};"><span leaf="">3.5×</span></p>
      <p style="margin: 4px 0 0; font-size: 12px; color: {{MUTED}}; line-height: 1.5;"><span leaf="">指标说明</span></p>
    </td>
  </tr>
</table>
```

> 原始数据有几项就放几个单元格；不要为了凑三栏编造数字。

---

## 7. 图片

### 7.1 单图 + 图注（仅原文有说明时加图注）

```html
<p style="margin-top: 16px; margin-bottom: 6px; text-align: center;">
  <img src="https://iph.href.lu/900x500?text=配图说明" alt="" style="max-width: 100%; height: auto; display: block; margin: 0 auto; border-radius: {{RADIUS}};">
</p>
<p style="margin-top: 0; margin-bottom: 16px; font-size: 12px; line-height: 1.6; color: {{MUTED}}; text-align: center;"><span leaf="">原文里的图片说明</span></p>
```

### 7.2 双图并排

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 16px; margin-bottom: 16px; border-collapse: separate; border-spacing: 6px;">
  <tr>
    <td style="width: 50%; border: none; vertical-align: top; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0;">
      <img src="https://iph.href.lu/600x600?text=配图一" alt="" style="max-width: 100%; height: auto; display: block; margin: 0 auto; border-radius: {{RADIUS}};">
    </td>
    <td style="width: 50%; border: none; vertical-align: top; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0;">
      <img src="https://iph.href.lu/600x600?text=配图二" alt="" style="max-width: 100%; height: auto; display: block; margin: 0 auto; border-radius: {{RADIUS}};">
    </td>
  </tr>
</table>
```

> 图片一律 `max-width: 100%; height: auto`，不写 `width: 100%`（小图会被拉糊）。本地图片可以正常预览，点「复制到公众号」时会自动替换成等比占位图，正式发布前在公众号里重新上传替换。

### 7.3 待补素材占位块（原文写着「配图 / 录屏待补」时）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 16px; margin-bottom: 16px; border-collapse: separate; border-spacing: 0;">
  <tr>
    <td style="background-color: {{SURFACE}}; border: none; border-width: 1px; border-style: dashed; border-color: {{BORDER}}; padding-top: 22px; padding-right: 16px; padding-bottom: 22px; padding-left: 16px; text-align: center;">
      <p style="margin: 0; font-size: 13px; line-height: 1.7; color: {{MUTED}}; letter-spacing: 0.06em;"><span leaf="">【待补素材：这里是一张流程截图 / 一段演示 GIF】</span></p>
    </td>
  </tr>
</table>
```

> 四周虚线框只用于这种居中占位块，不要拿来框标题或正文。

---

## 8. 分隔与装饰

### 8.1 细线

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 22px; margin-bottom: 22px;">
  <tr>
    <td style="height: 1px; background-color: {{BORDER}}; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
  </tr>
</table>
```

### 8.2 符号分割线

```html
<p style="margin-top: 22px; margin-bottom: 22px; font-size: 15px; line-height: 1.5; letter-spacing: 10px; color: {{PRIMARY}}; text-align: center;"><span leaf="">· · · ✦ · · ·</span></p>
```

---

## 9. 代码与提示

### 9.1 代码块（逐行 `<p>`，不用 `white-space: pre`）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 12px; margin-bottom: 16px; border-collapse: separate; border-spacing: 0; border-radius: {{RADIUS}};">
  <tr>
    <td style="background-color: {{CODE_BG}}; border: none; border-radius: {{RADIUS}}; padding-top: 14px; padding-right: 16px; padding-bottom: 14px; padding-left: 16px; text-align: left; word-break: break-all;">
      <p style="margin: 0; font-size: 13px; line-height: 1.65; color: {{CODE_TEXT}}; font-family: {{FONT_MONO}};"><span leaf="">第一行代码</span></p>
      <p style="margin: 0; font-size: 13px; line-height: 1.65; color: {{CODE_TEXT}}; font-family: {{FONT_MONO}};"><span leaf="">　　第二行带一级缩进（用全角空格）</span></p>
      <p style="margin: 0; font-size: 13px; line-height: 1.65; color: {{CODE_TEXT}}; font-family: {{FONT_MONO}};"><span leaf="">　　　　print("更深一级缩进再叠两个全角空格")</span></p>
    </td>
  </tr>
</table>
```

说明：代码内容原样保留，半角标点不要转全角；但 HTML 里的 `<`、`>` 要写成 `&lt;`、`&gt;`。长行靠 `word-break: break-all` 折行，不用 `white-space: pre/pre-wrap`。

### 9.2 提示条

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 16px; margin-bottom: 16px; border-collapse: separate; border-spacing: 0; border-radius: {{RADIUS}};">
  <tr>
    <td style="background-color: {{PRIMARY_SOFT}}; border: none; border-left-width: 3px; border-left-style: solid; border-left-color: {{PRIMARY}}; padding-top: 11px; padding-right: 14px; padding-bottom: 11px; padding-left: 14px; border-radius: {{RADIUS}};">
      <p style="margin: 0; font-size: 14px; line-height: 1.75; color: {{TEXT}}; text-align: left;"><span leaf="">提示原文。</span></p>
    </td>
  </tr>
</table>
```

### 9.3 警示条（少量使用）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 16px; margin-bottom: 16px; border-collapse: separate; border-spacing: 0; border-radius: {{RADIUS}};">
  <tr>
    <td style="background-color: {{SURFACE}}; border: none; border-left-width: 3px; border-left-style: solid; border-left-color: {{ACCENT}}; padding-top: 11px; padding-right: 14px; padding-bottom: 11px; padding-left: 14px; border-radius: {{RADIUS}};">
      <p style="margin: 0; font-size: 14px; line-height: 1.75; color: {{TEXT}}; text-align: left;"><span leaf="">需要留意的原文。</span></p>
    </td>
  </tr>
</table>
```

### 9.4 行内代码

```html
<span style="font-family: {{FONT_MONO}}; font-size: 14px; background-color: {{SURFACE}}; color: {{PRIMARY_DARK}}; padding-left: 4px; padding-right: 4px; border-radius: 3px;"><span leaf="">npm install</span></span>
```

> 行内命令/变量/短代码用它；它属于代码区，内部半角符号不需要转全角。

---

## 10. 外链脚注（原文含外部链接时）

公众号正文里的外部网址不能点击，直接留 `<a href="https://…">` 会被过滤成裸网址。处理方式：链接文字保留，后面跟上标序号；文末统一列参考资料。

### 10.1 正文里的上标

```html
<span style="font-size: 15px; line-height: 1.85; color: {{TEXT}};"><span leaf="">链接文字</span></span><sup style="font-size: 11px; color: {{PRIMARY_DARK}}; vertical-align: super; line-height: 1;"><span leaf="">[1]</span></sup>
```

### 10.2 文末参考资料

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 26px;">
  <tr>
    <td style="border: none; border-top-width: 1px; border-top-style: solid; border-top-color: {{BORDER}}; padding-top: 12px; padding-right: 0; padding-bottom: 0; padding-left: 0;">
      <p style="margin: 0; margin-bottom: 8px; font-size: 13px; font-weight: bold; color: {{MUTED}}; letter-spacing: 0.08em; line-height: 1.6;"><span leaf="">参考资料</span></p>
      <p style="margin: 0; margin-bottom: 6px; font-size: 12px; line-height: 1.7; color: {{MUTED}}; word-break: break-all; text-align: left;"><span leaf="">[1] 页面标题：https://example.com/article</span></p>
    </td>
  </tr>
</table>
```

> 按首次出现顺序编号 `[1] [2] …`，同一个网址复用同一编号；文中没有外链就不要生成这个区块。

---

## 11. 结尾区

### 11.1 行动区（原文已有报名/关注/引导语时）

```html
<table border="0" cellpadding="0" cellspacing="0" style="margin-top: 20px; margin-bottom: 20px; margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 0;">
  <tr>
    <td style="background-color: {{PRIMARY}}; color: #ffffff; border: none; border-radius: 24px; padding-top: 11px; padding-right: 26px; padding-bottom: 11px; padding-left: 26px; font-size: 15px; font-weight: bold; line-height: 1.5; text-align: center;"><span leaf="">原文中的行动指引</span></td>
  </tr>
</table>
```

> 只把原文里的行动指引做成按钮样式，不要新增一句。

### 11.2 文末签名区（默认追加，每篇末尾有且仅有一处）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 26px; border-collapse: separate; border-spacing: 0; border-radius: {{RADIUS}};">
  <tr>
    <td style="background-color: {{PRIMARY_SOFT}}; border: none; border-top-width: 2px; border-top-style: solid; border-top-color: {{PRIMARY}}; border-radius: {{RADIUS}}; padding-top: 14px; padding-right: 16px; padding-bottom: 14px; padding-left: 16px;">
      <p style="margin: 0; margin-bottom: 6px; font-size: 14px; line-height: 1.8; color: {{TEXT}}; text-align: left;"><span leaf="">我是 {{作者名}}，{{一句话简介，如：长期关注 AI 与效率工具}}。</span></p>
      <p style="margin: 0; font-size: 14px; line-height: 1.8; color: {{TEXT}}; text-align: left;"><span leaf="">觉得这篇有用的话，欢迎点赞、转发、推荐，下篇见。</span></p>
    </td>
  </tr>
</table>
```

> 规则：
> - 用户给了署名/简介就替换 `{{作者名}}`、`{{一句话简介}}`；没给就保留占位，并在交付时提醒替换。
> - 原文末尾已经有作者签名、互动引导的，把原文那段**并入**这一张卡，不再另写一段。
> - 全文只出现一次，放在参考资料之后、文章最末。

### 11.3 文末互动三联卡（`light/bold` 档，放在签名卡之后）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 22px; margin-bottom: 4px; border-collapse: separate; border-spacing: 0; border-radius: {{RADIUS}};">
  <tr>
    <td style="background-color: {{SURFACE}}; border: none; border-width: 1px; border-style: solid; border-color: {{BORDER}}; border-radius: {{RADIUS}}; padding-top: 24px; padding-right: 16px; padding-bottom: 18px; padding-left: 16px; text-align: center;">
      <p style="margin: 0; margin-bottom: 18px; font-size: 13px; font-weight: bold; color: {{TITLE}}; line-height: 1.75; letter-spacing: 0.01em; text-align: center;"><span leaf="">{{互动引导语，一句话}}</span></p>
      <table border="0" cellpadding="0" cellspacing="0" style="margin-top: 0; margin-bottom: 0; margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 18px;">
        <tr>
          <td style="border: none; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; text-align: center; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 42px; height: 42px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: {{BORDER}}; border-radius: 12px; text-align: center; vertical-align: middle; line-height: 0; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="{{PRIMARY_DARK}}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="display: block; margin: 0 auto;"><path d="M7 10.5v9.2H4.4a1 1 0 0 1-1-1v-7.2a1 1 0 0 1 1-1H7z"/><path d="M7 10.5l3.4-6.8a1.5 1.5 0 0 1 2.8.8v4.9h4.7a1.8 1.8 0 0 1 1.8 2.1l-1.1 6.6a2 2 0 0 1-2 1.6H7"/></svg></td>
              </tr>
            </table>
            <p style="margin: 7px 0 0; font-size: 11px; font-weight: bold; color: {{MUTED}}; line-height: 1.4; letter-spacing: 0.04em; text-align: center;"><span leaf="">点赞</span></p>
          </td>
          <td style="border: none; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; text-align: center; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 42px; height: 42px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: {{BORDER}}; border-radius: 12px; text-align: center; vertical-align: middle; line-height: 0; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="{{PRIMARY_DARK}}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="display: block; margin: 0 auto;"><path d="M7 17L17 7"/><path d="M9 7h8v8"/></svg></td>
              </tr>
            </table>
            <p style="margin: 7px 0 0; font-size: 11px; font-weight: bold; color: {{MUTED}}; line-height: 1.4; letter-spacing: 0.04em; text-align: center;"><span leaf="">转发</span></p>
          </td>
          <td style="border: none; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; text-align: center; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 42px; height: 42px; background-color: {{PRIMARY_SOFT}}; border: none; border-width: 1px; border-style: solid; border-color: {{PRIMARY}}; border-radius: 12px; text-align: center; vertical-align: middle; line-height: 0; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="{{PRIMARY}}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="display: block; margin: 0 auto;"><path d="M12 3.6l2.6 5.4 5.9.8-4.3 4.1 1 5.9-5.2-2.8-5.2 2.8 1-5.9-4.3-4.1 5.9-.8z"/></svg></td>
              </tr>
            </table>
            <p style="margin: 7px 0 0; font-size: 11px; font-weight: bold; color: {{PRIMARY}}; line-height: 1.4; letter-spacing: 0.04em; text-align: center;"><span leaf="">推荐</span></p>
          </td>
        </tr>
      </table>
      <p style="margin: 16px 0 0; font-size: 9px; color: {{MUTED}}; letter-spacing: 0.24em; line-height: 1.5; text-align: center; font-family: {{FONT_MONO}};"><span leaf="">THANKS FOR READING</span></p>
    </td>
  </tr>
</table>
```

> 引导语只能基于原文/用户提供（`light` 档写一句中性互动；`bold` 档可重写 CTA）；三块 42×42 圆角图标块 + 11px 标签，前两块白底描边、第三块「推荐」浅主色底 + 主色描边；图标是 20px 内联 SVG 线描（点赞 / 转发 / 星标），**下方文字标签不能省**——个别编辑器版本清掉 SVG 时还有标签兜底。`strict` 档不生成这张卡。

---

## 12. 按文章类型的组合参考

| 文章类型 | 核心组合 | 可加点缀 |
|----------|----------|----------|
| 行业 / 财经分析 | 标题 · 导语卡 · 章节（竖条/序号）· 数据表/数据条 · 要点卡 | 引用、细线 |
| 教程 / 攻略 / 清单 | 标题 · 序号章节 · 编号步骤卡 · 提示条 · 代码块 | 要点卡、警示条 |
| 深度技术 / 极客 | 标题 · 导语段 · 序号章节 · 深色卡/代码块 · 要点卡 | 引用、细线 |
| 评测 / 工具盘点 | 标题 · 要点卡 ×N（每款一张）· 数据条 | 标签行（用嵌套 table 做胶囊）、提示条 |
| 人物 / 深度叙事 | 标题 · 导语（可引用卡）· 首行缩进段落 · 金句 · 单图 | 符号分隔线 |
| 生活 / 情感随笔 | 标题 · 首行缩进段落 · 居中金句 · 单图 | 细线、符号分隔线 |
| 活动 / 促销 / 招生 | 顶部色块 Banner 卡 · 编号卖点卡 · 价格区 · 行动区 | 数据条 |
| 职场 / 成长思考 | 标题 · 序号章节 · 正文 · 左侧蓝线信息框 | 细线、下划线强调 |
