# 小红书风 · xiaohongshu

**适用**：好物分享、穿搭美妆、生活方式、面向年轻女性的轻量内容。亲近、明快、有标签感。
**样张**：`references/styles/xiaohongshu.html`

## 令牌

```text
PRIMARY        #ff5e72
PRIMARY_DARK   #e0465a
PRIMARY_SOFT   #fff0f2
BG             #fff9f9
SURFACE        #ffffff
TITLE          #1a1a1a
TEXT           #555555
MUTED          #9a8f90
BORDER         #ffe4e8
ACCENT         #ffb3be
RADIUS         16px
FONT_HEAD      FONT_SANS（加粗）
FONT_BODY      FONT_SANS
FONT_MONO      FONT_MONO（序号）
```

## 行内标记

| 用途 | style 写法 |
|------|-----------|
| 关键词下划线（每段 0–1 处） | `border-bottom-width: 2px; border-bottom-style: solid; border-bottom-color: #ffb3be; font-weight: bold; color: #e0465a;` |
| 锚点加粗（全文 ≤5） | `color: #e0465a; font-weight: bold;` |
| 浅底高亮（原文 `==xx==`，每段 ≤1） | `background-color: #fff0f2; color: #e0465a; padding-left: 4px; padding-right: 4px; border-radius: 8px;` |
| 术语首现（仅首次） | `color: #e0465a;` |

## 标志组件

### 章节标题（珊瑚粉圆角序号 + 标题）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 26px; margin-bottom: 12px;">
  <tr>
    <td style="width: 34px; border: none; vertical-align: middle;">
      <table border="0" cellpadding="0" cellspacing="0" style="border-collapse: separate; border-spacing: 0;">
        <tr>
          <td style="width: 28px; height: 28px; background-color: #ff5e72; border: none; border-radius: 14px; color: #ffffff; font-size: 13px; font-weight: bold; text-align: center; line-height: 28px; font-family: 'Courier New',Courier,monospace;"><span leaf="">01</span></td>
        </tr>
      </table>
    </td>
    <td style="border: none; vertical-align: middle; padding-left: 10px;">
      <p style="margin: 0; font-size: 18px; font-weight: bold; color: #1a1a1a; line-height: 1.5;"><span leaf="">章节标题</span></p>
    </td>
  </tr>
</table>
```

### 大圆角卡片（正文 + 胶囊标签）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 14px; margin-bottom: 16px; border-collapse: separate; border-spacing: 0; border-radius: 16px;">
  <tr>
    <td style="background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #ffe4e8; border-radius: 16px; padding-top: 18px; padding-right: 18px; padding-bottom: 16px; padding-left: 18px;">
      <p style="margin: 0; margin-bottom: 10px; font-size: 15px; line-height: 1.85; color: #555555; text-align: left;"><span leaf="">卡片正文原文，语气亲近，像在跟朋友分享。</span></p>
      <table border="0" cellpadding="0" cellspacing="0" style="border-collapse: separate; border-spacing: 0;">
        <tr>
          <td style="border: none; padding-right: 8px;">
            <table border="0" cellpadding="0" cellspacing="0" style="border-collapse: separate; border-spacing: 0; border-radius: 20px;">
              <tr>
                <td style="background-color: #fff0f2; color: #e0465a; font-size: 12px; font-weight: bold; padding-top: 4px; padding-right: 12px; padding-bottom: 4px; padding-left: 12px; border: none; border-radius: 20px; white-space: nowrap;"><span leaf=""># 标签一</span></td>
              </tr>
            </table>
          </td>
          <td style="border: none;">
            <table border="0" cellpadding="0" cellspacing="0" style="border-collapse: separate; border-spacing: 0; border-radius: 20px;">
              <tr>
                <td style="background-color: #fff0f2; color: #e0465a; font-size: 12px; font-weight: bold; padding-top: 4px; padding-right: 12px; padding-bottom: 4px; padding-left: 12px; border: none; border-radius: 20px; white-space: nowrap;"><span leaf=""># 标签二</span></td>
              </tr>
            </table>
          </td>
        </tr>
      </table>
    </td>
  </tr>
</table>
```

