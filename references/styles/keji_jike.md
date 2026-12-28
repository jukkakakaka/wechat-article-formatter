# 科技极客 · keji

**适用**：产品评测、开发教程、AI 工具、技术科普。白底 + 浅蓝描边，清爽、理性、轻量极客感。
**样张**：`references/styles/keji_jike.html`

## 令牌

```text
PRIMARY        #2d7dd2
PRIMARY_DARK   #1c5fa8
PRIMARY_SOFT   #eef6fd
BG             #ffffff
SURFACE        #f4f8fc
TITLE          #18222e
TEXT           #33404d
MUTED          #6b7c8f
BORDER         #d7e5f4
ACCENT         #17a2b8
CODE_BG        #0f1b2d
CODE_TEXT      #dbe7f3
RADIUS         6px
FONT_HEAD      FONT_SANS（加粗）
FONT_BODY      FONT_SANS
FONT_MONO      FONT_MONO（编号、标签、代码）
```

## 行内标记

| 用途 | style 写法 |
|------|-----------|
| 关键词下划线（每段 0–1 处） | `border-bottom-width: 2px; border-bottom-style: solid; border-bottom-color: #2d7dd2; font-weight: bold; color: #18222e;` |
| 锚点加粗（全文 ≤5） | `color: #1c5fa8; font-weight: bold;` |
| 浅底高亮（原文 `==xx==`，每段 ≤1） | `background-color: #eef6fd; color: #1c5fa8; padding-left: 4px; padding-right: 4px; border-radius: 3px;` |
| 术语首现（仅首次） | `color: #1c5fa8;` |

## 标志组件

### 章节标题（等宽编号 + 细竖线）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 28px; margin-bottom: 12px;">
  <tr>
    <td style="width: 38px; border: none; vertical-align: middle;">
      <p style="margin: 0; font-size: 19px; font-weight: bold; color: #1c5fa8; line-height: 1.4; font-family: 'Courier New',Courier,monospace;"><span leaf="">01</span></p>
    </td>
    <td style="border: none; vertical-align: middle; padding-left: 10px; border-left-width: 1px; border-left-style: solid; border-left-color: #d7e5f4;">
      <p style="margin: 0; font-size: 18px; font-weight: bold; color: #18222e; line-height: 1.5;"><span leaf="">章节标题</span></p>
    </td>
  </tr>
</table>
```

### 深色终端卡（命令 / 输出 / 结论）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 14px; margin-bottom: 16px; border-collapse: separate; border-spacing: 0; border-radius: 6px;">
  <tr>
    <td style="background-color: #0f1b2d; border: none; border-radius: 6px; padding-top: 14px; padding-right: 16px; padding-bottom: 14px; padding-left: 16px; text-align: left; word-break: break-all;">
      <p style="margin: 0; font-size: 12px; line-height: 1.6; color: #6b7c8f; font-family: 'Courier New',Courier,monospace; letter-spacing: 0.08em;"><span leaf="">TERMINAL</span></p>
      <p style="margin: 0; font-size: 13px; line-height: 1.65; color: #dbe7f3; font-family: 'Courier New',Courier,monospace;"><span leaf="">$ npm run build</span></p>
      <p style="margin: 0; font-size: 13px; line-height: 1.65; color: #dbe7f3; font-family: 'Courier New',Courier,monospace;"><span leaf="">　　output: dist/index.html</span></p>
    </td>
  </tr>
</table>
```

## 丰富组件（展开即用）

> 下面组件已按本风格令牌展开成真实色值，可直接取用；`{{占位}}` 换成原文文字，用不上的行/块整行删掉。装配时**优先用本包展开组件**，`components.md` 里的通用组件作为补充与兜底。骨架中的标题区、目录卡、标题上方装饰、金句、要点卡、步骤、分割线、签名区都可替换为以下版本。

> 新增辅助色：`ACCENT #17a2b8`（青色）、`ACCENT2 #7c5cff`（紫蓝，仅在封面/标签做极小点缀）

