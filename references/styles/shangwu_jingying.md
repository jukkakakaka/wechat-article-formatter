# 商务精英 · business

**适用**：行业分析、财报解读、B 端业务、企业通告、复盘报告。语气克制、可信，数据与结论先行。
**样张**：`references/styles/shangwu_jingying.html`

## 令牌

```text
PRIMARY        #1a3a5c
PRIMARY_DARK   #122a44
PRIMARY_SOFT   #eef2f7
BG             #ffffff
SURFACE        #f6f8fa
TITLE          #16202c
TEXT           #333333
MUTED          #7a8794
BORDER         #dbe2ea
ACCENT         #8a97a6
CODE_BG        #1b2a3a
CODE_TEXT      #dbe6f0
RADIUS         4px
FONT_HEAD      FONT_SANS（加粗，字距 0.02em）
FONT_BODY      FONT_SANS
FONT_MONO      FONT_MONO
```

## 行内标记

| 用途 | style 写法 |
|------|-----------|
| 关键词下划线（每段 0–1 处） | `border-bottom-width: 2px; border-bottom-style: solid; border-bottom-color: #1a3a5c; font-weight: bold;` |
| 锚点加粗（全文 ≤5） | `color: #122a44; font-weight: bold;` |
| 浅底高亮（原文 `==xx==`，每段 ≤1） | `background-color: #eef2f7; color: #122a44; padding-left: 4px; padding-right: 4px; border-radius: 2px;` |
| 术语首现（仅首次） | `color: #1a3a5c;` |

## 标志组件

### 章节标题（编号 + 左竖条）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 28px; margin-bottom: 12px;">
  <tr>
    <td style="width: 40px; border: none; vertical-align: top;">
      <p style="margin: 0; font-size: 20px; font-weight: bold; color: #1a3a5c; line-height: 1.4; font-family: 'Courier New',Courier,monospace;"><span leaf="">01</span></p>
    </td>
    <td style="border: none; border-left-width: 3px; border-left-style: solid; border-left-color: #1a3a5c; padding-left: 12px;">
      <p style="margin: 0; font-size: 17px; font-weight: bold; color: #16202c; line-height: 1.5; letter-spacing: 0.02em;"><span leaf="">章节标题</span></p>
    </td>
  </tr>
</table>
```

### 数据表（偶数行浅底）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 16px; margin-bottom: 16px; border-collapse: collapse;">
  <tr>
    <td style="background-color: #eef2f7; border: none; padding-top: 9px; padding-right: 8px; padding-bottom: 9px; padding-left: 8px; font-size: 13px; font-weight: bold; color: #122a44; line-height: 1.6; text-align: left;"><span leaf="">指标</span></td>
    <td style="background-color: #eef2f7; border: none; padding-top: 9px; padding-right: 8px; padding-bottom: 9px; padding-left: 8px; font-size: 13px; font-weight: bold; color: #122a44; line-height: 1.6; text-align: left;"><span leaf="">本期</span></td>
    <td style="background-color: #eef2f7; border: none; padding-top: 9px; padding-right: 8px; padding-bottom: 9px; padding-left: 8px; font-size: 13px; font-weight: bold; color: #122a44; line-height: 1.6; text-align: left;"><span leaf="">变化</span></td>
  </tr>
  <tr>
    <td style="border: none; border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: #dbe2ea; padding-top: 9px; padding-right: 8px; padding-bottom: 9px; padding-left: 8px; font-size: 14px; color: #333333; line-height: 1.6; text-align: left;"><span leaf="">数据一</span></td>
    <td style="border: none; border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: #dbe2ea; padding-top: 9px; padding-right: 8px; padding-bottom: 9px; padding-left: 8px; font-size: 14px; color: #333333; line-height: 1.6; text-align: left;"><span leaf="">42%</span></td>
    <td style="border: none; border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: #dbe2ea; padding-top: 9px; padding-right: 8px; padding-bottom: 9px; padding-left: 8px; font-size: 14px; color: #1a3a5c; font-weight: bold; line-height: 1.6; text-align: left;"><span leaf="">+3.2%</span></td>
  </tr>
  <tr>
    <td style="background-color: #f6f8fa; border: none; padding-top: 9px; padding-right: 8px; padding-bottom: 9px; padding-left: 8px; font-size: 14px; color: #333333; line-height: 1.6; text-align: left;"><span leaf="">数据二</span></td>
    <td style="background-color: #f6f8fa; border: none; padding-top: 9px; padding-right: 8px; padding-bottom: 9px; padding-left: 8px; font-size: 14px; color: #333333; line-height: 1.6; text-align: left;"><span leaf="">1,280</span></td>
    <td style="background-color: #f6f8fa; border: none; padding-top: 9px; padding-right: 8px; padding-bottom: 9px; padding-left: 8px; font-size: 14px; color: #1a3a5c; font-weight: bold; line-height: 1.6; text-align: left;"><span leaf="">+8.0%</span></td>
  </tr>
</table>
```

