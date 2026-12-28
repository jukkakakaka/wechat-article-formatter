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

## 丰富组件（展开即用）

> 下面组件已按本风格令牌展开成真实色值，可直接取用；`{{占位}}` 换成原文文字，用不上的行/块整行删掉。装配时**优先用本包展开组件**，`components.md` 里的通用组件作为补充与兜底。骨架中的标题区、目录卡、标题上方装饰、金句、要点卡、步骤、分割线、签名区都可替换为以下版本。

> 新增辅助色：`ACCENT #333333`（墨黑）、`ACCENT2 #7c8ba1`（冷灰）

### A. 封面标题卡

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 0; margin-bottom: 24px;">
  <tr>
    <td style="border: none; padding-top: 4px; padding-right: 0; padding-bottom: 4px; padding-left: 0; text-align: left;">
      <table border="0" cellpadding="0" cellspacing="0" style="margin-bottom: 12px;">
        <tr>
          <td style="background-color: #2b5fad; border: none; padding-top: 3px; padding-right: 9px; padding-bottom: 3px; padding-left: 9px; font-size: 11px; font-weight: bold; color: #ffffff; letter-spacing: 0.08em; line-height: 1.5;"><span leaf="">{{栏目名}}</span></td>
        </tr>
      </table>
      <p style="margin: 0; margin-bottom: 12px; font-size: 26px; font-weight: bold; color: #1a1a1a; line-height: 1.4; letter-spacing: 0.01em;"><span leaf="">{{文章主标题}}</span></p>
      <table border="0" cellpadding="0" cellspacing="0" style="margin-bottom: 10px;">
        <tr>
          <td style="width: 46px; height: 3px; background-color: #2b5fad; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
          <td style="width: 6px; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
          <td style="width: 130px; height: 1px; background-color: #e0e0e0; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
        </tr>
      </table>
      <p style="margin: 0; font-size: 15px; line-height: 1.75; color: #8a8f96;"><span leaf="">{{副标题或一句话导语}}</span></p>
    </td>
  </tr>
</table>
```

### B. 目录卡（横向滑动卡片条；章节 ≥ 3 时使用，标题照抄原标题 + 编号；首卡主色高亮、flex 自动等高）

```html
<section style="margin: 0 0 22px; text-align: left;">
  <table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-bottom: 10px;">
    <tr>
      <td style="width: 3px; background-color: #2b5fad; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
      <td style="border: none; padding-left: 8px; font-size: 13px; font-weight: bold; color: #1a1a1a; letter-spacing: 0.1em; line-height: 1.5; text-align: left;"><span leaf="">目录</span><span style="color: #8a8f96; font-weight: normal; font-size: 10px; font-family: 'Courier New',Courier,monospace; letter-spacing: 0.12em;"><span leaf="">　CONTENTS</span></span></td>
      <td style="border: none; font-size: 10px; font-weight: bold; color: #2b5fad; letter-spacing: 0.04em; line-height: 1.5; text-align: right;"><span leaf="">左右滑动 →</span></td>
    </tr>
  </table>
  <section style="display: flex; overflow-x: auto; -webkit-overflow-scrolling: touch; padding-top: 2px; padding-bottom: 8px; text-align: left;">
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #2b5fad; border: none; border-radius: 0px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #ffffff; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 01</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #ffffff; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题一}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #dde7f5; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标一}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #e0e0e0; border-radius: 0px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #2b5fad; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 02</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #1a1a1a; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题二}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #8a8f96; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标二}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #e0e0e0; border-radius: 0px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #2b5fad; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 03</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #1a1a1a; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题三}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #8a8f96; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标三}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #e0e0e0; border-radius: 0px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #2b5fad; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 04</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #1a1a1a; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题四}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #8a8f96; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标四}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #e0e0e0; border-radius: 0px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #2b5fad; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 05</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #1a1a1a; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题五}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #8a8f96; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标五}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #e0e0e0; border-radius: 0px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #2b5fad; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 06</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #1a1a1a; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题六}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #8a8f96; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标六}}</span></p>
      </section>
  </section>
</section>
```

### C. 金句 / 引用卡

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 20px; margin-bottom: 20px; border-collapse: separate; border-spacing: 0;">
  <tr>
    <td style="border: none; border-left-width: 4px; border-left-style: solid; border-left-color: #2b5fad; padding-top: 4px; padding-right: 0; padding-bottom: 4px; padding-left: 14px; text-align: left;">
      <p style="margin: 0; margin-bottom: 6px; font-size: 16px; font-weight: bold; color: #1f4a8c; line-height: 1.9; text-align: left;"><span leaf="">{{金句原文}}</span></p>
      <p style="margin: 0; font-size: 12px; color: #8a8f96; letter-spacing: 0.04em; text-align: left;"><span leaf="">—— {{出处}}</span></p>
    </td>
  </tr>
</table>
```