## 丰富组件（展开即用）

> 下面组件已按本风格令牌展开成真实色值，可直接取用；`{{占位}}` 换成原文文字，用不上的行/块整行删掉。装配时**优先用本包展开组件**，`components.md` 里的通用组件作为补充与兜底。骨架中的标题区、目录卡、标题上方装饰、金句、要点卡、步骤、分割线、签名区都可替换为以下版本。

> 新增辅助色：`ACCENT #ffb3be`（樱花粉）、`ACCENT2 #ffd166`（奶油黄，胶带/标签）

### A. 封面标题卡

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 0; margin-bottom: 22px; border-collapse: separate; border-spacing: 0; border-radius: 18px;">
  <tr>
    <td style="background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #ffe4e8; border-radius: 18px; padding-top: 22px; padding-right: 18px; padding-bottom: 18px; padding-left: 18px; text-align: center;">
      <table border="0" cellpadding="0" cellspacing="0" style="margin-top: 0; margin-bottom: 12px; margin-left: auto; margin-right: auto;">
        <tr>
          <td style="background-color: #fff0f2; color: #e0465a; border: none; border-radius: 20px; padding-top: 4px; padding-right: 12px; padding-bottom: 4px; padding-left: 12px; font-size: 12px; font-weight: bold; line-height: 1.5;"><span leaf="">✨ {{姐妹们看过来}}</span></td>
        </tr>
      </table>
      <p style="margin: 0; margin-bottom: 8px; font-size: 23px; font-weight: bold; color: #1a1a1a; line-height: 1.45; text-align: center;"><span leaf="">{{文章主标题}}</span></p>
      <p style="margin: 0; margin-bottom: 14px; font-size: 14px; line-height: 1.75; color: #555555; text-align: center;"><span leaf="">{{副标题或一句话导语}}</span></p>
      <table border="0" cellpadding="0" cellspacing="0" style="margin-top: 0; margin-bottom: 0; margin-left: auto; margin-right: auto;">
        <tr>
          <td style="background-color: #fff0f2; color: #e0465a; border: none; border-radius: 20px; padding-top: 3px; padding-right: 10px; padding-bottom: 3px; padding-left: 10px; font-size: 11px; font-weight: bold; line-height: 1.5; white-space: nowrap;"><span leaf=""># {{标签一}}</span></td>
          <td style="width: 6px; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
          <td style="background-color: #fff6e0; color: #9a6a00; border: none; border-radius: 20px; padding-top: 3px; padding-right: 10px; padding-bottom: 3px; padding-left: 10px; font-size: 11px; font-weight: bold; line-height: 1.5; white-space: nowrap;"><span leaf=""># {{标签二}}</span></td>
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
      <td style="width: 3px; background-color: #e0465a; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
      <td style="border: none; padding-left: 8px; font-size: 13px; font-weight: bold; color: #1a1a1a; letter-spacing: 0.1em; line-height: 1.5; text-align: left;"><span leaf="">目录</span><span style="color: #9a8f90; font-weight: normal; font-size: 10px; font-family: 'Courier New',Courier,monospace; letter-spacing: 0.12em;"><span leaf="">　CONTENTS</span></span></td>
      <td style="border: none; font-size: 10px; font-weight: bold; color: #e0465a; letter-spacing: 0.04em; line-height: 1.5; text-align: right;"><span leaf="">左右滑动 →</span></td>
    </tr>
  </table>
  <section style="display: flex; overflow-x: auto; -webkit-overflow-scrolling: touch; padding-top: 2px; padding-bottom: 8px; text-align: left;">
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #e0465a; border: none; border-radius: 16px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #ffffff; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 01</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #ffffff; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题一}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #ffe0e5; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标一}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #ffe4e8; border-radius: 16px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #e0465a; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 02</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #1a1a1a; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题二}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #9a8f90; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标二}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #ffe4e8; border-radius: 16px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #e0465a; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 03</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #1a1a1a; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题三}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #9a8f90; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标三}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #ffe4e8; border-radius: 16px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #e0465a; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 04</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #1a1a1a; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题四}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #9a8f90; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标四}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #ffe4e8; border-radius: 16px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #e0465a; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 05</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #1a1a1a; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题五}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #9a8f90; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标五}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #ffe4e8; border-radius: 16px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #e0465a; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 06</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #1a1a1a; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题六}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #9a8f90; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标六}}</span></p>
      </section>
  </section>
