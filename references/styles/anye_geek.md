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

## 丰富组件（展开即用）

> 下面组件已按本风格令牌展开成真实色值，可直接取用；`{{占位}}` 换成原文文字，用不上的行/块整行删掉。装配时**优先用本包展开组件**，`components.md` 里的通用组件作为补充与兜底。骨架中的标题区、目录卡、标题上方装饰、金句、要点卡、步骤、分割线、签名区都可替换为以下版本。

> 新增辅助色：`ACCENT #22d3ee`（荧光青）、`ACCENT2 #4b5563`（石墨灰）

### A. 封面标题卡

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 0; margin-bottom: 22px; border-collapse: separate; border-spacing: 0; border-radius: 8px;">
  <tr>
    <td style="background-color: #1e1e2e; border: none; border-radius: 8px; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0;">
      <table border="0" cellpadding="0" cellspacing="0" style="width: 100%;">
        <tr>
          <td style="background-color: #161622; border: none; border-radius: 8px 8px 0 0; padding-top: 9px; padding-right: 14px; padding-bottom: 9px; padding-left: 14px; text-align: left;">
            <table border="0" cellpadding="0" cellspacing="0" style="width: 100%;">
              <tr>
                <td style="width: 9px; border: none;"><table border="0" cellpadding="0" cellspacing="0" style="border-collapse: separate; border-spacing: 0;"><tr><td style="width: 7px; height: 7px; background-color: #a78bfa; border: none; border-radius: 4px; font-size: 0; line-height: 0;"><span leaf=""><br></span></td></tr></table></td>
                <td style="width: 9px; border: none;"><table border="0" cellpadding="0" cellspacing="0" style="border-collapse: separate; border-spacing: 0;"><tr><td style="width: 7px; height: 7px; background-color: #22d3ee; border: none; border-radius: 4px; font-size: 0; line-height: 0;"><span leaf=""><br></span></td></tr></table></td>
                <td style="width: 9px; border: none;"><table border="0" cellpadding="0" cellspacing="0" style="border-collapse: separate; border-spacing: 0;"><tr><td style="width: 7px; height: 7px; background-color: #4b5563; border: none; border-radius: 4px; font-size: 0; line-height: 0;"><span leaf=""><br></span></td></tr></table></td>
                <td style="border: none; padding-left: 10px; font-size: 11px; color: #8b8fa3; font-family: 'Courier New',Courier,monospace; text-align: right; line-height: 1.4;"><span leaf="">{{~/article.md}}</span></td>
              </tr>
            </table>
          </td>
        </tr>
        <tr>
          <td style="background-color: #1e1e2e; border: none; border-radius: 0 0 8px 8px; padding-top: 20px; padding-right: 18px; padding-bottom: 20px; padding-left: 18px; text-align: left;">
            <p style="margin: 0; margin-bottom: 8px; font-size: 12px; line-height: 1.5; color: #22d3ee; font-family: 'Courier New',Courier,monospace; letter-spacing: 0.08em;"><span leaf="">&gt; {{CATEGORY}}</span></p>
            <p style="margin: 0; margin-bottom: 10px; font-size: 22px; font-weight: bold; color: #f4f4f8; line-height: 1.45;"><span leaf="">{{文章主标题}}</span></p>
            <table border="0" cellpadding="0" cellspacing="0" style="margin-bottom: 10px;">
              <tr>
                <td style="width: 36px; height: 2px; background-color: #a78bfa; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
                <td style="width: 10px; height: 2px; background-color: #22d3ee; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
              </tr>
            </table>
            <p style="margin: 0; font-size: 14px; line-height: 1.75; color: #a9b0c3;"><span leaf="">{{副标题或一句话导语}}</span></p>
          </td>
        </tr>
      </table>
    </td>
  </tr>
