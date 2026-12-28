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