</section>
```

### C. 金句 / 引用卡

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 18px; margin-bottom: 18px; border-collapse: separate; border-spacing: 0; border-radius: 16px;">
  <tr>
    <td style="background-color: #fff0f2; border: none; border-radius: 16px; padding-top: 16px; padding-right: 18px; padding-bottom: 16px; padding-left: 18px; text-align: left;">
      <table border="0" cellpadding="0" cellspacing="0" style="margin-bottom: 8px;">
        <tr>
          <td style="background-color: #ffffff; border: none; border-radius: 20px; padding-top: 3px; padding-right: 10px; padding-bottom: 3px; padding-left: 10px; font-size: 11px; font-weight: bold; color: #e0465a; line-height: 1.5;"><span leaf="">💬 金句分享</span></td>
        </tr>
      </table>
      <p style="margin: 0; margin-bottom: 6px; font-size: 17px; font-weight: bold; color: #1a1a1a; line-height: 1.85; text-align: left;"><span leaf="">{{金句原文}}</span></p>
      <p style="margin: 0; font-size: 12px; color: #9a8f90; text-align: right;"><span leaf="">—— {{出处}}</span></p>
    </td>
  </tr>
</table>
```

### D. 要点 / 小贴士卡

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 16px; margin-bottom: 16px; border-collapse: separate; border-spacing: 0; border-radius: 16px;">
  <tr>
    <td style="background-color: #fffaf3; border: none; border-width: 1px; border-style: solid; border-color: #ffe4e8; border-radius: 16px; padding-top: 16px; padding-right: 16px; padding-bottom: 16px; padding-left: 16px; text-align: left;">
      <table border="0" cellpadding="0" cellspacing="0" style="margin-top: 0; margin-bottom: 10px; margin-left: auto; margin-right: auto;">
        <tr>
          <td style="width: 54px; height: 8px; background-color: #ffd166; border: none; border-radius: 4px; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
        </tr>
      </table>
      <p style="margin: 0; margin-bottom: 6px; font-size: 15px; font-weight: bold; color: #e0465a; line-height: 1.6; text-align: left;"><span leaf="">📌 {{小标题}}</span></p>
      <p style="margin: 0; font-size: 15px; line-height: 1.85; color: #555555; text-align: left;"><span leaf="">{{卡片正文原文}}</span></p>
    </td>
  </tr>
