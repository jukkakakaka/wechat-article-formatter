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

## 丰富组件（展开即用）

> 下面组件已按本风格令牌展开成真实色值，可直接取用；`{{占位}}` 换成原文文字，用不上的行/块整行删掉。装配时**优先用本包展开组件**，`components.md` 里的通用组件作为补充与兜底。骨架中的标题区、目录卡、标题上方装饰、金句、要点卡、步骤、分割线、签名区都可替换为以下版本。

> 新增辅助色：`ACCENT #c7a76a`（沙金）、`ACCENT2 #e7b7b0`（藕粉）

### A. 封面标题卡

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 0; margin-bottom: 24px;">
  <tr>
    <td style="border: none; padding-top: 8px; padding-right: 6px; padding-bottom: 6px; padding-left: 6px; text-align: center;">
      <p style="margin: 0; margin-bottom: 10px; font-size: 11px; line-height: 1.5; letter-spacing: 0.28em; color: #4e9f7c; text-align: center; font-family: 'Courier New',Courier,monospace;"><span leaf="">{{栏目}}</span></p>
      <p style="margin: 0; margin-bottom: 10px; font-size: 25px; font-weight: bold; color: #2f4038; line-height: 1.6; letter-spacing: 0.08em; text-align: center; font-family: 'Songti SC','STSong','SimSun',serif;"><span leaf="">{{文章主标题}}</span></p>
      <p style="margin: 0; margin-bottom: 8px; font-size: 13px; line-height: 1.5; letter-spacing: 0.2em; color: #c7a76a; text-align: center;"><span leaf="">— ❀ —</span></p>
      <p style="margin: 0; font-size: 14px; line-height: 1.9; color: #8b9a90; text-align: center; letter-spacing: 0.04em;"><span leaf="">{{副标题或一句话导语}}</span></p>
    </td>
  </tr>
</table>
```

### B. 目录卡（横向滑动卡片条；章节 ≥ 3 时使用，标题照抄原标题 + 编号；首卡主色高亮、flex 自动等高）

```html
<section style="margin: 0 0 22px; text-align: left;">
  <table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-bottom: 10px;">
    <tr>
      <td style="width: 3px; background-color: #4e9f7c; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
      <td style="border: none; padding-left: 8px; font-size: 13px; font-weight: bold; color: #2f4038; letter-spacing: 0.1em; line-height: 1.5; text-align: left;"><span leaf="">目录</span><span style="color: #8b9a90; font-weight: normal; font-size: 10px; font-family: 'Courier New',Courier,monospace; letter-spacing: 0.12em;"><span leaf="">　INDEX</span></span></td>
      <td style="border: none; font-size: 10px; font-weight: bold; color: #4e9f7c; letter-spacing: 0.04em; line-height: 1.5; text-align: right;"><span leaf="">左右滑动 →</span></td>
    </tr>
  </table>
  <section style="display: flex; overflow-x: auto; -webkit-overflow-scrolling: touch; padding-top: 2px; padding-bottom: 8px; text-align: left;">
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #4e9f7c; border: none; border-radius: 2px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #ffffff; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 01</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #ffffff; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题一}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #e4f4ea; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标一}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #dfe8da; border-radius: 2px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #4e9f7c; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 02</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #2f4038; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题二}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #8b9a90; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标二}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #dfe8da; border-radius: 2px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #4e9f7c; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 03</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #2f4038; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题三}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #8b9a90; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标三}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #dfe8da; border-radius: 2px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #4e9f7c; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 04</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #2f4038; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题四}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #8b9a90; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标四}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #dfe8da; border-radius: 2px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #4e9f7c; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 05</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #2f4038; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题五}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #8b9a90; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标五}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #dfe8da; border-radius: 2px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #4e9f7c; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 06</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #2f4038; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题六}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #8b9a90; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标六}}</span></p>
      </section>
  </section>
</section>
```

### C. 金句 / 引用卡

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 22px; margin-bottom: 22px; border-collapse: separate; border-spacing: 0; border-top-width: 1px; border-top-style: solid; border-top-color: #dfe8da; border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: #dfe8da;">
  <tr>
    <td style="border: none; padding-top: 16px; padding-right: 12px; padding-bottom: 14px; padding-left: 12px; text-align: center;">
      <p style="margin: 0; margin-bottom: 6px; font-size: 30px; line-height: 1; color: #7ec8a4; text-align: center; font-family: 'Songti SC','STSong','SimSun',serif;"><span leaf="">“</span></p>
      <p style="margin: 0; margin-bottom: 8px; font-size: 16px; color: #2f4038; line-height: 2.0; letter-spacing: 0.05em; text-align: center; font-family: 'Songti SC','STSong','SimSun',serif;"><span leaf="">{{金句原文}}</span></p>
      <p style="margin: 0; font-size: 11px; color: #8b9a90; letter-spacing: 0.12em; text-align: center; font-family: 'Courier New',Courier,monospace;"><span leaf="">— {{出处}} —</span></p>
    </td>
  </tr>
</table>
```

