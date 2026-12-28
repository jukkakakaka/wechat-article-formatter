# 营销推广 · yingxiao

**适用**：课程招生、活动预告、产品发布、限时促销。大色块、强对比、重点外露。
**样张**：`references/styles/yingxiao_tuiguang.html` · `examples/eval-3-promo.html`

## 令牌

```text
PRIMARY        #e60012
PRIMARY_DARK   #b3000e
PRIMARY_SOFT   #fff0f0
BG             #ffffff
SURFACE        #fff6f3
TITLE          #1f1f1f
TEXT           #333333
MUTED          #7a6f6f
BORDER         #ffd4d0
ACCENT         #ff8a00
RADIUS         8px
FONT_HEAD      FONT_SANS（特粗）
FONT_BODY      FONT_SANS
FONT_MONO      FONT_MONO（序号、价格小标）
```

## 行内标记

| 用途 | style 写法 |
|------|-----------|
| 关键词下划线（每段 0–1 处） | `border-bottom-width: 2px; border-bottom-style: solid; border-bottom-color: #ff8a00; font-weight: bold; color: #1f1f1f;` |
| 锚点加粗（全文 ≤5） | `color: #e60012; font-weight: bold;` |
| 浅底高亮（原文 `==xx==`，每段 ≤1） | `background-color: #fff0f0; color: #b3000e; padding-left: 4px; padding-right: 4px; border-radius: 3px;` |
| 术语首现（仅首次） | `color: #b3000e;` |

## 标志组件

### 章节标题（左红竖条 + 粗体）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 26px; margin-bottom: 14px;">
  <tr>
    <td style="border: none; border-left-width: 4px; border-left-style: solid; border-left-color: #e60012; padding-left: 10px;">
      <p style="margin: 0; font-size: 19px; font-weight: bold; color: #1f1f1f; line-height: 1.45; letter-spacing: 0.02em;"><span style="color: #e60012; font-family: 'Courier New',Courier,monospace;"><span leaf="">01</span></span>　<span leaf="">章节标题</span></p>
    </td>
  </tr>
</table>
```

### 编号卖点卡（红底序号 + 浅橙底内容）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 12px; margin-bottom: 12px; border-collapse: separate; border-spacing: 0; border-radius: 8px; border-width: 1px; border-style: solid; border-color: #ffd4d0;">
  <tr>
    <td style="width: 42px; background-color: #e60012; color: #ffffff; border: none; border-radius: 8px 0 0 8px; padding-top: 14px; padding-right: 0; padding-bottom: 14px; padding-left: 0; text-align: center; font-size: 18px; font-weight: bold; font-family: 'Courier New',Courier,monospace;"><span leaf="">01</span></td>
    <td style="background-color: #fff6f3; border: none; border-radius: 0 8px 8px 0; padding-top: 13px; padding-right: 14px; padding-bottom: 13px; padding-left: 14px;">
      <p style="margin: 0; font-size: 14px; line-height: 1.7; color: #333333; text-align: left;"><span leaf="">卖点原文：一句话说清能得到什么。</span></p>
    </td>
  </tr>
</table>
```

## 丰富组件（展开即用）

> 下面组件已按本风格令牌展开成真实色值，可直接取用；`{{占位}}` 换成原文文字，用不上的行/块整行删掉。装配时**优先用本包展开组件**，`components.md` 里的通用组件作为补充与兜底。骨架中的标题区、目录卡、标题上方装饰、金句、要点卡、步骤、分割线、签名区都可替换为以下版本。

> 新增辅助色：`ACCENT #ff8a00`（活力橙）、`ACCENT2 #ffd166`（暖黄，标签/色条专用）