</table>
```

### E. 编号步骤卡（示例含两步，按需增减行，序号顺延）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 16px; margin-bottom: 16px; border-collapse: separate; border-spacing: 0; border-radius: 16px;">
  <tr>
    <td style="background-color: #fff9f9; border: none; border-radius: 16px; padding-top: 4px; padding-right: 16px; padding-bottom: 4px; padding-left: 16px; text-align: left;">
      <table border="0" cellpadding="0" cellspacing="0" style="width: 100%;">
        <tr>
          <td style="width: 38px; border: none; border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: #ffe4e8; padding-top: 12px; padding-right: 0; padding-bottom: 12px; padding-left: 0; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 26px; height: 26px; background-color: #ff5e72; color: #ffffff; border: none; border-radius: 14px; font-size: 12px; font-weight: bold; text-align: center; line-height: 26px; font-family: 'Courier New',Courier,monospace;"><span leaf="">01</span></td>
              </tr>
            </table>
          </td>
          <td style="border: none; border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: #ffe4e8; padding-top: 13px; padding-right: 0; padding-bottom: 13px; padding-left: 10px; font-size: 15px; line-height: 1.75; color: #555555; text-align: left;"><span leaf="">{第一步原文}</span></td>
        </tr>
        <tr>
          <td style="width: 38px; border: none; padding-top: 12px; padding-right: 0; padding-bottom: 12px; padding-left: 0; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 26px; height: 26px; background-color: #ff5e72; color: #ffffff; border: none; border-radius: 14px; font-size: 12px; font-weight: bold; text-align: center; line-height: 26px; font-family: 'Courier New',Courier,monospace;"><span leaf="">02</span></td>
              </tr>
            </table>
          </td>
          <td style="border: none; padding-top: 13px; padding-right: 0; padding-bottom: 13px; padding-left: 10px; font-size: 15px; line-height: 1.75; color: #555555; text-align: left;"><span leaf="">{第二步原文}</span></td>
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
    <td style="width: 42%; height: 1px; background-color: #ffe4e8; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
    <td style="width: 16%; border: none; text-align: center; font-size: 11px; line-height: 1.2; color: #ff5e72; letter-spacing: 0.12em;"><span leaf="">✿</span></td>
    <td style="width: 42%; height: 1px; background-color: #ffe4e8; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
  </tr>
</table>
```

### G. 文末签名卡

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 24px; border-collapse: separate; border-spacing: 0; border-radius: 18px;">
  <tr>
    <td style="background-color: #fff0f2; border: none; border-radius: 18px; padding-top: 18px; padding-right: 16px; padding-bottom: 18px; padding-left: 16px; text-align: center;">
      <p style="margin: 0; margin-bottom: 6px; font-size: 14px; font-weight: bold; color: #e0465a; line-height: 1.6; text-align: center;"><span leaf="">✿ 关于我</span></p>
      <p style="margin: 0; margin-bottom: 6px; font-size: 14px; line-height: 1.85; color: #555555; text-align: center;"><span leaf="">我是 {{作者名}}，{{一句话简介}}。</span></p>
      <p style="margin: 0; font-size: 13px; line-height: 1.85; color: #9a8f90; text-align: center;"><span leaf="">觉得这篇有用的话，欢迎点赞、转发、推荐，下篇见。</span></p>
    </td>
  </tr>
</table>
```

### H. 章节标题·进阶版（双行序号 PART + 标题 + 关键词小标 + 细分隔线，推荐替代标志组里的旧版）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 34px; margin-bottom: 16px;">
  <tr>
    <td style="border: none; border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: #ffe4e8; padding-top: 0; padding-right: 0; padding-bottom: 12px; padding-left: 0; text-align: left;">
      <table border="0" cellpadding="0" cellspacing="0" style="width: 100%;">
        <tr>
          <td style="width: 46px; border: none; vertical-align: top; padding-top: 1px;">
            <p style="margin: 0; font-size: 28px; font-weight: bold; color: #e0465a; line-height: 1; letter-spacing: -0.5px; font-family: 'Courier New',Courier,monospace; text-align: left;"><span leaf="">01</span></p>
            <p style="margin: 4px 0 0; font-size: 8px; font-weight: bold; color: #9a8f90; letter-spacing: 0.18em; line-height: 1.2; font-family: 'Courier New',Courier,monospace; text-align: left;"><span leaf="">PART</span></p>
          </td>
          <td style="border: none; border-left-width: 1px; border-left-style: solid; border-left-color: #ffe4e8; padding-left: 12px; vertical-align: middle;">
            <p style="margin: 0; font-size: 19px; font-weight: bold; color: #1a1a1a; line-height: 1.45; letter-spacing: 0.02em; text-align: left;"><span leaf="">{{章节标题}}</span></p>
            <p style="margin: 4px 0 0; font-size: 12px; color: #9a8f90; line-height: 1.6; letter-spacing: 0.02em; text-align: left;"><span leaf="">{{关键词小标 · 轻修/激进档填写}}</span></p>
          </td>
        </tr>
      </table>
    </td>
  </tr>
</table>
```