### D. 要点 / 小贴士卡

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 18px; margin-bottom: 18px; border-collapse: separate; border-spacing: 0; border-radius: 2px; border-width: 1px; border-style: solid; border-color: #dfe8da;">
  <tr>
    <td style="background-color: #f4f8f1; border: none; border-left-width: 3px; border-left-style: solid; border-left-color: #7ec8a4; border-radius: 2px; padding-top: 14px; padding-right: 16px; padding-bottom: 14px; padding-left: 16px; text-align: left;">
      <p style="margin: 0; margin-bottom: 6px; font-size: 12px; font-weight: bold; color: #4e9f7c; letter-spacing: 0.12em; line-height: 1.6; text-align: left;"><span leaf="">小记</span></p>
      <p style="margin: 0; font-size: 15px; line-height: 1.95; color: #3d4a42; text-align: left;"><span leaf="">{{卡片正文原文}}</span></p>
    </td>
  </tr>
</table>
```

### E. 编号步骤卡（示例含两步，按需增减行，序号顺延）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 16px; margin-bottom: 16px; border-collapse: separate; border-spacing: 0; border-radius: 2px;">
  <tr>
    <td style="background-color: #f4f8f1; border: none; border-radius: 2px; padding-top: 4px; padding-right: 16px; padding-bottom: 4px; padding-left: 16px; text-align: left;">
      <table border="0" cellpadding="0" cellspacing="0" style="width: 100%;">
        <tr>
          <td style="width: 38px; border: none; border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: #dfe8da; padding-top: 12px; padding-right: 0; padding-bottom: 12px; padding-left: 0; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 26px; height: 26px; background-color: #eef7f1; color: #4e9f7c; border: none; border-radius: 14px; font-size: 12px; font-weight: bold; text-align: center; line-height: 26px; font-family: 'Courier New',Courier,monospace;"><span leaf="">01</span></td>
              </tr>
            </table>
          </td>
          <td style="border: none; border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: #dfe8da; padding-top: 13px; padding-right: 0; padding-bottom: 13px; padding-left: 10px; font-size: 15px; line-height: 1.75; color: #3d4a42; text-align: left;"><span leaf="">{第一步原文}</span></td>
        </tr>
        <tr>
          <td style="width: 38px; border: none; padding-top: 12px; padding-right: 0; padding-bottom: 12px; padding-left: 0; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 26px; height: 26px; background-color: #eef7f1; color: #4e9f7c; border: none; border-radius: 14px; font-size: 12px; font-weight: bold; text-align: center; line-height: 26px; font-family: 'Courier New',Courier,monospace;"><span leaf="">02</span></td>
              </tr>
            </table>
          </td>
          <td style="border: none; padding-top: 13px; padding-right: 0; padding-bottom: 13px; padding-left: 10px; font-size: 15px; line-height: 1.75; color: #3d4a42; text-align: left;"><span leaf="">{第二步原文}</span></td>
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
    <td style="width: 42%; height: 1px; background-color: #dfe8da; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
    <td style="width: 16%; border: none; text-align: center; font-size: 11px; line-height: 1.2; color: #4e9f7c; letter-spacing: 0.12em;"><span leaf="">❀</span></td>
    <td style="width: 42%; height: 1px; background-color: #dfe8da; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
  </tr>
</table>
```

### G. 文末签名卡

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 26px; border-collapse: separate; border-spacing: 0; border-top-width: 1px; border-top-style: solid; border-top-color: #dfe8da; border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: #dfe8da;">
  <tr>
    <td style="border: none; padding-top: 16px; padding-right: 10px; padding-bottom: 16px; padding-left: 10px; text-align: center;">
      <p style="margin: 0; margin-bottom: 8px; font-size: 13px; line-height: 1.5; letter-spacing: 0.3em; color: #c7a76a; text-align: center;"><span leaf="">· ❀ ·</span></p>
      <p style="margin: 0; margin-bottom: 6px; font-size: 14px; line-height: 1.9; color: #2f4038; text-align: center; font-family: 'Songti SC','STSong','SimSun',serif;"><span leaf="">我是 {{作者名}}，{{一句话简介}}。</span></p>
      <p style="margin: 0; font-size: 13px; line-height: 1.9; color: #8b9a90; text-align: center;"><span leaf="">觉得这篇有用的话，欢迎点赞、转发、推荐，下篇见。</span></p>
    </td>
  </tr>