### A. 封面标题卡

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 0; margin-bottom: 22px; border-collapse: separate; border-spacing: 0; border-radius: 10px;">
  <tr>
    <td style="background-color: #e60012; border: none; border-radius: 10px 10px 0 0; padding-top: 16px; padding-right: 18px; padding-bottom: 4px; padding-left: 18px; text-align: center;">
      <table border="0" cellpadding="0" cellspacing="0" style="margin-top: 0; margin-bottom: 0; margin-left: auto; margin-right: auto;">
        <tr>
          <td style="background-color: #ffd166; color: #7a1a09; border: none; border-radius: 20px; padding-top: 4px; padding-right: 14px; padding-bottom: 4px; padding-left: 14px; font-size: 12px; font-weight: bold; letter-spacing: 0.06em; line-height: 1.5;"><span leaf="">{{限时活动标签}}</span></td>
        </tr>
      </table>
    </td>
  </tr>
  <tr>
    <td style="background-color: #e60012; border: none; padding-top: 8px; padding-right: 18px; padding-bottom: 24px; padding-left: 18px; text-align: center;">
      <p style="margin: 0; margin-bottom: 10px; font-size: 27px; font-weight: bold; color: #ffffff; line-height: 1.35; letter-spacing: 0.03em; text-align: center;"><span leaf="">{{活动主标题}}</span></p>
      <p style="margin: 0; font-size: 15px; line-height: 1.6; color: #ffe3e0; text-align: center;"><span leaf="">{{副标题：核心利益点一句话}}</span></p>
    </td>
  </tr>
  <tr>
    <td style="height: 6px; background-color: #ff8a00; border: none; border-radius: 0 0 10px 10px; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
  </tr>
</table>
```

### B. 目录卡（横向滑动卡片条；章节 ≥ 3 时使用，标题照抄原标题 + 编号；首卡主色高亮、flex 自动等高）

```html
<section style="margin: 0 0 22px; text-align: left;">
  <table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-bottom: 10px;">
    <tr>
      <td style="width: 3px; background-color: #e60012; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
      <td style="border: none; padding-left: 8px; font-size: 13px; font-weight: bold; color: #1f1f1f; letter-spacing: 0.1em; line-height: 1.5; text-align: left;"><span leaf="">目录</span><span style="color: #7a6f6f; font-weight: normal; font-size: 10px; font-family: 'Courier New',Courier,monospace; letter-spacing: 0.12em;"><span leaf="">　CONTENTS</span></span></td>
      <td style="border: none; font-size: 10px; font-weight: bold; color: #e60012; letter-spacing: 0.04em; line-height: 1.5; text-align: right;"><span leaf="">左右滑动 →</span></td>
    </tr>
  </table>
  <section style="display: flex; overflow-x: auto; -webkit-overflow-scrolling: touch; padding-top: 2px; padding-bottom: 8px; text-align: left;">
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #e60012; border: none; border-radius: 8px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #ffffff; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 01</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #ffffff; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题一}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #ffe0dc; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标一}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #ffd4d0; border-radius: 8px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #e60012; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 02</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #1f1f1f; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题二}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #7a6f6f; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标二}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #ffd4d0; border-radius: 8px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #e60012; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 03</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #1f1f1f; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题三}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #7a6f6f; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标三}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #ffd4d0; border-radius: 8px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #e60012; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 04</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #1f1f1f; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题四}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #7a6f6f; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标四}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #ffd4d0; border-radius: 8px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #e60012; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 05</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #1f1f1f; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题五}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #7a6f6f; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标五}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #ffd4d0; border-radius: 8px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #e60012; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 06</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #1f1f1f; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题六}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #7a6f6f; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标六}}</span></p>
      </section>
  </section>
</section>
```

### C. 金句 / 引用卡

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 18px; margin-bottom: 18px; border-collapse: separate; border-spacing: 0; border-radius: 8px;">
  <tr>
    <td style="background-color: #fff0f0; border: none; border-width: 1px; border-style: solid; border-color: #ffd4d0; border-left-width: 5px; border-left-style: solid; border-left-color: #e60012; border-radius: 8px; padding-top: 16px; padding-right: 18px; padding-bottom: 16px; padding-left: 18px; text-align: left;">
      <p style="margin: 0; margin-bottom: 6px; font-size: 30px; line-height: 1; color: #e60012; text-align: left; font-family: 'PingFang SC','Microsoft YaHei',sans-serif;"><span leaf="">“</span></p>
      <p style="margin: 0; margin-bottom: 8px; font-size: 16px; font-weight: bold; color: #1f1f1f; line-height: 1.8; text-align: left;"><span leaf="">{{金句 / 学员原话}}</span></p>
      <p style="margin: 0; font-size: 12px; color: #7a6f6f; text-align: right;"><span leaf="">—— {{学员 / 学员身份}}</span></p>
    </td>
  </tr>
</table>
```