### I. 高亮子标题（辅助强调色，用于 `###` 小节标题或风险/要点段标题）

```html
<p style="margin-top: 22px; margin-bottom: 12px; font-size: 0; line-height: 0; text-align: left;"><span style="display: inline; background-color: #fff6e0; color: #a35a00; font-size: 16px; font-weight: bold; padding-top: 3px; padding-right: 8px; padding-bottom: 3px; padding-left: 8px; border-radius: 4px; letter-spacing: 0.02em; line-height: 1.6;"><span leaf="">{{小节标题}}</span></span></p>
```

### J. 文末互动三联卡（引导语 + 点赞/转发/推荐图标块（内联 SVG）+ 尾部小字，轻修/激进档放在签名卡之后）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 22px; margin-bottom: 4px; border-collapse: separate; border-spacing: 0; border-radius: 16px;">
  <tr>
    <td style="background-color: #fff0f2; border: none; border-width: 1px; border-style: solid; border-color: #ffe0e5; border-radius: 16px; padding-top: 24px; padding-right: 16px; padding-bottom: 18px; padding-left: 16px; text-align: center;">
      <p style="margin: 0; margin-bottom: 18px; font-size: 13px; font-weight: bold; color: #1a1a1a; line-height: 1.75; letter-spacing: 0.01em; text-align: center;"><span leaf="">{{互动引导语}}</span></p>
      <table border="0" cellpadding="0" cellspacing="0" style="margin-top: 0; margin-bottom: 0; margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 18px;">
        <tr>
          <td style="border: none; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; text-align: center; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 42px; height: 42px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #ffe4e8; border-radius: 12px; text-align: center; vertical-align: middle; line-height: 0; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#e0465a" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="display: block; margin: 0 auto;"><path d="M7 10.5v9.2H4.4a1 1 0 0 1-1-1v-7.2a1 1 0 0 1 1-1H7z"/><path d="M7 10.5l3.4-6.8a1.5 1.5 0 0 1 2.8.8v4.9h4.7a1.8 1.8 0 0 1 1.8 2.1l-1.1 6.6a2 2 0 0 1-2 1.6H7"/></svg></td>
              </tr>
            </table>
            <p style="margin: 7px 0 0; font-size: 11px; font-weight: bold; color: #9a8f90; line-height: 1.4; letter-spacing: 0.04em; text-align: center;"><span leaf="">点赞</span></p>
          </td>
          <td style="border: none; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; text-align: center; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 42px; height: 42px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #ffe4e8; border-radius: 12px; text-align: center; vertical-align: middle; line-height: 0; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#e0465a" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="display: block; margin: 0 auto;"><path d="M7 17L17 7"/><path d="M9 7h8v8"/></svg></td>
              </tr>
            </table>
            <p style="margin: 7px 0 0; font-size: 11px; font-weight: bold; color: #9a8f90; line-height: 1.4; letter-spacing: 0.04em; text-align: center;"><span leaf="">转发</span></p>
          </td>
          <td style="border: none; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; text-align: center; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 42px; height: 42px; background-color: #fff0f2; border: none; border-width: 1px; border-style: solid; border-color: #ff5e72; border-radius: 12px; text-align: center; vertical-align: middle; line-height: 0; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#ff5e72" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="display: block; margin: 0 auto;"><path d="M12 3.6l2.6 5.4 5.9.8-4.3 4.1 1 5.9-5.2-2.8-5.2 2.8 1-5.9-4.3-4.1 5.9-.8z"/></svg></td>
              </tr>
            </table>
            <p style="margin: 7px 0 0; font-size: 11px; font-weight: bold; color: #ff5e72; line-height: 1.4; letter-spacing: 0.04em; text-align: center;"><span leaf="">推荐</span></p>
          </td>
        </tr>
      </table>
      <p style="margin: 16px 0 0; font-size: 9px; color: #9a8f90; letter-spacing: 0.24em; line-height: 1.5; text-align: center; font-family: 'Courier New',Courier,monospace;"><span leaf="">THANKS FOR READING</span></p>
    </td>
  </tr>