### A. 封面标题卡

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 0; margin-bottom: 22px; border-collapse: separate; border-spacing: 0; border-radius: 6px; border-width: 1px; border-style: solid; border-color: #d7e5f4;">
  <tr>
    <td style="background-color: #0f1b2d; border: none; border-radius: 6px 6px 0 0; padding-top: 8px; padding-right: 12px; padding-bottom: 8px; padding-left: 12px; text-align: left;">
      <table border="0" cellpadding="0" cellspacing="0" style="width: 100%;">
        <tr>
          <td style="width: 9px; border: none;"><table border="0" cellpadding="0" cellspacing="0" style="border-collapse: separate; border-spacing: 0;"><tr><td style="width: 8px; height: 8px; background-color: #ff5f56; border: none; border-radius: 4px; font-size: 0; line-height: 0;"><span leaf=""><br></span></td></tr></table></td>
          <td style="width: 9px; border: none; padding-left: 5px;"><table border="0" cellpadding="0" cellspacing="0" style="border-collapse: separate; border-spacing: 0;"><tr><td style="width: 8px; height: 8px; background-color: #ffbd2e; border: none; border-radius: 4px; font-size: 0; line-height: 0;"><span leaf=""><br></span></td></tr></table></td>
          <td style="width: 9px; border: none; padding-left: 5px;"><table border="0" cellpadding="0" cellspacing="0" style="border-collapse: separate; border-spacing: 0;"><tr><td style="width: 8px; height: 8px; background-color: #27c93f; border: none; border-radius: 4px; font-size: 0; line-height: 0;"><span leaf=""><br></span></td></tr></table></td>
          <td style="border: none; padding-left: 10px; font-size: 11px; color: #8fa3b8; font-family: 'Courier New',Courier,monospace; text-align: right; line-height: 1.4;"><span leaf="">{{~/article.md}}</span></td>
        </tr>
      </table>
    </td>
  </tr>
  <tr>
    <td style="background-color: #ffffff; border: none; border-radius: 0 0 6px 6px; padding-top: 20px; padding-right: 18px; padding-bottom: 18px; padding-left: 18px; text-align: left;">
      <p style="margin: 0; margin-bottom: 6px; font-size: 12px; line-height: 1.5; color: #1c5fa8; font-family: 'Courier New',Courier,monospace; letter-spacing: 0.08em;"><span leaf="">// {{TOPIC}}</span></p>
      <p style="margin: 0; margin-bottom: 10px; font-size: 22px; font-weight: bold; color: #18222e; line-height: 1.45; letter-spacing: 0.01em;"><span leaf="">{{文章主标题}}</span></p>
      <table border="0" cellpadding="0" cellspacing="0" style="margin-bottom: 10px;">
        <tr>
          <td style="width: 46px; height: 2px; background-color: #2d7dd2; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
          <td style="width: 10px; height: 2px; background-color: #17a2b8; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
        </tr>
      </table>
      <p style="margin: 0; font-size: 14px; line-height: 1.75; color: #6b7c8f;"><span leaf="">{{副标题或一句话导语}}</span></p>
    </td>
  </tr>
</table>
```

### B. 目录卡（横向滑动卡片条；章节 ≥ 3 时使用，标题照抄原标题 + 编号；首卡主色高亮、flex 自动等高）

```html
<section style="margin: 0 0 22px; text-align: left;">
  <table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-bottom: 10px;">
    <tr>
      <td style="width: 3px; background-color: #1c5fa8; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
      <td style="border: none; padding-left: 8px; font-size: 13px; font-weight: bold; color: #18222e; letter-spacing: 0.1em; line-height: 1.5; text-align: left;"><span leaf="">目录</span><span style="color: #6b7c8f; font-weight: normal; font-size: 10px; font-family: 'Courier New',Courier,monospace; letter-spacing: 0.12em;"><span leaf="">　INDEX</span></span></td>
      <td style="border: none; font-size: 10px; font-weight: bold; color: #1c5fa8; letter-spacing: 0.04em; line-height: 1.5; text-align: right;"><span leaf="">左右滑动 →</span></td>
    </tr>
  </table>
  <section style="display: flex; overflow-x: auto; -webkit-overflow-scrolling: touch; padding-top: 2px; padding-bottom: 8px; text-align: left;">
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #1c5fa8; border: none; border-radius: 6px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #ffffff; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 01</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #ffffff; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题一}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #d7ecfb; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标一}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #d7e5f4; border-radius: 6px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #1c5fa8; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 02</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #18222e; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题二}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #6b7c8f; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标二}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #d7e5f4; border-radius: 6px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #1c5fa8; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 03</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #18222e; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题三}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #6b7c8f; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标三}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #d7e5f4; border-radius: 6px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #1c5fa8; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 04</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #18222e; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题四}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #6b7c8f; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标四}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #d7e5f4; border-radius: 6px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #1c5fa8; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 05</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #18222e; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题五}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #6b7c8f; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标五}}</span></p>
      </section>
      <section style="flex-shrink: 0; width: 112px; margin-right: 8px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #d7e5f4; border-radius: 6px; padding-top: 11px; padding-right: 9px; padding-bottom: 11px; padding-left: 10px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05); text-align: left;">
        <p style="margin: 0; margin-bottom: 6px; font-size: 9px; font-weight: bold; letter-spacing: 0.14em; color: #1c5fa8; font-family: 'Courier New',Courier,monospace; line-height: 1.4; text-align: left;"><span leaf="">PART 06</span></p>
        <p style="margin: 0; margin-bottom: 3px; font-size: 13px; font-weight: bold; color: #18222e; line-height: 1.45; text-align: left;"><span leaf="">{{章节标题六}}</span></p>
        <p style="margin: 0; font-size: 10px; color: #6b7c8f; line-height: 1.5; text-align: left;"><span leaf="">{{关键词小标六}}</span></p>
      </section>
  </section>
