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

## 丰富组件（展开即用）

> 下面组件已按本风格令牌展开成真实色值，可直接取用；`{{占位}}` 换成原文文字，用不上的行/块整行删掉。装配时**优先用本包展开组件**，`components.md` 里的通用组件作为补充与兜底。骨架中的标题区、目录卡、标题上方装饰、金句、要点卡、步骤、分割线、签名区都可替换为以下版本。

> 新增辅助色：`ACCENT #d4a373`（浅金棕）、`ACCENT2 #f4c9a8`（杏色）

### A. 封面标题卡

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 0; margin-bottom: 24px; border-collapse: separate; border-spacing: 0; border-radius: 14px;">
  <tr>
    <td style="background-color: #fbeee3; border: none; border-radius: 14px; padding-top: 26px; padding-right: 22px; padding-bottom: 24px; padding-left: 22px; text-align: center;">
      <p style="margin: 0; margin-bottom: 10px; font-size: 14px; line-height: 1.5; letter-spacing: 0.4em; color: #d4a373; text-align: center;"><span leaf="">· ✦ ·</span></p>
      <p style="margin: 0; margin-bottom: 12px; font-size: 24px; font-weight: bold; color: #5a4335; text-align: center; line-height: 1.55; letter-spacing: 0.06em; font-family: 'Songti SC','STSong','SimSun',serif;"><span leaf="">{{文章主标题}}</span></p>
      <table border="0" cellpadding="0" cellspacing="0" style="margin-top: 0; margin-bottom: 12px; margin-left: auto; margin-right: auto;">
        <tr>
          <td style="width: 36px; height: 2px; background-color: #e8845a; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
        </tr>
      </table>
      <p style="margin: 0; font-size: 14px; line-height: 1.9; color: #8a7a6d; text-align: center; letter-spacing: 0.03em;"><span leaf="">{{副标题或一句话导语}}</span></p>
    </td>
  </tr>
</table>
```

### B. 目录卡（横向滑动卡片条；章节 ≥ 3 时使用，标题照抄原标题 + 编号；首卡主色高亮、flex 自动等高）

```html
<section style="margin: 0 0 22px; text-align: left;">
  <table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-bottom: 10px;">
    <tr>
      <td style="width: 3px; background-color: #c8643c; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
      <td style="border: none; padding-left: 8px; font-size: 13px; font-weight: bold; color: #5a4335; letter-spacing: 0.1em; line-height: 1.5; text-align: left;"><span leaf="">目录</span><span style="color: #8a7a6d; font-weight: normal; font-size: 10px; font-family: 'Courier New',Courier,monospace; letter-spacing: 0.12em;"><span leaf="">　CONTENTS</span></span></td>
      <td style="border: none; font-size: 10px; font-weight: bold; color: #c8643c; letter-spacing: 0.04em; line-height: 1.5; text-align: right;"><span leaf="">左右滑动 →</span></td>
    </tr>
  </table>
  <section style="display: flex; overflow-x: auto; -webkit-overflow-scrolling: touch; padding-top: 2px; padding-bottom: 8px; text-align: left;">
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #c8643c; border: none; border-radius: 14px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #ffffff; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 01</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #ffffff; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题一}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #fbe3d3; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标一}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #f0dcc8; border-radius: 14px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #c8643c; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 02</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #5a4335; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题二}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #8a7a6d; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标二}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #f0dcc8; border-radius: 14px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #c8643c; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 03</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #5a4335; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题三}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #8a7a6d; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标三}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #f0dcc8; border-radius: 14px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #c8643c; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 04</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #5a4335; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题四}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #8a7a6d; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标四}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #f0dcc8; border-radius: 14px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #c8643c; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 05</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #5a4335; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题五}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #8a7a6d; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标五}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #f0dcc8; border-radius: 14px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #c8643c; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 06</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #5a4335; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题六}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #8a7a6d; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标六}}</span></p>
      </section>
  </section>
</section>
```

### C. 金句 / 引用卡

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 20px; margin-bottom: 20px; border-collapse: separate; border-spacing: 0; border-radius: 14px;">
  <tr>
    <td style="background-color: #fbeee3; border: none; border-radius: 14px; padding-top: 20px; padding-right: 20px; padding-bottom: 18px; padding-left: 20px; text-align: center;">
      <p style="margin: 0; margin-bottom: 6px; font-size: 32px; line-height: 1; color: #d4a373; font-family: 'Songti SC','STSong','SimSun',serif; text-align: center;"><span leaf="">“</span></p>
      <p style="margin: 0; margin-bottom: 8px; font-size: 16px; font-weight: bold; color: #5a4335; line-height: 1.95; letter-spacing: 0.03em; text-align: center; font-family: 'Songti SC','STSong','SimSun',serif;"><span leaf="">{{金句原文}}</span></p>
      <p style="margin: 0; font-size: 12px; color: #8a7a6d; text-align: center;"><span leaf="">—— {{出处或作者}}</span></p>
    </td>
  </tr>
</table>
```