### D. 要点 / 小贴士卡

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 16px; margin-bottom: 16px; border-collapse: separate; border-spacing: 0;">
  <tr>
    <td style="background-color: #f0f4fb; border: none; border-left-width: 3px; border-left-style: solid; border-left-color: #2b5fad; padding-top: 12px; padding-right: 16px; padding-bottom: 12px; padding-left: 16px; text-align: left;">
      <p style="margin: 0; margin-bottom: 4px; font-size: 13px; font-weight: bold; color: #1f4a8c; line-height: 1.6; text-align: left;"><span leaf="">{{小标题}}</span></p>
      <p style="margin: 0; font-size: 14px; line-height: 1.8; color: #444444; text-align: left;"><span leaf="">{{卡片正文原文}}</span></p>
    </td>
  </tr>
</table>
```

### E. 编号步骤卡（示例含两步，按需增减行，序号顺延）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 16px; margin-bottom: 16px; border-collapse: separate; border-spacing: 0; border-radius: 0px;">
  <tr>
    <td style="background-color: #ffffff; border: none; border-radius: 0px; padding-top: 4px; padding-right: 16px; padding-bottom: 4px; padding-left: 16px; text-align: left;">
      <table border="0" cellpadding="0" cellspacing="0" style="width: 100%;">
        <tr>
          <td style="width: 38px; border: none; border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: #e0e0e0; padding-top: 12px; padding-right: 0; padding-bottom: 12px; padding-left: 0; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 26px; height: 26px; background-color: #f0f4fb; color: #2b5fad; border: none; border-radius: 0px; font-size: 12px; font-weight: bold; text-align: center; line-height: 26px; font-family: 'Courier New',Courier,monospace;"><span leaf="">01</span></td>
              </tr>
            </table>
          </td>
          <td style="border: none; border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: #e0e0e0; padding-top: 13px; padding-right: 0; padding-bottom: 13px; padding-left: 10px; font-size: 15px; line-height: 1.75; color: #444444; text-align: left;"><span leaf="">{第一步原文}</span></td>
        </tr>
        <tr>
          <td style="width: 38px; border: none; padding-top: 12px; padding-right: 0; padding-bottom: 12px; padding-left: 0; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 26px; height: 26px; background-color: #f0f4fb; color: #2b5fad; border: none; border-radius: 0px; font-size: 12px; font-weight: bold; text-align: center; line-height: 26px; font-family: 'Courier New',Courier,monospace;"><span leaf="">02</span></td>
              </tr>
            </table>
          </td>
          <td style="border: none; padding-top: 13px; padding-right: 0; padding-bottom: 13px; padding-left: 10px; font-size: 15px; line-height: 1.75; color: #444444; text-align: left;"><span leaf="">{第二步原文}</span></td>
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
    <td style="width: 42%; height: 1px; background-color: #e0e0e0; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
    <td style="width: 16%; border: none; text-align: center; font-size: 11px; line-height: 1.2; color: #2b5fad; letter-spacing: 0.12em;"><span leaf="">／</span></td>
    <td style="width: 42%; height: 1px; background-color: #e0e0e0; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
  </tr>
</table>
```

### G. 文末签名卡

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 26px; border-collapse: separate; border-spacing: 0;">
  <tr>
    <td style="border: none; border-top-width: 2px; border-top-style: solid; border-top-color: #1a1a1a; padding-top: 14px; padding-right: 0; padding-bottom: 0; padding-left: 0; text-align: left;">
      <p style="margin: 0; margin-bottom: 6px; font-size: 12px; font-weight: bold; color: #1f4a8c; letter-spacing: 0.12em; line-height: 1.5; text-align: left;"><span leaf="">关于作者</span></p>
      <p style="margin: 0; margin-bottom: 6px; font-size: 14px; line-height: 1.8; color: #444444; text-align: left;"><span leaf="">我是 {{作者名}}，{{一句话简介}}。</span></p>
      <p style="margin: 0; font-size: 14px; line-height: 1.8; color: #8a8f96; text-align: left;"><span leaf="">觉得这篇有用的话，欢迎点赞、转发、推荐，下篇见。</span></p>
    </td>
  </tr>
</table>
```

### H. 章节标题·进阶版（双行序号 PART + 标题 + 关键词小标 + 细分隔线，推荐替代标志组里的旧版）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 34px; margin-bottom: 16px;">
  <tr>
    <td style="border: none; border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: #e0e0e0; padding-top: 0; padding-right: 0; padding-bottom: 12px; padding-left: 0; text-align: left;">
      <table border="0" cellpadding="0" cellspacing="0" style="width: 100%;">
        <tr>
          <td style="width: 46px; border: none; vertical-align: top; padding-top: 1px;">
            <p style="margin: 0; font-size: 28px; font-weight: bold; color: #2b5fad; line-height: 1; letter-spacing: -0.5px; font-family: 'Courier New',Courier,monospace; text-align: left;"><span leaf="">01</span></p>
            <p style="margin: 4px 0 0; font-size: 8px; font-weight: bold; color: #8a8f96; letter-spacing: 0.18em; line-height: 1.2; font-family: 'Courier New',Courier,monospace; text-align: left;"><span leaf="">PART</span></p>
          </td>
          <td style="border: none; border-left-width: 1px; border-left-style: solid; border-left-color: #e0e0e0; padding-left: 12px; vertical-align: middle;">
            <p style="margin: 0; font-size: 19px; font-weight: bold; color: #1a1a1a; line-height: 1.45; letter-spacing: 0.02em; text-align: left;"><span leaf="">{{章节标题}}</span></p>
            <p style="margin: 4px 0 0; font-size: 12px; color: #8a8f96; line-height: 1.6; letter-spacing: 0.02em; text-align: left;"><span leaf="">{{关键词小标 · 轻修/激进档填写}}</span></p>
          </td>
        </tr>
      </table>
    </td>
  </tr>
</table>
```