### D. 要点 / 小贴士卡

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 16px; margin-bottom: 16px; border-collapse: separate; border-spacing: 0; border-radius: 8px;">
  <tr>
    <td style="background-color: #fff0f0; border: none; border-width: 1px; border-style: dashed; border-color: #ff8a00; border-radius: 8px; padding-top: 14px; padding-right: 16px; padding-bottom: 14px; padding-left: 16px; text-align: center;">
      <p style="margin: 0; margin-bottom: 4px; font-size: 12px; font-weight: bold; color: #b3000e; letter-spacing: 0.1em; line-height: 1.5; text-align: center;"><span leaf="">限时福利</span></p>
      <p style="margin: 0; font-size: 16px; font-weight: bold; color: #e60012; line-height: 1.6; text-align: center;"><span leaf="">{{亮点 / 优惠成一句话}}</span></p>
    </td>
  </tr>
</table>
```

### E. 编号步骤卡（示例含两步，按需增减行，序号顺延）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 16px; margin-bottom: 16px; border-collapse: separate; border-spacing: 0; border-radius: 8px;">
  <tr>
    <td style="background-color: #fff6f3; border: none; border-radius: 8px; padding-top: 4px; padding-right: 16px; padding-bottom: 4px; padding-left: 16px; text-align: left;">
      <table border="0" cellpadding="0" cellspacing="0" style="width: 100%;">
        <tr>
          <td style="width: 38px; border: none; border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: #ffd4d0; padding-top: 12px; padding-right: 0; padding-bottom: 12px; padding-left: 0; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 26px; height: 26px; background-color: #e60012; color: #ffffff; border: none; border-radius: 4px; font-size: 12px; font-weight: bold; text-align: center; line-height: 26px; font-family: 'Courier New',Courier,monospace;"><span leaf="">01</span></td>
              </tr>
            </table>
          </td>
          <td style="border: none; border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: #ffd4d0; padding-top: 13px; padding-right: 0; padding-bottom: 13px; padding-left: 10px; font-size: 15px; line-height: 1.75; color: #333333; text-align: left;"><span leaf="">{第一步原文}</span></td>
        </tr>
        <tr>
          <td style="width: 38px; border: none; padding-top: 12px; padding-right: 0; padding-bottom: 12px; padding-left: 0; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 26px; height: 26px; background-color: #e60012; color: #ffffff; border: none; border-radius: 4px; font-size: 12px; font-weight: bold; text-align: center; line-height: 26px; font-family: 'Courier New',Courier,monospace;"><span leaf="">02</span></td>
              </tr>
            </table>
          </td>
          <td style="border: none; padding-top: 13px; padding-right: 0; padding-bottom: 13px; padding-left: 10px; font-size: 15px; line-height: 1.75; color: #333333; text-align: left;"><span leaf="">{第二步原文}</span></td>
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
    <td style="width: 42%; height: 1px; background-color: #ffd4d0; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
    <td style="width: 16%; border: none; text-align: center; font-size: 11px; line-height: 1.2; color: #e60012; letter-spacing: 0.12em;"><span leaf="">◆ ◆ ◆</span></td>
    <td style="width: 42%; height: 1px; background-color: #ffd4d0; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
  </tr>
</table>
```

### G. 文末签名卡

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 24px; border-collapse: separate; border-spacing: 0; border-radius: 8px;">
  <tr>
    <td style="background-color: #fff0f0; border: none; border-width: 1px; border-style: solid; border-color: #ffd4d0; border-top-width: 3px; border-top-style: solid; border-top-color: #e60012; border-radius: 8px; padding-top: 16px; padding-right: 18px; padding-bottom: 16px; padding-left: 18px; text-align: center;">
      <p style="margin: 0; margin-bottom: 6px; font-size: 14px; font-weight: bold; color: #1f1f1f; line-height: 1.7; text-align: center;"><span leaf="">我是 {{作者名}}，{{一句话简介}}。</span></p>
      <p style="margin: 0; font-size: 13px; line-height: 1.8; color: #7a6f6f; text-align: center;"><span leaf="">觉得这篇有用的话，欢迎点赞、转发、推荐，下篇见。</span></p>
    </td>
  </tr>