## 丰富组件（展开即用）

> 下面组件已按本风格令牌展开成真实色值，可直接取用；`{{占位}}` 换成原文文字，用不上的行/块整行删掉。装配时**优先用本包展开组件**，`components.md` 里的通用组件作为补充与兜底。骨架中的标题区、目录卡、标题上方装饰、金句、要点卡、步骤、分割线、签名区都可替换为以下版本。

> 新增辅助色：`ACCENT #b08d57`（黄铜金，用于细线与眉标）、`ACCENT2 #8fa6bf`（银灰蓝，用于标签描边）

### A. 封面标题卡

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 0; margin-bottom: 22px; border-collapse: separate; border-spacing: 0; border-radius: 4px;">
  <tr>
    <td style="background-color: #1a3a5c; border: none; border-radius: 4px; padding-top: 26px; padding-right: 22px; padding-bottom: 22px; padding-left: 22px; text-align: left;">
      <table border="0" cellpadding="0" cellspacing="0" style="margin-bottom: 14px;">
        <tr>
          <td style="border: none; border-width: 1px; border-style: solid; border-color: #8fa6bf; border-radius: 2px; padding-top: 4px; padding-right: 9px; padding-bottom: 4px; padding-left: 9px; font-size: 11px; letter-spacing: 0.12em; color: #dbe5f0; line-height: 1.4;"><span leaf="">{{栏目 · 行业观察}}</span></td>
        </tr>
      </table>
      <p style="margin: 0; margin-bottom: 12px; font-size: 25px; font-weight: bold; color: #ffffff; line-height: 1.4; letter-spacing: 0.02em;"><span leaf="">{{文章主标题}}</span></p>
      <table border="0" cellpadding="0" cellspacing="0" style="margin-bottom: 12px;">
        <tr>
          <td style="width: 44px; height: 3px; background-color: #b08d57; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
          <td style="width: 8px; height: 3px; background-color: #ffffff; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
        </tr>
      </table>
      <p style="margin: 0; font-size: 14px; line-height: 1.7; color: #c9d6e3;"><span leaf="">{{副标题或一句话导语，原文有则保留}}</span></p>
    </td>
  </tr>