</section>
```

### C. 金句 / 引用卡

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 18px; margin-bottom: 18px; border-collapse: separate; border-spacing: 0; border-radius: 6px;">
  <tr>
    <td style="background-color: #0f1b2d; border: none; border-radius: 6px; padding-top: 18px; padding-right: 18px; padding-bottom: 16px; padding-left: 18px; text-align: left;">
      <p style="margin: 0; margin-bottom: 6px; font-size: 12px; line-height: 1.5; color: #17a2b8; font-family: 'Courier New',Courier,monospace; letter-spacing: 0.08em; text-align: left;"><span leaf="">// output</span></p>
      <p style="margin: 0; margin-bottom: 8px; font-size: 16px; font-weight: bold; color: #e8f1fb; line-height: 1.75; text-align: left;"><span leaf="">{{金句原文}}</span></p>
      <p style="margin: 0; font-size: 12px; color: #7f93ab; text-align: left;"><span leaf="">—— {{出处或作者}}</span></p>
    </td>
  </tr>
</table>
```

### D. 要点 / 小贴士卡

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 16px; margin-bottom: 16px; border-collapse: separate; border-spacing: 0; border-radius: 6px; border-width: 1px; border-style: solid; border-color: #d7e5f4;">
  <tr>
    <td style="background-color: #f4f8fc; border: none; border-radius: 6px; padding-top: 14px; padding-right: 16px; padding-bottom: 14px; padding-left: 16px; text-align: left;">
      <p style="margin: 0; margin-bottom: 8px; font-size: 12px; font-weight: bold; color: #1c5fa8; font-family: 'Courier New',Courier,monospace; letter-spacing: 0.06em; line-height: 1.5; text-align: left;"><span leaf="">▸ KEY POINT</span></p>
      <p style="margin: 0; margin-bottom: 6px; font-size: 14px; line-height: 1.75; color: #33404d; text-align: left;"><span leaf="">· {{要点一}}</span></p>
      <p style="margin: 0; font-size: 14px; line-height: 1.75; color: #33404d; text-align: left;"><span leaf="">· {{要点二}}</span></p>
    </td>
  </tr>