</table>
```

### H. 章节标题·进阶版（双行序号 PART + 标题 + 关键词小标 + 细分隔线，推荐替代标志组里的旧版）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 34px; margin-bottom: 16px;">
  <tr>
    <td style="border: none; border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: #ffd4d0; padding-top: 0; padding-right: 0; padding-bottom: 12px; padding-left: 0; text-align: left;">
      <table border="0" cellpadding="0" cellspacing="0" style="width: 100%;">
        <tr>
          <td style="width: 46px; border: none; vertical-align: top; padding-top: 1px;">
            <p style="margin: 0; font-size: 28px; font-weight: bold; color: #e60012; line-height: 1; letter-spacing: -0.5px; font-family: 'Courier New',Courier,monospace; text-align: left;"><span leaf="">01</span></p>
            <p style="margin: 4px 0 0; font-size: 8px; font-weight: bold; color: #7a6f6f; letter-spacing: 0.18em; line-height: 1.2; font-family: 'Courier New',Courier,monospace; text-align: left;"><span leaf="">PART</span></p>
          </td>
          <td style="border: none; border-left-width: 1px; border-left-style: solid; border-left-color: #ffd4d0; padding-left: 12px; vertical-align: middle;">
            <p style="margin: 0; font-size: 19px; font-weight: bold; color: #1f1f1f; line-height: 1.45; letter-spacing: 0.02em; text-align: left;"><span leaf="">{{章节标题}}</span></p>
            <p style="margin: 4px 0 0; font-size: 12px; color: #7a6f6f; line-height: 1.6; letter-spacing: 0.02em; text-align: left;"><span leaf="">{{关键词小标 · 轻修/激进档填写}}</span></p>
          </td>
        </tr>
      </table>
    </td>
  </tr>
</table>
```

### I. 高亮子标题（辅助强调色，用于 `###` 小节标题或风险/要点段标题）

```html
<p style="margin-top: 22px; margin-bottom: 12px; font-size: 0; line-height: 0; text-align: left;"><span style="display: inline; background-color: #fff0d6; color: #9a4a00; font-size: 16px; font-weight: bold; padding-top: 3px; padding-right: 8px; padding-bottom: 3px; padding-left: 8px; border-radius: 4px; letter-spacing: 0.02em; line-height: 1.6;"><span leaf="">{{小节标题}}</span></span></p>
```

### J. 文末互动三联卡（引导语 + 点赞/转发/推荐图标块（内联 SVG）+ 尾部小字，轻修/激进档放在签名卡之后）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 22px; margin-bottom: 4px; border-collapse: separate; border-spacing: 0; border-radius: 8px;">
  <tr>
    <td style="background-color: #fff3f1; border: none; border-width: 1px; border-style: solid; border-color: #ffd4d0; border-radius: 8px; padding-top: 24px; padding-right: 16px; padding-bottom: 18px; padding-left: 16px; text-align: center;">
      <p style="margin: 0; margin-bottom: 18px; font-size: 13px; font-weight: bold; color: #1f1f1f; line-height: 1.75; letter-spacing: 0.01em; text-align: center;"><span leaf="">{{互动引导语}}</span></p>
      <table border="0" cellpadding="0" cellspacing="0" style="margin-top: 0; margin-bottom: 0; margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 18px;">
        <tr>
          <td style="border: none; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; text-align: center; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 42px; height: 42px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #ffd4d0; border-radius: 12px; text-align: center; vertical-align: middle; line-height: 0; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#b3000e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="display: block; margin: 0 auto;"><path d="M7 10.5v9.2H4.4a1 1 0 0 1-1-1v-7.2a1 1 0 0 1 1-1H7z"/><path d="M7 10.5l3.4-6.8a1.5 1.5 0 0 1 2.8.8v4.9h4.7a1.8 1.8 0 0 1 1.8 2.1l-1.1 6.6a2 2 0 0 1-2 1.6H7"/></svg></td>
              </tr>
            </table>
            <p style="margin: 7px 0 0; font-size: 11px; font-weight: bold; color: #7a6f6f; line-height: 1.4; letter-spacing: 0.04em; text-align: center;"><span leaf="">点赞</span></p>
          </td>
          <td style="border: none; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; text-align: center; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 42px; height: 42px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #ffd4d0; border-radius: 12px; text-align: center; vertical-align: middle; line-height: 0; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#b3000e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="display: block; margin: 0 auto;"><path d="M7 17L17 7"/><path d="M9 7h8v8"/></svg></td>
              </tr>
            </table>
            <p style="margin: 7px 0 0; font-size: 11px; font-weight: bold; color: #7a6f6f; line-height: 1.4; letter-spacing: 0.04em; text-align: center;"><span leaf="">转发</span></p>
          </td>
          <td style="border: none; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; text-align: center; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 42px; height: 42px; background-color: #fff0f0; border: none; border-width: 1px; border-style: solid; border-color: #e60012; border-radius: 12px; text-align: center; vertical-align: middle; line-height: 0; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#e60012" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="display: block; margin: 0 auto;"><path d="M12 3.6l2.6 5.4 5.9.8-4.3 4.1 1 5.9-5.2-2.8-5.2 2.8 1-5.9-4.3-4.1 5.9-.8z"/></svg></td>
              </tr>
            </table>
            <p style="margin: 7px 0 0; font-size: 11px; font-weight: bold; color: #e60012; line-height: 1.4; letter-spacing: 0.04em; text-align: center;"><span leaf="">推荐</span></p>
          </td>
        </tr>
      </table>
      <p style="margin: 16px 0 0; font-size: 9px; color: #7a6f6f; letter-spacing: 0.24em; line-height: 1.5; text-align: center; font-family: 'Courier New',Courier,monospace;"><span leaf="">THANKS FOR READING</span></p>
    </td>
  </tr>