</table>
```

### B. 目录卡（横向滑动卡片条；章节 ≥ 3 时使用，标题照抄原标题 + 编号；首卡主色高亮、flex 自动等高）

```html
<section style="margin: 0 0 22px; text-align: left;">
  <table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-bottom: 10px;">
    <tr>
      <td style="width: 3px; background-color: #1a3a5c; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
      <td style="border: none; padding-left: 8px; font-size: 13px; font-weight: bold; color: #16202c; letter-spacing: 0.1em; line-height: 1.5; text-align: left;"><span leaf="">目录</span><span style="color: #7a8794; font-weight: normal; font-size: 10px; font-family: 'Courier New',Courier,monospace; letter-spacing: 0.12em;"><span leaf="">　CONTENTS</span></span></td>
      <td style="border: none; font-size: 10px; font-weight: bold; color: #1a3a5c; letter-spacing: 0.04em; line-height: 1.5; text-align: right;"><span leaf="">左右滑动 →</span></td>
    </tr>
  </table>
  <section style="display: flex; overflow-x: auto; -webkit-overflow-scrolling: touch; padding-top: 2px; padding-bottom: 8px; text-align: left;">
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #1a3a5c; border: none; border-radius: 4px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #ffffff; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 01</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #ffffff; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题一}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #dbe5f0; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标一}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #dbe2ea; border-radius: 4px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #1a3a5c; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 02</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #16202c; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题二}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #7a8794; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标二}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #dbe2ea; border-radius: 4px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #1a3a5c; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 03</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #16202c; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题三}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #7a8794; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标三}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #dbe2ea; border-radius: 4px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #1a3a5c; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 04</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #16202c; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题四}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #7a8794; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标四}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #dbe2ea; border-radius: 4px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #1a3a5c; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 05</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #16202c; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题五}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #7a8794; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标五}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #dbe2ea; border-radius: 4px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #1a3a5c; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 06</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #16202c; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题六}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #7a8794; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标六}}</span></p>
      </section>
  </section>
</section>
```

### C. 金句 / 引用卡

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 20px; margin-bottom: 20px; border-collapse: separate; border-spacing: 0;">
  <tr>
    <td style="background-color: #f6f8fa; border: none; border-left-width: 4px; border-left-style: solid; border-left-color: #1a3a5c; padding-top: 16px; padding-right: 18px; padding-bottom: 16px; padding-left: 18px; text-align: left;">
      <p style="margin: 0; margin-bottom: 4px; font-size: 34px; line-height: 1; color: #c3ccd8; font-family: 'PingFang SC','Microsoft YaHei',sans-serif;"><span leaf="">“</span></p>
      <p style="margin: 0; font-size: 16px; font-weight: bold; color: #122a44; line-height: 1.8; text-align: left;"><span leaf="">{{金句原文，一句话点题}}</span></p>
      <p style="margin: 8px 0 0; font-size: 12px; color: #7a8794; text-align: right;"><span leaf="">—— {{出处或作者，原文有则保留}}</span></p>
    </td>
  </tr>
</table>
```

### D. 要点 / 小贴士卡

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 16px; margin-bottom: 16px; border-collapse: separate; border-spacing: 0; border-radius: 4px;">
  <tr>
    <td style="background-color: #f6f8fa; border: none; border-top-width: 3px; border-top-style: solid; border-top-color: #1a3a5c; border-radius: 4px; padding-top: 14px; padding-right: 18px; padding-bottom: 14px; padding-left: 18px; text-align: left;">
      <p style="margin: 0; margin-bottom: 6px; font-size: 12px; font-weight: bold; color: #1a3a5c; letter-spacing: 0.12em; line-height: 1.6; text-align: left;"><span leaf="">核心要点</span></p>
      <p style="margin: 0; font-size: 15px; line-height: 1.85; color: #333333; text-align: left;"><span leaf="">{{要点原文，一句话说清结论}}</span></p>
    </td>
  </tr>
