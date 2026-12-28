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