</table>
```

---

## 完整文章骨架

1. 顶部 Banner 卡 5.1 变体（红底圆角，主标题 25px 白色特粗 + 副标题 14px 白字）
2. 正文区块：章节标题（本包）→ 正文 3.4 → 编号卖点卡（本包）×N → 价格区（`PRIMARY_SOFT #fff0f0` 圆角底 + 30px 红色大字 + `<del>` 原价）→ 行动按钮 11.1（红底胶囊）
3. 必要时：三栏数据条 6.2（浅红底）、提示条 9.2、答疑小节
4. 签名区 11.2（`#fff0f0` 底 + 顶部 2px 红线）
5. 参考资料 10.2（有外链时放在签名区之前）

## 文章类型 → 配方

| 文章类型 | 核心组合 | 点缀 |
|----------|----------|------|
| 课程 / 训练营招生 | 红底 Banner · 章节标题 · 编号卖点卡 ×3–5 · 价格区 · 行动按钮 | 数据条、提示条 |
| 活动预告 / 发布会 | 红底 Banner · 章节标题 · 时间地点要点卡 · 行动按钮 | 步骤卡（报名流程）、细线 |
| 产品发布 / 上新 | 红底 Banner · 章节标题 · 编号卖点卡 · 数据条 · 行动按钮 | 引用、提示条 |
| 限时促销 / 秒杀 | 红底 Banner · 价格区加大 · 卖点卡 · 行动按钮（顶部+底部各一） | 警示条、倒计时提示 |
| 招募 / 招募合伙人 | 红底 Banner · 章节标题 · 编号卖点卡 · 数据条 · 行动按钮 | 引用（口碑原话） |

## Markdown → 排版映射

| Markdown | 用哪个 | 本风格处理 |
|----------|--------|------------|
| `# 标题` | 顶部 Banner 卡 | 红底 `PRIMARY` 圆角 8px，25px 白色特粗居中；副标题 14px 白字 |
| `## 章节` | 本包章节标题 | 红色等宽编号 `01` + 左 4px 红线 + 19px 粗体 |
| `### 子标题` | 3.1 左竖条小标题 | 竖条 `PRIMARY`，字号 16px |
| 开头 `>` | 4.3 引言卡 | `#fff0f0` 底，圆角 8px |
| 正文 `>` | 4.1 引用块 | `SURFACE #fff6f3` 底 + 左 4px 红线 |
| `**加粗**` | 锚点加粗 | `PRIMARY #e60012` 加粗，≤5 处 |
| `==高亮==` | 浅底高亮 | `#fff0f0` 底 + `#b3000e` 字 |
| `++下划线++` / 自动标记 | 关键词下划线 | 2px 橙色底边 + 加粗，每段 ≤1 处 |
| ` ```代码``` ` | 9.1 代码块 | 促销文一般不用代码；偶尔出现时用 `CODE_BG #2a1515`、`CODE_TEXT #ffe8e6`（圆角 8px） |
| `` `行内代码` `` | 9.4 行内代码 | `#fff0f0` 底 + `#b3000e` 字 |
| `![说明](url)` | 7.1 单图 | 圆角 8px，有说明才加图注 |
| `[text](url)` | 10.1 + 10.2 | 上标 `[n]` + 文末参考资料（放签名区之前） |
| `- 列表` | 3.7 列表 / 编号卖点卡 | 亮点/卖点一律做成编号卖点卡 |
| `1. 步骤` | 5.3 编号步骤卡 | 报名流程用红底序号步骤卡 |
| 表格 | 6.1 数据表 / 6.2 数据条 | 价格对比用浅红表头 |
| `---` | 8.1 细线 | `BORDER #ffd4d0` |
| 文末 | 11.2 签名区 | `#fff0f0` 底 + 顶部 2px 红线，圆角 8px |