</table>
```

### E. 编号步骤卡（示例含两步，按需增减行，序号顺延）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 16px; margin-bottom: 16px; border-collapse: separate; border-spacing: 0; border-radius: 4px;">
  <tr>
    <td style="background-color: #f6f8fa; border: none; border-radius: 4px; padding-top: 4px; padding-right: 16px; padding-bottom: 4px; padding-left: 16px; text-align: left;">
      <table border="0" cellpadding="0" cellspacing="0" style="width: 100%;">
        <tr>
          <td style="width: 38px; border: none; border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: #dbe2ea; padding-top: 12px; padding-right: 0; padding-bottom: 12px; padding-left: 0; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 26px; height: 26px; background-color: #1a3a5c; color: #ffffff; border: none; border-radius: 2px; font-size: 12px; font-weight: bold; text-align: center; line-height: 26px; font-family: 'PingFang SC','Microsoft YaHei',sans-serif;"><span leaf="">01</span></td>
              </tr>
            </table>
          </td>
          <td style="border: none; border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: #dbe2ea; padding-top: 13px; padding-right: 0; padding-bottom: 13px; padding-left: 10px; font-size: 15px; line-height: 1.75; color: #333333; text-align: left;"><span leaf="">{第一步原文}</span></td>
        </tr>
        <tr>
          <td style="width: 38px; border: none; padding-top: 12px; padding-right: 0; padding-bottom: 12px; padding-left: 0; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 26px; height: 26px; background-color: #1a3a5c; color: #ffffff; border: none; border-radius: 2px; font-size: 12px; font-weight: bold; text-align: center; line-height: 26px; font-family: 'PingFang SC','Microsoft YaHei',sans-serif;"><span leaf="">02</span></td>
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
    <td style="width: 42%; height: 1px; background-color: #dbe2ea; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
    <td style="width: 16%; border: none; text-align: center; font-size: 11px; line-height: 1.2; color: #1a3a5c; letter-spacing: 0.12em;"><span leaf="">◆</span></td>
    <td style="width: 42%; height: 1px; background-color: #dbe2ea; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
  </tr>
</table>
```

### G. 文末签名卡

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 26px; border-collapse: separate; border-spacing: 0; border-radius: 4px;">
  <tr>
    <td style="background-color: #1a3a5c; border: none; border-radius: 4px; padding-top: 18px; padding-right: 18px; padding-bottom: 16px; padding-left: 18px; text-align: left;">
      <p style="margin: 0; margin-bottom: 8px; font-size: 11px; font-weight: bold; color: #b08d57; letter-spacing: 0.14em; line-height: 1.5; text-align: left;"><span leaf="">ABOUT AUTHOR</span></p>
      <p style="margin: 0; margin-bottom: 6px; font-size: 14px; line-height: 1.8; color: #ffffff; text-align: left;"><span leaf="">我是 {{作者名}}，{{一句话简介}}。</span></p>
      <p style="margin: 0; font-size: 13px; line-height: 1.8; color: #c9d6e3; text-align: left;"><span leaf="">觉得这篇有用的话，欢迎点赞、转发、推荐，下篇见。</span></p>
    </td>
  </tr>
</table>
```

### H. 章节标题·进阶版（双行序号 PART + 标题 + 关键词小标 + 细分隔线，推荐替代标志组里的旧版）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 34px; margin-bottom: 16px;">
  <tr>
    <td style="border: none; border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: #dbe2ea; padding-top: 0; padding-right: 0; padding-bottom: 12px; padding-left: 0; text-align: left;">
      <table border="0" cellpadding="0" cellspacing="0" style="width: 100%;">
        <tr>
          <td style="width: 46px; border: none; vertical-align: top; padding-top: 1px;">
            <p style="margin: 0; font-size: 28px; font-weight: bold; color: #1a3a5c; line-height: 1; letter-spacing: -0.5px; font-family: 'Courier New',Courier,monospace; text-align: left;"><span leaf="">01</span></p>
            <p style="margin: 4px 0 0; font-size: 8px; font-weight: bold; color: #7a8794; letter-spacing: 0.18em; line-height: 1.2; font-family: 'Courier New',Courier,monospace; text-align: left;"><span leaf="">PART</span></p>
          </td>
          <td style="border: none; border-left-width: 1px; border-left-style: solid; border-left-color: #dbe2ea; padding-left: 12px; vertical-align: middle;">
            <p style="margin: 0; font-size: 19px; font-weight: bold; color: #16202c; line-height: 1.45; letter-spacing: 0.02em; text-align: left;"><span leaf="">{{章节标题}}</span></p>
            <p style="margin: 4px 0 0; font-size: 12px; color: #7a8794; line-height: 1.6; letter-spacing: 0.02em; text-align: left;"><span leaf="">{{关键词小标 · 轻修/激进档填写}}</span></p>
          </td>
        </tr>
      </table>
    </td>
  </tr>
</table>
```