</table>
```

### E. 编号步骤卡（示例含两步，按需增减行，序号顺延）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 16px; margin-bottom: 16px; border-collapse: separate; border-spacing: 0; border-radius: 6px;">
  <tr>
    <td style="background-color: #f4f8fc; border: none; border-radius: 6px; padding-top: 4px; padding-right: 16px; padding-bottom: 4px; padding-left: 16px; text-align: left;">
      <table border="0" cellpadding="0" cellspacing="0" style="width: 100%;">
        <tr>
          <td style="width: 38px; border: none; border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: #d7e5f4; padding-top: 12px; padding-right: 0; padding-bottom: 12px; padding-left: 0; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 26px; height: 26px; background-color: #2d7dd2; color: #ffffff; border: none; border-radius: 6px; font-size: 12px; font-weight: bold; text-align: center; line-height: 26px; font-family: 'Courier New',Courier,monospace;"><span leaf="">01</span></td>
              </tr>
            </table>
          </td>
          <td style="border: none; border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: #d7e5f4; padding-top: 13px; padding-right: 0; padding-bottom: 13px; padding-left: 10px; font-size: 15px; line-height: 1.75; color: #33404d; text-align: left;"><span leaf="">{第一步原文}</span></td>
        </tr>
        <tr>
          <td style="width: 38px; border: none; padding-top: 12px; padding-right: 0; padding-bottom: 12px; padding-left: 0; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 26px; height: 26px; background-color: #2d7dd2; color: #ffffff; border: none; border-radius: 6px; font-size: 12px; font-weight: bold; text-align: center; line-height: 26px; font-family: 'Courier New',Courier,monospace;"><span leaf="">02</span></td>
              </tr>
            </table>
          </td>
          <td style="border: none; padding-top: 13px; padding-right: 0; padding-bottom: 13px; padding-left: 10px; font-size: 15px; line-height: 1.75; color: #33404d; text-align: left;"><span leaf="">{第二步原文}</span></td>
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
    <td style="width: 42%; height: 1px; background-color: #d7e5f4; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
    <td style="width: 16%; border: none; text-align: center; font-size: 11px; line-height: 1.2; color: #2d7dd2; letter-spacing: 0.12em;"><span leaf="">▸ ▸ ▸</span></td>
    <td style="width: 42%; height: 1px; background-color: #d7e5f4; border: none; font-size: 0; line-height: 0;"><span leaf=""><br></span></td>
  </tr>
</table>
```

### G. 文末签名卡

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 26px; border-collapse: separate; border-spacing: 0; border-radius: 6px;">
  <tr>
    <td style="background-color: #eef6fd; border: none; border-left-width: 4px; border-left-style: solid; border-left-color: #2d7dd2; border-radius: 6px; padding-top: 16px; padding-right: 18px; padding-bottom: 16px; padding-left: 18px; text-align: left;">
      <p style="margin: 0; margin-bottom: 6px; font-size: 12px; font-weight: bold; color: #1c5fa8; font-family: 'Courier New',Courier,monospace; letter-spacing: 0.06em; line-height: 1.5; text-align: left;"><span leaf="">// author</span></p>
      <p style="margin: 0; margin-bottom: 6px; font-size: 14px; line-height: 1.8; color: #33404d; text-align: left;"><span leaf="">我是 {{作者名}}，{{一句话简介}}。</span></p>
      <p style="margin: 0; font-size: 14px; line-height: 1.8; color: #6b7c8f; text-align: left;"><span leaf="">觉得这篇有用的话，欢迎点赞、转发、推荐，下篇见。</span></p>
    </td>
  </tr>
</table>
```

### H. 章节标题·进阶版（双行序号 PART + 标题 + 关键词小标 + 细分隔线，推荐替代标志组里的旧版）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 34px; margin-bottom: 16px;">
  <tr>
    <td style="border: none; border-bottom-width: 1px; border-bottom-style: solid; border-bottom-color: #d7e5f4; padding-top: 0; padding-right: 0; padding-bottom: 12px; padding-left: 0; text-align: left;">
      <table border="0" cellpadding="0" cellspacing="0" style="width: 100%;">
        <tr>
          <td style="width: 46px; border: none; vertical-align: top; padding-top: 1px;">
            <p style="margin: 0; font-size: 28px; font-weight: bold; color: #1c5fa8; line-height: 1; letter-spacing: -0.5px; font-family: 'Courier New',Courier,monospace; text-align: left;"><span leaf="">01</span></p>
            <p style="margin: 4px 0 0; font-size: 8px; font-weight: bold; color: #6b7c8f; letter-spacing: 0.18em; line-height: 1.2; font-family: 'Courier New',Courier,monospace; text-align: left;"><span leaf="">PART</span></p>
          </td>
          <td style="border: none; border-left-width: 1px; border-left-style: solid; border-left-color: #d7e5f4; padding-left: 12px; vertical-align: middle;">
            <p style="margin: 0; font-size: 19px; font-weight: bold; color: #18222e; line-height: 1.45; letter-spacing: 0.02em; text-align: left;"><span leaf="">{{章节标题}}</span></p>
            <p style="margin: 4px 0 0; font-size: 12px; color: #6b7c8f; line-height: 1.6; letter-spacing: 0.02em; text-align: left;"><span leaf="">{{关键词小标 · 轻修/激进档填写}}</span></p>
          </td>
        </tr>
      </table>
    </td>
  </tr>
</table>
```