</table>
```

### B. 目录卡（横向滑动卡片条；章节 ≥ 3 时使用，标题照抄原标题 + 编号；首卡主色高亮、flex 自动等高）

```html
<section style="margin: 0 0 22px; text-align: left;">
  <table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-bottom: 10px;">
    <tr>
      <td style="width: 3px; background-color: #6d4fd1; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
      <td style="border: none; padding-left: 8px; font-size: 13px; font-weight: bold; color: #111111; letter-spacing: 0.1em; line-height: 1.5; text-align: left;"><span leaf="">目录</span><span style="color: #6b7280; font-weight: normal; font-size: 10px; font-family: 'Courier New',Courier,monospace; letter-spacing: 0.12em;"><span leaf="">　INDEX</span></span></td>
      <td style="border: none; font-size: 10px; font-weight: bold; color: #6d4fd1; letter-spacing: 0.04em; line-height: 1.5; text-align: right;"><span leaf="">左右滑动 →</span></td>
    </tr>
  </table>
  <section style="display: flex; overflow-x: auto; -webkit-overflow-scrolling: touch; padding-top: 2px; padding-bottom: 8px; text-align: left;">
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #6d4fd1; border: none; border-radius: 8px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #ffffff; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 01</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #ffffff; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题一}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #e6e0ff; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标一}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #e5e7eb; border-radius: 8px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #6d4fd1; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 02</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #111111; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题二}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #6b7280; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标二}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #e5e7eb; border-radius: 8px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #6d4fd1; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 03</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #111111; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题三}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #6b7280; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标三}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #e5e7eb; border-radius: 8px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #6d4fd1; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 04</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #111111; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题四}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #6b7280; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标四}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #e5e7eb; border-radius: 8px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #6d4fd1; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 05</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #111111; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题五}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #6b7280; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标五}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #e5e7eb; border-radius: 8px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #6d4fd1; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 06</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #111111; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题六}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #6b7280; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标六}}</span></p>
      </section>
  </section>
</section>
```

### C. 金句 / 引用卡

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 18px; margin-bottom: 18px; border-collapse: separate; border-spacing: 0; border-radius: 8px;">
  <tr>
    <td style="background-color: #1e1e2e; border: none; border-left-width: 3px; border-left-style: solid; border-left-color: #a78bfa; border-radius: 8px; padding-top: 16px; padding-right: 18px; padding-bottom: 16px; padding-left: 18px; text-align: left;">
      <p style="margin: 0; margin-bottom: 8px; font-size: 11px; line-height: 1.5; color: #22d3ee; font-family: 'Courier New',Courier,monospace; letter-spacing: 0.1em; text-align: left;"><span leaf="">// quote</span></p>
      <p style="margin: 0; margin-bottom: 8px; font-size: 16px; font-weight: bold; color: #f1f2f8; line-height: 1.8; text-align: left;"><span leaf="">{{金句原文}}</span></p>
      <p style="margin: 0; font-size: 12px; color: #8f95ad; text-align: left;"><span leaf="">—— {{出处}}</span></p>
    </td>
  </tr>
</table>
```

### D. 要点 / 小贴士卡

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 16px; margin-bottom: 16px; border-collapse: separate; border-spacing: 0; border-radius: 8px;">
  <tr>
    <td style="background-color: #1e1e2e; border: none; border-radius: 8px; padding-top: 16px; padding-right: 18px; padding-bottom: 16px; padding-left: 18px; text-align: left;">
      <p style="margin: 0; margin-bottom: 8px; font-size: 11px; line-height: 1.5; color: #22d3ee; font-family: 'Courier New',Courier,monospace; letter-spacing: 0.08em; text-align: left;"><span leaf="">&gt; output</span></p>
      <p style="margin: 0; margin-bottom: 6px; font-size: 14px; line-height: 1.75; color: #e2e8f0; text-align: left;"><span leaf="">▸ {{要点原文一}}</span></p>
      <p style="margin: 0; font-size: 14px; line-height: 1.75; color: #a9b0c3; text-align: left;"><span leaf="">▸ {{要点原文二}}</span></p>
    </td>
  </tr>