### I. 高亮子标题（辅助强调色，用于 `###` 小节标题或风险/要点段标题）

```html
<p style="margin-top: 22px; margin-bottom: 12px; font-size: 0; line-height: 0; text-align: left;"><span style="display: inline; background-color: #f7f1e6; color: #7a5f36; font-size: 16px; font-weight: bold; padding-top: 3px; padding-right: 8px; padding-bottom: 3px; padding-left: 8px; border-radius: 4px; letter-spacing: 0.02em; line-height: 1.6;"><span leaf="">{{小节标题}}</span></span></p>
```

### J. 文末互动三联卡（引导语 + 点赞/转发/推荐图标块（内联 SVG）+ 尾部小字，轻修/激进档放在签名卡之后）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 22px; margin-bottom: 4px; border-collapse: separate; border-spacing: 0; border-radius: 4px;">
  <tr>
    <td style="background-color: #f2f5f8; border: none; border-width: 1px; border-style: solid; border-color: #cfd9e4; border-radius: 4px; padding-top: 24px; padding-right: 16px; padding-bottom: 18px; padding-left: 16px; text-align: center;">
      <p style="margin: 0; margin-bottom: 18px; font-size: 13px; font-weight: bold; color: #16202c; line-height: 1.75; letter-spacing: 0.01em; text-align: center;"><span leaf="">{{互动引导语}}</span></p>
      <table border="0" cellpadding="0" cellspacing="0" style="margin-top: 0; margin-bottom: 0; margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 18px;">
        <tr>
          <td style="border: none; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; text-align: center; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 42px; height: 42px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #dbe2ea; border-radius: 12px; text-align: center; vertical-align: middle; line-height: 0; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#122a44" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="display: block; margin: 0 auto;"><path d="M7 10.5v9.2H4.4a1 1 0 0 1-1-1v-7.2a1 1 0 0 1 1-1H7z"/><path d="M7 10.5l3.4-6.8a1.5 1.5 0 0 1 2.8.8v4.9h4.7a1.8 1.8 0 0 1 1.8 2.1l-1.1 6.6a2 2 0 0 1-2 1.6H7"/></svg></td>
              </tr>
            </table>
            <p style="margin: 7px 0 0; font-size: 11px; font-weight: bold; color: #7a8794; line-height: 1.4; letter-spacing: 0.04em; text-align: center;"><span leaf="">点赞</span></p>
          </td>
          <td style="border: none; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; text-align: center; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 42px; height: 42px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #dbe2ea; border-radius: 12px; text-align: center; vertical-align: middle; line-height: 0; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#122a44" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="display: block; margin: 0 auto;"><path d="M7 17L17 7"/><path d="M9 7h8v8"/></svg></td>
              </tr>
            </table>
            <p style="margin: 7px 0 0; font-size: 11px; font-weight: bold; color: #7a8794; line-height: 1.4; letter-spacing: 0.04em; text-align: center;"><span leaf="">转发</span></p>
          </td>
          <td style="border: none; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; text-align: center; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 42px; height: 42px; background-color: #eef2f7; border: none; border-width: 1px; border-style: solid; border-color: #1a3a5c; border-radius: 12px; text-align: center; vertical-align: middle; line-height: 0; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#1a3a5c" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="display: block; margin: 0 auto;"><path d="M12 3.6l2.6 5.4 5.9.8-4.3 4.1 1 5.9-5.2-2.8-5.2 2.8 1-5.9-4.3-4.1 5.9-.8z"/></svg></td>
              </tr>
            </table>
            <p style="margin: 7px 0 0; font-size: 11px; font-weight: bold; color: #1a3a5c; line-height: 1.4; letter-spacing: 0.04em; text-align: center;"><span leaf="">推荐</span></p>
          </td>
        </tr>
      </table>
      <p style="margin: 16px 0 0; font-size: 9px; color: #7a8794; letter-spacing: 0.24em; line-height: 1.5; text-align: center; font-family: 'Courier New',Courier,monospace;"><span leaf="">THANKS FOR READING</span></p>
    </td>
  </tr>