</table>
```

---

## 完整文章骨架

1. 标题区：2.1 居中标题（22px 加粗 `#1a1a1a`），可在标题前保留原文自带的 emoji
2. 导语：原文开头 `>` → 4.3 引言卡（`#fff0f2` 底，圆角 16px）
3. 正文章节：本包「章节标题」→ 正文 3.4 → 本包「大圆角卡片」（正文 + 标签）→ 要点卡 5.1（圆角 16px）→ 单图 7.1 → 分割线 8.2（`· · · ✿ · · ·`，色 `#ffb3be`）
4. 参考资料 10.2（有外链时）
5. 签名区 11.2（`#fff0f2` 底 + 顶部 2px 粉线，圆角 16px）
6. 行动区 11.1（仅原文已有引导时，粉底圆角 24px）

## 文章类型 → 配方

| 文章类型 | 核心组合 | 点缀 |
|----------|----------|------|
| 好物分享 / 种草 | 居中标题 · 章节标题 · 大圆角卡片（每件一张，带 #标签） | 单图、符号分割线 |
| 穿搭 / 美妆教程 | 居中标题 · 章节标题 · 步骤卡 5.3 · 大圆角卡片 | 提示条、图注 |
| 生活方式 / 日常 vlog 文案 | 居中标题 · 引言卡 · 正文 · 大圆角卡片 · 单图 | 符号分割线 |
| 清单 / 合集推荐 | 居中标题 · 要点卡 ×N（每项一张圆角卡） | 标签行、数据条 |
| 护肤 / 产品测评 | 居中标题 · 章节标题 · 要点卡 · 数据条 · 提示条 | 图注、符号线 |

## Markdown → 排版映射

| Markdown | 用哪个 | 本风格处理 |
|----------|--------|------------|
| `# 标题` | 标题区 2.1 | 22px 加粗居中 `#1a1a1a`，原文 emoji 可保留（全篇 ≤4 个） |
| `## 章节` | 本包章节标题 | 28px 珊瑚粉圆形序号 + 18px 加粗标题 |
| `### 子标题` | 3.1 左竖条小标题 | 竖条 `PRIMARY`，16px 加粗 |
| 开头 `>` | 4.3 引言卡 | `#fff0f2` 底，圆角 16px |
| 正文 `>` | 4.1 引用块 | `SURFACE #ffffff` 底 + 1px `BORDER` 描边 + 左 4px 粉线 |
| `**加粗**` | 锚点加粗 | `PRIMARY_DARK` 加粗，≤5 处 |
| `==高亮==` | 浅底高亮 | `#fff0f2` 底 + `#e0465a` 字 |
| `++下划线++` / 自动标记 | 关键词下划线 | 2px 浅粉底边 + 珊瑚粉粗字，每段 ≤1 处 |
| ` ```代码``` ` | 9.1 代码块 | 一般不用；偶有参数表用 `SURFACE` 底 + `#e0465a` 字 |
| `` `行内代码` `` | 9.4 行内代码 | `#fff0f2` 底 + `#e0465a` 字，圆角 8px |
| `![说明](url)` | 7.1 单图 | 圆角 10px，有说明才加图注 |
| `[text](url)` | 10.1 + 10.2 | 上标 `[n]` + 文末参考资料 |
| `- 列表` | 3.7 列表 / 要点卡 | 用圆点或圆角浅卡 |
| `1. 步骤` | 5.3 编号步骤卡 | 序号徽章用 `PRIMARY` 圆形 |
| 表格 | 6.1 数据表 | 表头 `#fff0f2` 底；参数对比可用要点卡 |
| `---` | 8.2 符号分割线 | `· · · ✿ · · ·`，色 `#ffb3be` |
| 文末 | 11.2 签名区 | `#fff0f2` 底 + 顶部 2px 粉线，圆角 16px |