</table>
```

### E. 编号步骤卡（示例含两步，按需增减行，序号顺延）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 16px; margin-bottom: 16px; border-collapse: separate; border-spacing: 0; border-radius: 8px;">
  <tr>
    <td style="background-color: #1e1e2e; border: none; border-radius: 8px; padding-top: 4px; padding-right: 16px; padding-bottom: 4px; padding-left: 16px; text-align: left;">
      <table border="0" cellpadding="0" cellspacing="0" style="width: 100%;">
        <tr>
          <td style="width: 38px; border: none; border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: #2f2f45; padding-top: 12px; padding-right: 0; padding-bottom: 12px; padding-left: 0; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 26px; height: 26px; background-color: #a78bfa; color: #1e1e2e; border: none; border-radius: 4px; font-size: 12px; font-weight: bold; text-align: center; line-height: 26px; font-family: 'Courier New',Courier,monospace;"><span leaf="">01</span></td>
              </tr>
            </table>
          </td>
          <td style="border: none; border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: #2f2f45; padding-top: 13px; padding-right: 0; padding-bottom: 13px; padding-left: 10px; font-size: 15px; line-height: 1.75; color: #e2e8f0; text-align: left;"><span leaf="">{第一步原文}</span></td>
        </tr>
        <tr>
          <td style="width: 38px; border: none; padding-top: 12px; padding-right: 0; padding-bottom: 12px; padding-left: 0; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 26px; height: 26px; background-color: #a78bfa; color: #1e1e2e; border: none; border-radius: 4px; font-size: 12px; font-weight: bold; text-align: center; line-height: 26px; font-family: 'Courier New',Courier,monospace;"><span leaf="">02</span></td>
              </tr>
            </table>
          </td>
          <td style="border: none; padding-top: 13px; padding-right: 0; padding-bottom: 13px; padding-left: 10px; font-size: 15px; line-height: 1.75; color: #e2e8f0; text-align: left;"><span leaf="">{第二步原文}</span></td>
        </tr>
      </table>
    </td>
  </tr>
</table>
```

### F. 装饰分割线

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 26px; margin-bottom: 26px;">
  <tr>
    <td style="width: 42%; height: 1px; background-color: #e5e7eb; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
    <td style="width: 16%; border: none; text-align: center; font-size: 11px; line-height: 1.2; color: #a78bfa; letter-spacing: 0.12em;"><span leaf="">◆</span></td>
    <td style="width: 42%; height: 1px; background-color: #e5e7eb; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
  </tr>
</table>
```

### G. 文末签名卡

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 26px; border-collapse: separate; border-spacing: 0; border-radius: 8px;">
  <tr>
    <td style="background-color: #1e1e2e; border: none; border-top-width: 2px; border-top-style: solid; border-top-color: #a78bfa; border-radius: 8px; padding-top: 16px; padding-right: 18px; padding-bottom: 16px; padding-left: 18px; text-align: left;">
      <p style="margin: 0; margin-bottom: 6px; font-size: 11px; color: #22d3ee; font-family: 'Courier New',Courier,monospace; letter-spacing: 0.08em; line-height: 1.5; text-align: left;"><span leaf="">// author</span></p>
      <p style="margin: 0; margin-bottom: 6px; font-size: 14px; line-height: 1.8; color: #e2e8f0; text-align: left;"><span leaf="">我是 {{作者名}}，{{一句话简介}}。</span></p>
      <p style="margin: 0; font-size: 13px; line-height: 1.8; color: #a9b0c3; text-align: left;"><span leaf="">觉得这篇有用的话，欢迎点赞、转发、推荐，下篇见。</span></p>
    </td>
  </tr>
</table>
```

### H. 章节标题·进阶版（双行序号 PART + 标题 + 关键词小标 + 细分隔线，推荐替代标志组里的旧版）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 34px; margin-bottom: 16px;">
  <tr>
    <td style="border: none; border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: #e5e7eb; padding-top: 0; padding-right: 0; padding-bottom: 12px; padding-left: 0; text-align: left;">
      <table border="0" cellpadding="0" cellspacing="0" style="width: 100%;">
        <tr>
          <td style="width: 46px; border: none; vertical-align: top; padding-top: 1px;">
            <p style="margin: 0; font-size: 28px; font-weight: bold; color: #6d4fd1; line-height: 1; letter-spacing: -0.5px; font-family: 'Courier New',Courier,monospace; text-align: left;"><span leaf="">01</span></p>
            <p style="margin: 4px 0 0; font-size: 8px; font-weight: bold; color: #6b7280; letter-spacing: 0.18em; line-height: 1.2; font-family: 'Courier New',Courier,monospace; text-align: left;"><span leaf="">PART</span></p>
          </td>
          <td style="border: none; border-left-width: 1px; border-left-style: solid; border-left-color: #e5e7eb; padding-left: 12px; vertical-align: middle;">
            <p style="margin: 0; font-size: 19px; font-weight: bold; color: #111111; line-height: 1.45; letter-spacing: 0.02em; text-align: left;"><span leaf="">{{章节标题}}</span></p>
            <p style="margin: 4px 0 0; font-size: 12px; color: #6b7280; line-height: 1.6; letter-spacing: 0.02em; text-align: left;"><span leaf="">{{关键词小标 · 轻修/激进档填写}}</span></p>
          </td>
        </tr>
      </table>
    </td>
  </tr>