### I. 高亮子标题（辅助强调色，用于 `###` 小节标题或风险/要点段标题）

```html
<p style="margin-top: 22px; margin-bottom: 12px; font-size: 0; line-height: 0; text-align: left;"><span style="display: inline; background-color: #eef1f6; color: #2b3f5c; font-size: 16px; font-weight: bold; padding-top: 3px; padding-right: 8px; padding-bottom: 3px; padding-left: 8px; border-radius: 4px; letter-spacing: 0.02em; line-height: 1.6;"><span leaf="">{{小节标题}}</span></span></p>
```

### J. 文末互动三联卡（引导语 + 点赞/转发/推荐图标块（内联 SVG）+ 尾部小字，轻修/激进档放在签名卡之后）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 22px; margin-bottom: 4px; border-collapse: separate; border-spacing: 0; border-radius: 0px;">
  <tr>
    <td style="background-color: #f5f7fa; border: none; border-width: 1px; border-style: solid; border-color: #e0e0e0; border-radius: 0px; padding-top: 24px; padding-right: 16px; padding-bottom: 18px; padding-left: 16px; text-align: center;">
      <p style="margin: 0; margin-bottom: 18px; font-size: 13px; font-weight: bold; color: #1a1a1a; line-height: 1.75; letter-spacing: 0.01em; text-align: center;"><span leaf="">{{互动引导语}}</span></p>
      <table border="0" cellpadding="0" cellspacing="0" style="margin-top: 0; margin-bottom: 0; margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 18px;">
        <tr>
          <td style="border: none; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; text-align: center; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 42px; height: 42px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #e0e0e0; border-radius: 12px; text-align: center; vertical-align: middle; line-height: 0; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#1f4a8c" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="display: block; margin: 0 auto;"><path d="M7 10.5v9.2H4.4a1 1 0 0 1-1-1v-7.2a1 1 0 0 1 1-1H7z"/><path d="M7 10.5l3.4-6.8a1.5 1.5 0 0 1 2.8.8v4.9h4.7a1.8 1.8 0 0 1 1.8 2.1l-1.1 6.6a2 2 0 0 1-2 1.6H7"/></svg></td>
              </tr>
            </table>
            <p style="margin: 7px 0 0; font-size: 11px; font-weight: bold; color: #8a8f96; line-height: 1.4; letter-spacing: 0.04em; text-align: center;"><span leaf="">点赞</span></p>
          </td>
          <td style="border: none; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; text-align: center; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 42px; height: 42px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #e0e0e0; border-radius: 12px; text-align: center; vertical-align: middle; line-height: 0; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#1f4a8c" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="display: block; margin: 0 auto;"><path d="M7 17L17 7"/><path d="M9 7h8v8"/></svg></td>
              </tr>
            </table>
            <p style="margin: 7px 0 0; font-size: 11px; font-weight: bold; color: #8a8f96; line-height: 1.4; letter-spacing: 0.04em; text-align: center;"><span leaf="">转发</span></p>
          </td>
          <td style="border: none; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; text-align: center; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 42px; height: 42px; background-color: #f0f4fb; border: none; border-width: 1px; border-style: solid; border-color: #2b5fad; border-radius: 12px; text-align: center; vertical-align: middle; line-height: 0; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#2b5fad" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="display: block; margin: 0 auto;"><path d="M12 3.6l2.6 5.4 5.9.8-4.3 4.1 1 5.9-5.2-2.8-5.2 2.8 1-5.9-4.3-4.1 5.9-.8z"/></svg></td>
              </tr>
            </table>
            <p style="margin: 7px 0 0; font-size: 11px; font-weight: bold; color: #2b5fad; line-height: 1.4; letter-spacing: 0.04em; text-align: center;"><span leaf="">推荐</span></p>
          </td>
        </tr>
      </table>
      <p style="margin: 16px 0 0; font-size: 9px; color: #8a8f96; letter-spacing: 0.24em; line-height: 1.5; text-align: center; font-family: 'Courier New',Courier,monospace;"><span leaf="">THANKS FOR READING</span></p>
    </td>
  </tr>
</table>
```

---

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