### I. 高亮子标题（辅助强调色，用于 `###` 小节标题或风险/要点段标题）

```html
<p style="margin-top: 22px; margin-bottom: 12px; font-size: 0; line-height: 0; text-align: left;"><span style="display: inline; background-color: #e6f7fb; color: #0e7490; font-size: 16px; font-weight: bold; padding-top: 3px; padding-right: 8px; padding-bottom: 3px; padding-left: 8px; border-radius: 4px; letter-spacing: 0.02em; line-height: 1.6;"><span leaf="">{{小节标题}}</span></span></p>
```

### J. 文末互动三联卡（引导语 + 点赞/转发/推荐图标块（内联 SVG）+ 尾部小字，轻修/激进档放在签名卡之后）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 22px; margin-bottom: 4px; border-collapse: separate; border-spacing: 0; border-radius: 6px;">
  <tr>
    <td style="background-color: #eef5fc; border: none; border-width: 1px; border-style: solid; border-color: #cfe0f2; border-radius: 6px; padding-top: 24px; padding-right: 16px; padding-bottom: 18px; padding-left: 16px; text-align: center;">
      <p style="margin: 0; margin-bottom: 18px; font-size: 13px; font-weight: bold; color: #18222e; line-height: 1.75; letter-spacing: 0.01em; text-align: center;"><span leaf="">{{互动引导语}}</span></p>
      <table border="0" cellpadding="0" cellspacing="0" style="margin-top: 0; margin-bottom: 0; margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 18px;">
        <tr>
          <td style="border: none; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; text-align: center; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 42px; height: 42px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #d7e5f4; border-radius: 12px; text-align: center; vertical-align: middle; line-height: 0; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#1c5fa8" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="display: block; margin: 0 auto;"><path d="M7 10.5v9.2H4.4a1 1 0 0 1-1-1v-7.2a1 1 0 0 1 1-1H7z"/><path d="M7 10.5l3.4-6.8a1.5 1.5 0 0 1 2.8.8v4.9h4.7a1.8 1.8 0 0 1 1.8 2.1l-1.1 6.6a2 2 0 0 1-2 1.6H7"/></svg></td>
              </tr>
            </table>
            <p style="margin: 7px 0 0; font-size: 11px; font-weight: bold; color: #6b7c8f; line-height: 1.4; letter-spacing: 0.04em; text-align: center;"><span leaf="">点赞</span></p>
          </td>
          <td style="border: none; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; text-align: center; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 42px; height: 42px; background-color: #ffffff; border: none; border-width: 1px; border-style: solid; border-color: #d7e5f4; border-radius: 12px; text-align: center; vertical-align: middle; line-height: 0; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#1c5fa8" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="display: block; margin: 0 auto;"><path d="M7 17L17 7"/><path d="M9 7h8v8"/></svg></td>
              </tr>
            </table>
            <p style="margin: 7px 0 0; font-size: 11px; font-weight: bold; color: #6b7c8f; line-height: 1.4; letter-spacing: 0.04em; text-align: center;"><span leaf="">转发</span></p>
          </td>
          <td style="border: none; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; text-align: center; vertical-align: top;">
            <table border="0" cellpadding="0" cellspacing="0" style="margin-left: auto; margin-right: auto; border-collapse: separate; border-spacing: 0;">
              <tr>
                <td style="width: 42px; height: 42px; background-color: #eef6fd; border: none; border-width: 1px; border-style: solid; border-color: #2d7dd2; border-radius: 12px; text-align: center; vertical-align: middle; line-height: 0; padding-top: 0; padding-right: 0; padding-bottom: 0; padding-left: 0; box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#2d7dd2" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="display: block; margin: 0 auto;"><path d="M12 3.6l2.6 5.4 5.9.8-4.3 4.1 1 5.9-5.2-2.8-5.2 2.8 1-5.9-4.3-4.1 5.9-.8z"/></svg></td>
              </tr>
            </table>
            <p style="margin: 7px 0 0; font-size: 11px; font-weight: bold; color: #2d7dd2; line-height: 1.4; letter-spacing: 0.04em; text-align: center;"><span leaf="">推荐</span></p>
          </td>
        </tr>
      </table>
      <p style="margin: 16px 0 0; font-size: 9px; color: #6b7c8f; letter-spacing: 0.24em; line-height: 1.5; text-align: center; font-family: 'Courier New',Courier,monospace;"><span leaf="">THANKS FOR READING</span></p>
    </td>
  </tr>