</table>
```

### I. 高亮子标题（辅助强调色，用于 `###` 小节标题或风险/要点段标题）

```html
<p style="margin-top: 22px; margin-bottom: 12px; font-size: 0; line-height: 0; text-align: left;"><span style="display: inline; background-color: #e6fbff; color: #0e7490; font-size: 16px; font-weight: bold; padding-top: 3px; padding-right: 8px; padding-bottom: 3px; padding-left: 8px; border-radius: 4px; letter-spacing: 0.02em; line-height: 1.6;"><span leaf="">{{小节标题}}</span></span></p>
```

### J. 文末互动三联卡（引导语 + 点赞/转发/推荐图标块（内联 SVG）+ 尾部小字，轻修/激进档放在签名卡之后）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 22px; margin-bottom: 4px; border-collapse: separate; border-spacing: 0; border-radius: 8px;">
  <tr>
    <td style="background-color: #1e1e2e; border: none; border-width: 1px; border-style: solid; border-color: #34344c; border-radius: 8px; padding-top: 24px; padding-right: 16px; padding-bottom: 18px; padding-left: 16px; text-align: center;">
      <p style="margin: 0; margin-bottom: 18px; font-size: 13px; font-weight: bold; color: #e2e8f0; line-height: 1.75; letter-spacing: 0.01em; text-align: center;"><span leaf="">{{互动引导语}}</span></p>
      <table border="0" cellpadding="0" cellspacing="0" style="margin-top: 0; margin-bottom: 0; margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 18px;">
        <tr>
          <td style="border: none; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; text-align: center; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 42px; height: 42px; background-color: #161622; border: none; border-width: 1px; border-style: solid; border-color: #3a3a55; border-radius: 12px; text-align: center; vertical-align: middle; line-height: 0; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#9aa3b8" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="display: block; margin: 0 auto;"><path d="M7 10.5v9.2H4.4a1 1 0 0 1-1-1v-7.2a1 1 0 0 1 1-1H7z"/><path d="M7 10.5l3.4-6.8a1.5 1.5 0 0 1 2.8.8v4.9h4.7a1.8 1.8 0 0 1 1.8 2.1l-1.1 6.6a2 2 0 0 1-2 1.6H7"/></svg></td>
              </tr>
            </table>
            <p style="margin: 7px 0 0; font-size: 11px; font-weight: bold; color: #a9b0c3; line-height: 1.4; letter-spacing: 0.04em; text-align: center;"><span leaf="">点赞</span></p>
          </td>
          <td style="border: none; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; text-align: center; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 42px; height: 42px; background-color: #161622; border: none; border-width: 1px; border-style: solid; border-color: #3a3a55; border-radius: 12px; text-align: center; vertical-align: middle; line-height: 0; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#9aa3b8" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="display: block; margin: 0 auto;"><path d="M7 17L17 7"/><path d="M9 7h8v8"/></svg></td>
              </tr>
            </table>
            <p style="margin: 7px 0 0; font-size: 11px; font-weight: bold; color: #a9b0c3; line-height: 1.4; letter-spacing: 0.04em; text-align: center;"><span leaf="">转发</span></p>
          </td>
          <td style="border: none; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; text-align: center; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 42px; height: 42px; background-color: #2a2350; border: none; border-width: 1px; border-style: solid; border-color: #6d4fd1; border-radius: 12px; text-align: center; vertical-align: middle; line-height: 0; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#b9a4ff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="display: block; margin: 0 auto;"><path d="M12 3.6l2.6 5.4 5.9.8-4.3 4.1 1 5.9-5.2-2.8-5.2 2.8 1-5.9-4.3-4.1 5.9-.8z"/></svg></td>
              </tr>
            </table>
            <p style="margin: 7px 0 0; font-size: 11px; font-weight: bold; color: #b9a4ff; line-height: 1.4; letter-spacing: 0.04em; text-align: center;"><span leaf="">推荐</span></p>
          </td>
        </tr>
      </table>
      <p style="margin: 16px 0 0; font-size: 9px; color: #6b7280; letter-spacing: 0.24em; line-height: 1.5; text-align: center; font-family: 'Courier New',Courier,monospace;"><span leaf="">THANKS FOR READING</span></p>
    </td>
  </tr>
</table>
```

---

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