### D. 要点 / 小贴士卡

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 16px; margin-bottom: 16px; border-collapse: separate; border-spacing: 0; border-radius: 14px;">
  <tr>
    <td style="background-color: #fbeee3; border: none; border-radius: 14px; padding-top: 16px; padding-right: 18px; padding-bottom: 16px; padding-left: 18px; text-align: left;">
      <p style="margin: 0; margin-bottom: 6px; font-size: 13px; font-weight: bold; color: #c8643c; letter-spacing: 0.06em; line-height: 1.6; text-align: left;"><span leaf="">✎ {{小标题}}</span></p>
      <p style="margin: 0; font-size: 15px; line-height: 1.9; color: #4a3f37; text-align: left;"><span leaf="">{{卡片正文原文}}</span></p>
    </td>
  </tr>
</table>
```

### E. 编号步骤卡（示例含两步，按需增减行，序号顺延）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 16px; margin-bottom: 16px; border-collapse: separate; border-spacing: 0; border-radius: 14px;">
  <tr>
    <td style="background-color: #fbeee3; border: none; border-radius: 14px; padding-top: 4px; padding-right: 16px; padding-bottom: 4px; padding-left: 16px; text-align: left;">
      <table border="0" cellpadding="0" cellspacing="0" style="width: 100%;">
        <tr>
          <td style="width: 38px; border: none; border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: #f0dcc8; padding-top: 12px; padding-right: 0; padding-bottom: 12px; padding-left: 0; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 26px; height: 26px; background-color: #e8845a; color: #ffffff; border: none; border-radius: 14px; font-size: 12px; font-weight: bold; text-align: center; line-height: 26px; font-family: 'PingFang SC','Microsoft YaHei',sans-serif;"><span leaf="">01</span></td>
              </tr>
            </table>
          </td>
          <td style="border: none; border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: #f0dcc8; padding-top: 13px; padding-right: 0; padding-bottom: 13px; padding-left: 10px; font-size: 15px; line-height: 1.75; color: #4a3f37; text-align: left;"><span leaf="">{第一步原文}</span></td>
        </tr>
        <tr>
          <td style="width: 38px; border: none; padding-top: 12px; padding-right: 0; padding-bottom: 12px; padding-left: 0; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 26px; height: 26px; background-color: #e8845a; color: #ffffff; border: none; border-radius: 14px; font-size: 12px; font-weight: bold; text-align: center; line-height: 26px; font-family: 'PingFang SC','Microsoft YaHei',sans-serif;"><span leaf="">02</span></td>
              </tr>
            </table>
          </td>
          <td style="border: none; padding-top: 13px; padding-right: 0; padding-bottom: 13px; padding-left: 10px; font-size: 15px; line-height: 1.75; color: #4a3f37; text-align: left;"><span leaf="">{第二步原文}</span></td>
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
    <td style="width: 42%; height: 1px; background-color: #f0dcc8; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
    <td style="width: 16%; border: none; text-align: center; font-size: 11px; line-height: 1.2; color: #d4a373; letter-spacing: 0.12em;"><span leaf="">· ✦ ·</span></td>
    <td style="width: 42%; height: 1px; background-color: #f0dcc8; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
  </tr>
</table>
```

### G. 文末签名卡

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 24px; border-collapse: separate; border-spacing: 0; border-radius: 14px;">
  <tr>
    <td style="background-color: #fbeee3; border: none; border-radius: 14px; padding-top: 18px; padding-right: 18px; padding-bottom: 18px; padding-left: 18px; text-align: center;">
      <p style="margin: 0; margin-bottom: 8px; font-size: 13px; line-height: 1.5; letter-spacing: 0.3em; color: #d4a373; text-align: center;"><span leaf="">· ✦ ·</span></p>
      <p style="margin: 0; margin-bottom: 6px; font-size: 14px; line-height: 1.8; color: #5a4335; text-align: center;"><span leaf="">我是 {{作者名}}，{{一句话简介}}。</span></p>
      <p style="margin: 0; font-size: 14px; line-height: 1.8; color: #8a7a6d; text-align: center;"><span leaf="">觉得这篇有用的话，欢迎点赞、转发、推荐，下篇见。</span></p>
    </td>
  </tr>