</table>
```

### H. 章节标题·进阶版（双行序号 PART + 标题 + 关键词小标 + 细分隔线，推荐替代标志组里的旧版）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 34px; margin-bottom: 16px;">
  <tr>
    <td style="border: none; border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: #dfe8da; padding-top: 0; padding-right: 0; padding-bottom: 12px; padding-left: 0; text-align: center;">
      <p style="margin: 0; margin-bottom: 6px; font-size: 11px; font-weight: bold; letter-spacing: 0.22em; color: #4e9f7c; font-family: 'Courier New',Courier,monospace; line-height: 1.5; text-align: center;"><span leaf="">— PART 01 —</span></p>
      <p style="margin: 0; margin-bottom: 4px; font-size: 21px; font-weight: bold; color: #2f4038; line-height: 1.5; letter-spacing: 0.04em; text-align: center; font-family: 'Songti SC','STSong','SimSun',serif;"><span leaf="">{{章节标题}}</span></p>
      <p style="margin: 0; font-size: 12px; color: #8b9a90; line-height: 1.6; letter-spacing: 0.04em; text-align: center;"><span leaf="">{{关键词小标 · 轻修/激进档填写}}</span></p>
    </td>
  </tr>
</table>
```

### I. 高亮子标题（辅助强调色，用于 `###` 小节标题或风险/要点段标题）

```html
<p style="margin-top: 22px; margin-bottom: 12px; font-size: 0; line-height: 0; text-align: left;"><span style="display: inline; background-color: #f7f1e3; color: #8a6b2f; font-size: 16px; font-weight: bold; padding-top: 3px; padding-right: 8px; padding-bottom: 3px; padding-left: 8px; border-radius: 4px; letter-spacing: 0.02em; line-height: 1.6;"><span leaf="">{{小节标题}}</span></span></p>
```

### J. 文末互动三联卡（引导语 + 点赞/转发/推荐图标块（内联 SVG）+ 尾部小字，轻修/激进档放在签名卡之后）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 22px; margin-bottom: 4px; border-collapse: separate; border-spacing: 0; border-radius: 2px;">
  <tr>
    <td style="background-color: #f1f7ef; border: none; border-width: 1px; border-style: solid; border-color: #dfe8da; border-radius: 2px; padding-top: 24px; padding-right: 16px; padding-bottom: 18px; padding-left: 16px; text-align: center;">
      <p style="margin: 0; margin-bottom: 18px; font-size: 13px; font-weight: bold; color: #2f4038; line-height: 1.75; letter-spacing: 0.01em; text-align: center;"><span leaf="">{{互动引导语}}</span></p>
      <table border="0" cellpadding="0" cellspacing="0" style="margin-top: 0; margin-bottom: 0; margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 18px;">
        <tr>
          <td style="border: none; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; text-align: center; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 42px; height: 42px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #dfe8da; border-radius: 12px; text-align: center; vertical-align: middle; line-height: 0; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#4e9f7c" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="display: block; margin: 0 auto;"><path d="M7 10.5v9.2H4.4a1 1 0 0 1-1-1v-7.2a1 1 0 0 1 1-1H7z"/><path d="M7 10.5l3.4-6.8a1.5 1.5 0 0 1 2.8.8v4.9h4.7a1.8 1.8 0 0 1 1.8 2.1l-1.1 6.6a2 2 0 0 1-2 1.6H7"/></svg></td>
              </tr>
            </table>
            <p style="margin: 7px 0 0; font-size: 11px; font-weight: bold; color: #8b9a90; line-height: 1.4; letter-spacing: 0.04em; text-align: center;"><span leaf="">点赞</span></p>
          </td>
          <td style="border: none; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; text-align: center; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 42px; height: 42px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #dfe8da; border-radius: 12px; text-align: center; vertical-align: middle; line-height: 0; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#4e9f7c" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="display: block; margin: 0 auto;"><path d="M7 17L17 7"/><path d="M9 7h8v8"/></svg></td>
              </tr>
            </table>
            <p style="margin: 7px 0 0; font-size: 11px; font-weight: bold; color: #8b9a90; line-height: 1.4; letter-spacing: 0.04em; text-align: center;"><span leaf="">转发</span></p>
          </td>
          <td style="border: none; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; text-align: center; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 42px; height: 42px; background-color: #eef7f1; border: none; border-width: 1px; border-style: solid; border-color: #7ec8a4; border-radius: 12px; text-align: center; vertical-align: middle; line-height: 0; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#7ec8a4" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="display: block; margin: 0 auto;"><path d="M12 3.6l2.6 5.4 5.9.8-4.3 4.1 1 5.9-5.2-2.8-5.2 2.8 1-5.9-4.3-4.1 5.9-.8z"/></svg></td>
              </tr>
            </table>
            <p style="margin: 7px 0 0; font-size: 11px; font-weight: bold; color: #7ec8a4; line-height: 1.4; letter-spacing: 0.04em; text-align: center;"><span leaf="">推荐</span></p>
          </td>
        </tr>
      </table>
      <p style="margin: 16px 0 0; font-size: 9px; color: #8b9a90; letter-spacing: 0.24em; line-height: 1.5; text-align: center; font-family: 'Courier New',Courier,monospace;"><span leaf="">THANKS FOR READING</span></p>
    </td>
  </tr>
</table>
```

---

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
