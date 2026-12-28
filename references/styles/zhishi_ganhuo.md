# 知识干货 · zhishi

**适用**：教程、攻略、清单、方法论、工具盘点。信息密度高、层次清楚，读者能照着做。
**样张**：`references/styles/zhishi_ganhuo.html`

## 令牌

```text
PRIMARY        #07c160
PRIMARY_DARK   #068a48
PRIMARY_SOFT   #eefaf3
BG             #ffffff
SURFACE        #f6fbf8
TITLE          #1f2321
TEXT           #2f2f2f
MUTED          #75807a
BORDER         #d5eee1
ACCENT         #ff9f1a
CODE_BG        #12241c
CODE_TEXT      #d9f2e4
RADIUS         8px
FONT_HEAD      FONT_SANS（加粗）
FONT_BODY      FONT_SANS
FONT_MONO      FONT_MONO（序号、命令）
```

## 行内标记

| 用途 | style 写法 |
|------|-----------|
| 关键词下划线（每段 0–1 处） | `border-bottom-width: 2px; border-bottom-style: solid; border-bottom-color: #07c160; font-weight: bold;` |
| 锚点加粗（全文 ≤5） | `color: #068a48; font-weight: bold;` |
| 浅底高亮（原文 `==xx==`，每段 ≤1） | `background-color: #eefaf3; color: #068a48; padding-left: 4px; padding-right: 4px; border-radius: 3px; font-weight: bold;` |
| 术语首现（仅首次） | `color: #068a48;` |

## 标志组件

### 章节标题（绿色序号徽章 + 标题）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 26px; margin-bottom: 12px;">
  <tr>
    <td style="width: 32px; border: none; vertical-align: middle;">
      <table border="0" cellpadding="0" cellspacing="0" style="border-collapse: separate; border-spacing: 0;">
        <tr>
          <td style="width: 26px; height: 26px; background-color: #07c160; border: none; border-radius: 6px; color: #ffffff; font-size: 13px; font-weight: bold; text-align: center; line-height: 26px; font-family: 'Courier New',Courier,monospace;"><span leaf="">01</span></td>
        </tr>
      </table>
    </td>
    <td style="border: none; vertical-align: middle; padding-left: 10px;">
      <p style="margin: 0; font-size: 18px; font-weight: bold; color: #1f2321; line-height: 1.5;"><span leaf="">章节标题</span></p>
    </td>
  </tr>
</table>
```

### 步骤卡（序号 + 一句一个动作）

```html
<table border="0" cellpadding="0" cellspacing="0" style="width: 100%; margin-top: 12px; margin-bottom: 12px; border-collapse: separate; border-spacing: 0; border-radius: 8px;">
  <tr>
    <td style="background-color: #f6fbf8; border: none; border-radius: 8px; padding-top: 12px; padding-right: 14px; padding-bottom: 12px; padding-left: 14px;">
      <table border="0" cellpadding="0" cellspacing="0" style="width: 100%;">
        <tr>
          <td style="width: 34px; border: none; vertical-align: top; padding-top: 1px;">
            <p style="margin: 0; font-size: 17px; font-weight: bold; color: #068a48; line-height: 1.5; font-family: 'Courier New',Courier,monospace;"><span leaf="">01</span></p>
          </td>
          <td style="border: none; vertical-align: top;">
            <p style="margin: 0; font-size: 15px; line-height: 1.75; color: #2f2f2f; text-align: left;"><span leaf="">第一步原文：写清楚要做什么、做到什么程度，一句话一个动作。</span></p>
          </td>
        </tr>
      </table>
    </td>
  </tr>
</table>
```

## 完整文章骨架

1. 标题区：2.2 左对齐标题（20px 加粗 `#1f2321`）
2. 导语：原文开头 `>` → 4.3 引言卡；或原文首段加浅绿底要点卡 5.1（`#eefaf3`）
3. 目录卡 2.4（章节 ≥ 3 时）
4. 正文章节：本包「章节标题」→ 正文 3.4 + 关键词下划线 → 本包「步骤卡」（3 步以上）/ 3.7 列表 → 提示条 9.2（浅绿底 + 左 3px 绿线）→ 代码块 9.1（`CODE_BG #12241c`）→ 数据表 6.1（必要时）
5. 参考资料 10.2（有外链时）
6. 签名区 11.2（`#eefaf3` 底 + 顶部 2px 绿线）
7. 行动区 11.1（仅原文已有引导时）

## 文章类型 → 配方

| 文章类型 | 核心组合 | 点缀 |
|----------|----------|------|
| 教程 / 操作指南 | 左对齐标题 · 章节标题 · 步骤卡 · 代码块 9.1 · 提示条 | 目录卡、警示条 |
| 攻略 / 清单 | 左对齐标题 · 章节标题 · 要点卡 ×N · 3.7 列表 | 数据条、目录卡 |
| 方法论 / 思维框架 | 左对齐标题 · 导语卡 · 章节标题 · 要点卡 · 引用 | 分割线、提示条 |
| 工具盘点 / 测评 | 左对齐标题 · 要点卡 ×N（每款一张）· 三栏数据条 | 步骤卡、标签行 |
| 避坑 / 经验总结 | 左对齐标题 · 章节标题 · 警示条（少量）· 要点卡 | 步骤卡、列表 |

## Markdown → 排版映射

| Markdown | 用哪个 | 本风格处理 |
|----------|--------|------------|
| `# 标题` | 标题区 2.2 | 20px 加粗 `#1f2321` |
| `## 章节` | 本包章节标题 | 26px 绿色圆角序号块 + 18px 加粗标题 |
| `### 子标题` | 3.1 左竖条小标题 | 竖条 `PRIMARY`，字号 16px 加粗 |
| 开头 `>` | 4.3 引言卡 | `#eefaf3` 底 |
| 正文 `>` | 4.1 引用块 | `SURFACE #f6fbf8` 底 + 左 4px 绿线 |
| `**加粗**` | 锚点加粗 | `PRIMARY_DARK` 加粗，≤5 处 |
| `==高亮==` | 浅底高亮 | `#eefaf3` 底 + `#068a48` 粗字 |
| `++下划线++` / 自动标记 | 关键词下划线 | 2px 微信绿底边 + 加粗，每段 ≤1 处 |
| ` ```代码``` ` | 9.1 代码块 | `#12241c` 深底 + `#d9f2e4` 字，逐行 `<p>` |
| `` `行内代码` `` | 9.4 行内代码 | `#eefaf3` 底 + `#068a48` 等宽字 |
| `![说明](url)` | 7.1 单图 | 圆角 8px，有说明才加图注 |
| `[text](url)` | 10.1 + 10.2 | 上标 `[n]` + 文末参考资料 |
| `- 列表` | 3.7 列表 | 要点超过 3 条改用要点卡 5.1 |
| `1. 步骤` | 本包步骤卡 | 序号沿用原文数字，不重新编号 |
| 表格 | 6.1 数据表 | 表头 `#eefaf3` 底 + `#068a48` 字 |
| `---` | 8.1 细线 | `BORDER #d5eee1` |
| 文末 | 11.2 签名区 | `#eefaf3` 底 + 顶部 2px 绿线，圆角 8px |
