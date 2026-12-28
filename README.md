# WeChat Article Formatter · 微信公众号排版技能

把 Markdown、纯文本、Word（.docx）、HTML 或 PDF 稿件，排成可以直接粘贴进微信公众号编辑器的精美 HTML。

- **10 套风格规范包**：每套都有令牌、行内标记、2 个标志组件 + **10 类展开即用的风格专属组件**（封面标题卡、横向滑动目录条、金句卡、要点卡、编号步骤卡、装饰分割线、文末签名卡、进阶章节标题 PART+关键词小标、高亮子标题、文末互动三联卡），以及完整文章骨架、文章类型配方表、Markdown → 组件映射表和可直接打开的样张。
- **三档编辑力度**：排版前用两个问题确认「严格按照原文 / 少量修饰（推荐）/ 较多编辑加工」与「签名区怎么处理」；三档边界、允许新增的微文案、交付审计清单见 `references/edit-levels.md`。
- **自动编排**：章节自动编号（结语用 `∞`，国风用 `壹贰叁`）、导语/引言卡、目录卡、**克制的关键词下划线**（每段最多 1 处、标记段落 ≤75%、锚点加粗 ≤5 处）、长段拆短、中文标点规范化、外链脚注、文末签名区，并有「丰富度基线」保证每篇至少用上 2–4 类风格专属组件。
- **输入归一化**：`scripts/ingest.py` 把 `.docx` / `.html` / `.txt` / `.doc` / `.pdf` 转成 Markdown 草稿（docx 零依赖解析，图片自动解包）。
- **严格校验**：`scripts/check_article.py` 检查微信平台兼容项（`<span leaf="">` 包裹、禁用标签/属性/样式、`a href`、表格属性、圆角、固定宽度、对齐、底色、渐变、标点、下划线密度等），`--strict` 要求 0 错误 0 警告。
- **本地预览页**：生成的 `{标题}.html` 带「网页 / 手机」切换和「复制到公众号」按钮；复制时本地图片自动换成等比占位图，工具栏不会进入剪贴板。

## 目录结构

```
wechat-article-formatter/
├── SKILL.md                          # 技能入口：内容边界、工作流、自动编排规则、风格决策、红线、交付
├── references/
│   ├── edit-levels.md                # 编辑力度三档 + 排版前确认问题 + 交付审计
│   ├── wechat-constraints.md         # 微信平台兼容手册（必读）
│   ├── input-formats.md              # 各种输入格式的归一化与结构推断
│   ├── style-index.md                # 10 套风格总览与共用令牌命名
│   ├── components.md                 # 通用内联组件库（全部带 leaf 包裹）
│   ├── template.html                 # 预览外壳模板
│   └── styles/
│       ├── {id}.md                   # 10 份风格规范包：令牌/标志组件/骨架/配方/映射
│       └── {id}.html                 # 10 份风格样张
├── scripts/
│   ├── ingest.py                     # 输入归一化（docx/html/txt/doc/pdf → Markdown）
│   ├── build_preview.py              # 正文片段 → 预览成品（自动套模板 + 自检）
│   ├── check_article.py              # 成品/片段校验
│   └── lint_assets.py                # 组件库/风格包/示例资产体检
├── examples/                         # 4 份通过严格校验的成品示例
├── evals/evals.json                  # 评测用例与验收断言
└── LICENSE
```

## 快速开始

1. 把整个目录放进所用环境的 skills 目录（或直接作为技能包安装）。
2. 对模型说「帮我把这篇排成公众号推文」，或指定「用商务风格排版，主色 #1677ff」。
3. 长文档 / Word / HTML 会先转成 `{标题}.draft.md` 草稿（不打断确认，结构推断会写在交付说明里），再生成正文片段 `{标题}.content.html` 和预览成品 `{标题}.html`。
4. 浏览器打开 `{标题}.html` → 顶部切换网页 / 手机视角 → 点「复制到公众号」→ 公众号编辑器粘贴。

## 命令行脚本

```bash
# 1. 输入归一化（.md 以外格式）
python3 scripts/ingest.py "稿件.docx" -o "文章标题.draft.md"

# 2. 正文片段 → 预览成品（自动套模板并自检：默认 0 ERROR 即通过；加 --strict 时 WARN 也算失败）
python3 scripts/build_preview.py "文章标题.content.html" \
  --title "文章标题" --style "暗夜极客" -o "文章标题.html"

# 3. 单独校验成品 / 片段
python3 scripts/check_article.py "文章标题.html" --strict
python3 scripts/check_article.py "片段.html" --fragment

# 4. 维护技能资产时体检全部风格包 / 组件 / 样张 / 示例，并校验风格包完备度
#    （每套必备 7 个章节 + 10 类展开组件 / 12 个 HTML 块，缺一个都算 ERROR）
python3 scripts/lint_assets.py --strict
```