</table>
```

### H. 章节标题·进阶版（双行序号 PART + 标题 + 关键词小标 + 细分隔线，推荐替代标志组里的旧版）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 34px; margin-bottom: 16px;">
  <tr>
    <td style="border: none; border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: #f0dcc8; padding-top: 0; padding-right: 0; padding-bottom: 12px; padding-left: 0; text-align: center;">
      <p style="margin: 0; margin-bottom: 6px; font-size: 11px; font-weight: bold; letter-spacing: 0.22em; color: #c8643c; font-family: 'Courier New',Courier,monospace; line-height: 1.5; text-align: center;"><span leaf="">— PART 01 —</span></p>
      <p style="margin: 0; margin-bottom: 4px; font-size: 21px; font-weight: bold; color: #5a4335; line-height: 1.5; letter-spacing: 0.04em; text-align: center; font-family: 'Songti SC','STSong','SimSun',serif;"><span leaf="">{{章节标题}}</span></p>
      <p style="margin: 0; font-size: 12px; color: #8a7a6d; line-height: 1.6; letter-spacing: 0.04em; text-align: center;"><span leaf="">{{关键词小标 · 轻修/激进档填写}}</span></p>
    </td>
  </tr>
</table>
```

### I. 高亮子标题（辅助强调色，用于 `###` 小节标题或风险/要点段标题）

```html
<p style="margin-top: 22px; margin-bottom: 12px; font-size: 0; line-height: 0; text-align: left;"><span style="display: inline; background-color: #fbeee3; color: #a95230; font-size: 16px; font-weight: bold; padding-top: 3px; padding-right: 8px; padding-bottom: 3px; padding-left: 8px; border-radius: 4px; letter-spacing: 0.02em; line-height: 1.6;"><span leaf="">{{小节标题}}</span></span></p>
```

### J. 文末互动三联卡（引导语 + 点赞/转发/推荐图标块（内联 SVG）+ 尾部小字，轻修/激进档放在签名卡之后）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 22px; margin-bottom: 4px; border-collapse: separate; border-spacing: 0; border-radius: 14px;">
  <tr>
    <td style="background-color: #fbeee3; border: none; border-width: 1px; border-style: solid; border-color: #f0dcc8; border-radius: 14px; padding-top: 24px; padding-right: 16px; padding-bottom: 18px; padding-left: 16px; text-align: center;">
      <p style="margin: 0; margin-bottom: 18px; font-size: 13px; font-weight: bold; color: #5a4335; line-height: 1.75; letter-spacing: 0.01em; text-align: center;"><span leaf="">{{互动引导语}}</span></p>
      <table border="0" cellpadding="0" cellspacing="0" style="margin-top: 0; margin-bottom: 0; margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 18px;">
        <tr>
          <td style="border: none; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; text-align: center; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 42px; height: 42px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #f0dcc8; border-radius: 12px; text-align: center; vertical-align: middle; line-height: 0; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#c8643c" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="display: block; margin: 0 auto;"><path d="M7 10.5v9.2H4.4a1 1 0 0 1-1-1v-7.2a1 1 0 0 1 1-1H7z"/><path d="M7 10.5l3.4-6.8a1.5 1.5 0 0 1 2.8.8v4.9h4.7a1.8 1.8 0 0 1 1.8 2.1l-1.1 6.6a2 2 0 0 1-2 1.6H7"/></svg></td>
              </tr>
            </table>
            <p style="margin: 7px 0 0; font-size: 11px; font-weight: bold; color: #8a7a6d; line-height: 1.4; letter-spacing: 0.04em; text-align: center;"><span leaf="">点赞</span></p>
          </td>
          <td style="border: none; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; text-align: center; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 42px; height: 42px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #f0dcc8; border-radius: 12px; text-align: center; vertical-align: middle; line-height: 0; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#c8643c" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="display: block; margin: 0 auto;"><path d="M7 17L17 7"/><path d="M9 7h8v8"/></svg></td>
              </tr>
            </table>
            <p style="margin: 7px 0 0; font-size: 11px; font-weight: bold; color: #8a7a6d; line-height: 1.4; letter-spacing: 0.04em; text-align: center;"><span leaf="">转发</span></p>
          </td>
          <td style="border: none; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; text-align: center; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 42px; height: 42px; background-color: #fdf1e8; border: none; border-width: 1px; border-style: solid; border-color: #e8845a; border-radius: 12px; text-align: center; vertical-align: middle; line-height: 0; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#e8845a" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="display: block; margin: 0 auto;"><path d="M12 3.6l2.6 5.4 5.9.8-4.3 4.1 1 5.9-5.2-2.8-5.2 2.8 1-5.9-4.3-4.1 5.9-.8z"/></svg></td>
              </tr>
            </table>
            <p style="margin: 7px 0 0; font-size: 11px; font-weight: bold; color: #e8845a; line-height: 1.4; letter-spacing: 0.04em; text-align: center;"><span leaf="">推荐</span></p>
          </td>
        </tr>
      </table>
      <p style="margin: 16px 0 0; font-size: 9px; color: #8a7a6d; letter-spacing: 0.24em; line-height: 1.5; text-align: center; font-family: 'Courier New',Courier,monospace;"><span leaf="">THANKS FOR READING</span></p>
    </td>
  </tr>
</table>
```

---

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