</table>
```

---

## 完整文章骨架

1. 标题区：2.2 左对齐标题（20px 加粗）+ 标题下双色 2px 短条（`PRIMARY` + `ACCENT`）
2. 导语：原文开头 `>` → 4.3 引言卡；长文用 2.3 导语卡
3. 目录卡 2.4（章节 ≥ 3 且长文时可选）
4. 正文章节：本包「章节标题」→ 正文 3.4 + 关键词下划线 → 浅蓝描边要点卡 5.1 → 代码块 9.1（深底 `#0f1b2d`）/ 行内代码 9.4 → 提示条 9.2
5. 参考资料 10.2（有外链时）
6. 签名区 11.2（浅蓝底 `#eef6fd` + 顶部 2px 蓝线）
7. 行动区 11.1（仅原文已有引导时）

## 文章类型 → 配方

| 文章类型 | 核心组合 | 点缀 |
|----------|----------|------|
| 开发教程 / 操作指南 | 左对齐标题 · 章节标题 · 编号步骤卡 5.3 · 代码块 9.1 · 行内代码 | 提示条、要点卡 |
| AI 工具 / 产品评测 | 左对齐标题 · 章节标题 · 要点卡 ×N · 数据条 | 引用、细线 |
| 技术原理 / 科普 | 左对齐标题 · 导语卡 · 章节标题 · 正文 · 深色终端卡 | 提示条、引用 |
| 工具盘点 / 工作流 | 左对齐标题 · 要点卡 ×N · 编号步骤卡 | 标签行（嵌套 table）、代码块 |
| 排障 / 踩坑复盘 | 左对齐标题 · 章节标题 · 代码块 · 提示条 · 要点卡 | 警示条 |

## Markdown → 排版映射

| Markdown | 用哪个 | 本风格处理 |
|----------|--------|------------|
| `# 标题` | 标题区 2.2 | 20px 加粗 `#18222e`，下方 2px 双色短条（42px 蓝 + 12px 青） |
| `## 章节` | 本包章节标题 | 等宽 `01` + 1px 浅蓝竖线 + 18px 加粗 |
| `### 子标题` | 3.1 左竖条小标题 | 竖条换 `PRIMARY`，字号 16px |
| 开头 `>` | 4.3 引言卡 | 浅蓝底 `#eef6fd` |
| 正文 `>` | 4.1 引用块 | 浅蓝底 `#f4f8fc` + 左 3px 蓝线 |
| `**加粗**` | 锚点加粗 | `PRIMARY_DARK` 加粗，≤5 处 |
| `==高亮==` | 浅底高亮 | `#eef6fd` 底、`#1c5fa8` 字 |
| `++下划线++` / 自动标记 | 关键词下划线 | 2px 蓝线底边 + 加粗，每段 ≤1 处 |
| ` ```代码``` ` | 9.1 代码块 / 本包终端卡 | 深底 `#0f1b2d`、字 `#dbe7f3`，每行一个 `<p>`，缩进用全角空格 |
| `` `行内代码` `` | 9.4 行内代码 | 浅蓝底 + `#1c5fa8` 等宽字 |
| `![说明](url)` | 7.1 单图 | 圆角 6px，有说明才加图注 |
| `[text](url)` | 10.1 + 10.2 | 上标 `[n]` + 文末参考资料 |
| `- 列表` / `1. 步骤` | 3.7 / 5.3 编号步骤卡 | 3 步以上用步骤卡（序号用等宽蓝字） |
| 表格 | 6.1 数据表 | 表头浅蓝底加粗；数据差改用 6.2 三栏数据条 |
| `---` | 8.1 细线 | `BORDER #d7e5f4` |
| 文末 | 11.2 签名区 | `#eef6fd` 底 + 顶部 2px 蓝线，圆角 6px |