### 校验器检查什么

**ERROR（平台硬伤，会被过滤或导致样式丢失）**

- 禁用标签：`style/script/link/表单/音视频/iframe/meta/head/body/html`、SVG 动画标签
- 禁用属性与写法：`class`、`id`、`on*`、属性引号被反斜杠转义、正文 `<a href>`
- 危险样式：`position: fixed/absolute/sticky`、`float`、`@media/@keyframes/@import`、`display: grid`、`var(--x)`、外链字体、外链背景图、`white-space: pre/pre-wrap`、`background-clip: text`（文字会被剥成透明）
- 文字未包 `<span leaf="">`（含嵌套 strong/span/单元格内文字）
- 表格：缺 `border="0" cellpadding="0" cellspacing="0"`、`td/th` 缺 `border` 声明、圆角 table 缺 `border-collapse: separate; border-spacing: 0;`
- 固定宽度 > 350px；内容层为空

**WARN（提醒级，交付前可用 `--strict` 清零）**

- 中文语境半角标点与英文直引号（代码区不计）
- 最外层无底色、顶层未显式 `text-align`
- 关键词下划线超过上限（划线数 > 段落数或标记段落 > 75%）、`<strong>` 锚点 > 5 处
- `<strong>` 上写了 `font-size`/`border-bottom`、`overflow:hidden`、`z-index`/动画/`transition`、伪类伪元素
- `<div>` / `<figure>`（会被改写成 `section`）、字体不在系统字体白名单内、标签未闭合/嵌套有误、多余的闭合标签、正文里残留模板占位符（签名区的 `{{作者名}}`/`{{一句话简介}}` 允许保留）
- 图片未写 `max-width` 或写了 `width:100%`、固定宽度 ≥150px 未配 `max-width`

**NOTE（只提示，不拦交付）**：内联 `<svg>` 可能被部分编辑器版本清掉——组件库的图标块都配了文字标签兜底。

**明确放行**：`flex`、`inline-block`、`box-shadow`、渐变背景、`overflow-x: auto/scroll` 横向滚动、`transform`、`calc()`——现代微信能正常渲染；内联 `svg` 仅作提示（NOTE，不拦交付）；组件库的横滑目录条与图标三联卡就用到它们。注意：根容器要用 `<section>`，横向滚动条不能放进 `<td>`，否则表格会按内容撑宽、手机预览横向溢出。

**不做的事**：校验器不判断"是否改写原文"——这条靠流程约束（`SKILL.md` 第一节）；`evals.json` 里有关联断言。

## 示例

四份通过 `lint_assets.py --strict` 的成品示例（展示封面、章节、卡片、表格、代码块、脚注、签名区的完整流程；目录与文末三联卡的最新写法以 `references/styles/*.md` 和 `references/components.md` 为准）：

- [案例一：暗夜极客风（终端封面、目录、深色案例卡/金句卡/输出卡、章节编号、签名卡）](https://htmlpreview.github.io/?https://github.com/jukkakakaka/wechat-article-formatter/blob/main/examples/eval-1-tech.html)
- [案例二：温情故事风（暖色封面卡、目录、大行距、圆角引用卡、拆段、签名卡）](https://htmlpreview.github.io/?https://github.com/jukkakakaka/wechat-article-formatter/blob/main/examples/eval-2-warmth.html)
- [案例三：营销推广风（红色封面 Banner、目录、卖点卡、步骤卡、价格区、优惠券、行动按钮、签名卡）](https://htmlpreview.github.io/?https://github.com/jukkakakaka/wechat-article-formatter/blob/main/examples/eval-3-promo.html)
- [案例四：知识干货风 + 品牌色 #1677ff（长文编号章节、目录卡、步骤卡、代码块、外链脚注、签名区）](https://htmlpreview.github.io/?https://github.com/jukkakakaka/wechat-article-formatter/blob/main/examples/eval-4-guide.html)

> 页面由 GitHub 的 HTML 渲染服务加载，首次打开可能需要等待 1–3 秒。

## 许可

本项目遵循仓库中的 [LICENSE](LICENSE)。