</table>
```

---

## 完整文章骨架

1. 标题区：`components.md` 2.2 左对齐竖条标题（首选）或 2.1 居中标题
2. 导语：原文开头有 `>` 块 → 4.3 引言卡；长文可用 2.3 导语卡放原文首段
3. 目录卡 2.4（章节 ≥ 3 且长文时可选）
4. 正文章节：本包「章节标题」→ 正文 3.4（带关键词下划线）→ 按内容插入引用 4.1 / 数据表 6.1 / 数据条 6.2 / 要点卡 5.1 / 细线 8.1
5. 参考资料 10.2（原文含外链时）
6. 签名区 11.2（默认，末尾唯一）
7. 行动区 11.1（仅原文已有引导时）

## 文章类型 → 配方

| 文章类型 | 核心组合 | 点缀 |
|----------|----------|------|
| 行业 / 财报分析 | 左对齐标题 · 导语卡 · 章节标题 · 数据表/数据条 · 要点卡 | 引用 4.1、细线、目录卡 |
| B 端产品 / 方案说明 | 左对齐标题 · 章节标题 · 要点卡 ×N · 三栏数据条 | 引用、提示条、分割线 |
| 企业通告 / 季度复盘 | 居中标题 · 章节标题 · 正文 · 数据表 · 提示条 | 细线、数据卡 |
| 演讲 / 访谈整理 | 居中标题 · 引言卡 · 章节标题 · 引用 ×N · 正文 | 目录卡、细线 |
| 管理 / 经营随笔 | 左对齐标题 · 章节标题 · 正文 · 引用 · 要点卡 | 细线、下划线 |

## Markdown → 排版映射

| Markdown | 用哪个 | 本风格处理 |
|----------|--------|------------|
| `# 标题` | 标题区 2.2 | 22px 加粗深墨色 + 标题下 3px 短深蓝线 |
| `## 章节` | 本包章节标题 | 等宽蓝色 `01` + 左竖条 3px + 17px 加粗 |
| `### 子标题` | 3.1 左竖条小标题 | 竖条换 `PRIMARY`，字号 16px |
| 开头 `>` | 4.3 引言卡 | 浅蓝底 `PRIMARY_SOFT`，可不带落款 |
| 正文 `>` | 4.1 引用块 | `SURFACE` 底 + 左 4px 深蓝粗线 |
| `**加粗**` | 锚点加粗 | `PRIMARY_DARK` 加粗，全文 ≤5 处 |
| `==高亮==` | 浅底高亮 | `PRIMARY_SOFT` 底、`PRIMARY_DARK` 字 |
| `++下划线++` / 自动标记 | 关键词下划线 | 深蓝 2px 底边 + 加粗，每段 ≤1 处 |
| ` ```代码``` ` | 9.1 代码块 | `CODE_BG #1b2a3a`、`CODE_TEXT #dbe6f0`，逐行 `<p>` |
| `` `行内代码` `` | 9.4 行内代码 | 浅灰底 + 深蓝字 |
| `![说明](url)` | 7.1 单图 | 圆角 `RADIUS`，有说明才加图注 |
| `[text](url)` | 10.1 + 10.2 | 上标 `[n]` + 文末参考资料 |
| `- 列表` / `1. 步骤` | 3.7 / 5.3 步骤卡 | 数据/步骤超过 3 项时改用数据表或步骤卡 |
| 表格 | 6.1 数据表 | 表头浅蓝底加粗，偶数行 `#f6f8fa` |
| `---` | 8.1 细线 | `BORDER #dbe2ea`，上下 22px |
| 文末 | 11.2 签名区 | 浅底 `#eef2f7` + 顶部 2px 深蓝线 |
