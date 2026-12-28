# 风格索引

选风格看 `SKILL.md` 的决策树。每套风格都有两个文件：

- `references/styles/{id}.md`：**风格规范包**（令牌、标志组件、完整文章骨架、文章类型配方表、Markdown 映射表）——写稿时按它装配
- `references/styles/{id}.html`：**风格样张**（可以直接打开看质感）

本文件只做总览和选型速查，具体色值/组件/骨架以各自的规范包为准。

## 总览

| 风格 | id | 主色 / 页面底色 | 气质与适用 | 规范包 |
|------|----|------------------|------------|--------|
| 商务精英 | `business` | `#1a3a5c` / `#ffffff` | 行业分析、财报、B 端、企业通告；克制、数据先行 | `references/styles/shangwu_jingying.md` |
| 温情故事 | `wenqing` | `#e8845a` / `#fdf8f2` | 亲情、成长、纪念、生活感悟；暖、慢、有呼吸感 | `references/styles/wenqing_gushi.md` |
| 科技极客 | `keji` | `#2d7dd2` / `#ffffff` | 产品评测、开发教程、AI 工具、技术科普；清爽极客 | `references/styles/keji_jike.md` |
| 文艺清新 | `wenyi` | `#7ec8a4` / `#fbfaf3` | 旅行、读书、美食、散文；淡、松、留白多 | `references/styles/wenyi_qingxin.md` |
| 知识干货 | `zhishi` | `#07c160` / `#ffffff` | 教程、攻略、清单、方法论；信息密度高、步骤清楚 | `references/styles/zhishi_ganhuo.md` |
| 营销推广 | `yingxiao` | `#e60012` / `#ffffff` | 招生、活动、产品发布、促销；大色块、强对比 | `references/styles/yingxiao_tuiguang.md` |
| 国风雅韵 | `guofeng` | `#c0392b` / `#f5f0e8` | 节气、诗词、历史、器物、国潮；宣纸朱砂、端庄 | `references/styles/guofeng.md` |
| 简约职场 | `jianyue` | `#2b5fad` / `#ffffff` | 职场方法、管理、成长；极简字阶、序号感 | `references/styles/jianyue_zhichang.md` |
| 小红书风 | `xiaohongshu` | `#ff5e72` / `#fff9f9` | 好物、美妆、穿搭、生活方式；圆角卡片、标签感 | `references/styles/xiaohongshu.md` |
| 暗夜极客 | `anye` | `#a78bfa` / `#ffffff` | 深度技术、科幻、极客圈层；白底 + 深色强调卡 | `references/styles/anye_geek.md` |

## 相近风格怎么区分

| 容易纠结 | 怎么选 |
|----------|--------|
| 科技极客 vs 知识干货 | 内容围绕产品/技术/工具本身 → 科技极客；内容围绕"怎么做成一件事"的步骤方法 → 知识干货 |
| 科技极客 vs 暗夜极客 | 大众科普、教程 → 科技极客；硬核受众、深度技术、科幻感 → 暗夜极客（白底 + 深色卡片，不做整页黑底） |
| 温情故事 vs 文艺清新 | 写人或关系 → 温情故事；写风景、书、食物、生活切片 → 文艺清新 |
| 商务精英 vs 简约职场 | 有数据、表格、结论 → 商务精英；讲方法、认知、成长 → 简约职场 |
| 知识干货 vs 简约职场 | 要给步骤、清单、代码/命令 → 知识干货；要给观点和思考框架 → 简约职场 |
| 营销推广 vs 小红书风 | 课程/活动/成交 → 营销推广；种草/分享/生活记录 → 小红书风 |
| 国风雅韵 | 有传统文化元素的题材优先它，哪怕也带数据 |

## 共用令牌命名（所有规范包统一）

| 占位符 | 含义 | 用在哪 |
|--------|------|--------|
| `{{PRIMARY}}` | 主色 | 编号、竖条、边框、装饰、按钮底 |
| `{{PRIMARY_DARK}}` | 主色深一档 | 浅底上作彩色文字/术语/锚点，保证可读 |
| `{{PRIMARY_SOFT}}` | 主色浅底 | 导语卡、提示条、浅底高亮、签名区 |
| `{{BG}}` | 页面底色 | 最外层 `table > td` 的 `background-color` |
| `{{SURFACE}}` | 中性卡片底 | 要点卡、引用块、目录卡 |
| `{{TITLE}}` | 标题文字 | 文章标题、章节标题、引句 |
| `{{TEXT}}` | 正文文字 | 段落、列表、卡片正文 |
| `{{MUTED}}` | 次要文字 | 图注、页边信息、参考资料 |
| `{{BORDER}}` | 描边/分割线 | 细线、卡片描边 |
| `{{ACCENT}}` | 点缀色 | 少量强调、警示条、装饰符号 |
| `{{CODE_BG}}` / `{{CODE_TEXT}}` | 代码块底/字色 | 代码块与深色强调卡 |
| `{{RADIUS}}` | 圆角（带单位，如 `8px`） | 卡片、引用块、按钮 |
| `{{FONT_HEAD}}` / `{{FONT_BODY}}` / `{{FONT_MONO}}` | 字体栈 | 见下 |

公共字体栈（不许引入外链字体）：

- `FONT_SANS`：`'PingFang SC','Microsoft YaHei',sans-serif`
- `FONT_SERIF`：`'Songti SC','STSong','SimSun',serif`
- `FONT_MONO`：`'Courier New',Courier,monospace`

规范包里写 `FONT_HEAD = FONT_SERIF` 只是选型说明；写到 HTML 时把 `{{FONT_HEAD}}` 等占位符换成字体栈的完整值（含单引号），不要把 `FONT_SANS` 这样的常量名留在产物里。

## 自动编排的通用约定（各风格包只写差异）

- `##` 章节默认编号 `01 / 02 / 03…`，结语/总结章用 `∞`；**国风雅韵用 `壹 贰 叁…`**。标题文字原样保留。
- 原文开头 `>` 块 → 引言卡；正文中的 `>` → 引用块。
- 外链 → 上标 `[n]` + 文末参考资料；文末默认加签名区（占位 `{{作者名}}`）。
- 关键词下划线：每段最多 1 处，标记段落 ≤ 75%，锚点加粗 ≤ 5 处（各风格的划线/高亮 CSS 见规范包「行内标记」）。
