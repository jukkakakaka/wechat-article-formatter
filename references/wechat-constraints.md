# 微信公众号排版约束手册

微信编辑器只认**内联样式 + 基础标签**。每次生成前先过一遍本文件；生成后由 `scripts/check_article.py` 做机器校验，本文件和校验器互为兜底。

一句话版本：**只用内联 `style`；每个文字节点包 `<span leaf="">`；底色写 `td`；布局优先 `table`；禁脚本/样式表/div/class/定位/网格/CSS 变量；图片 `max-width:100%`。**

---

## 1. 编辑器处理粘贴内容的规律

1. **只保留内联 `style`**：`<style>`、`<link>`、`class`、`id` 在粘贴链路中没有意义，直接剥离。
2. **文字要包 `<span leaf="">`**：这是微信编辑器自己生成富文本时的节点结构。裸文本节点粘贴后容易丢失整片样式；空的装饰元素（色条、细线、占位）内部写 `<span leaf=""><br></span>`，否则微信会剥掉它的样式。
3. **最外层背景可能被剥离**：页面底色写在外层 `table > td`（`td` 的背景最稳），并且最外层容器保留不透明底色；不要只把底色挂在 `section`/`div` 上。
4. **`div` 和表格的默认样式不可控**：`<div>` 禁止出现在正文层；`<table>` 会被微信补上默认灰色边框，必须显式清零。
5. **样式会被静默规范化**：不支持的属性直接忽略，不会报错但视觉会退化；所以要在生成阶段就避开禁止项，不能指望粘贴后自愈。
6. **深色模式会二次改色**：整页深色底、文字背景渐变在深色模式下可能反转/混成纯色，影响可读性。

---

## 2. CSS 属性清单

### 可靠可用

| 属性 | 说明 |
|------|------|
| `color`、`background-color` | 纯色最稳；背景色写在 `td` 上最稳 |
| `font-size`、`font-weight`、`font-family` | 字号用 px；只用系统字体栈 |
| `line-height`、`letter-spacing` | 正文行高 1.7–2.0；标题字距 0.02–0.08em |
| `text-align` | 显式写 `left/center/right/justify`；不要用 `start/end` |
| `margin-top/right/bottom/left`、`padding-top/right/bottom/left` | 用展开写法；简写也支持，但展开更不容易被截断 |
| `border-width/style/color` 及分边写法 | 卡片描边、左竖条、下划线底边 |
| `border-radius` | 圆角 `table` 必须配 `border-collapse: separate; border-spacing: 0;` |
| `width`（百分比）、`max-width`、`height` | 固定像素宽度 ≤ 350px；图片用 `max-width` |
| `vertical-align` | 表格单元格对齐 |
| `display: block / inline / flex / inline-block` | 都可用：flex / inline-block 用于横向卡片条、三联图标、标签行；正文段落与卡片网格仍推荐 `table`，稳且好控宽 |
| `text-decoration: underline`、`<s>`/`<del>` | 删除线用 `s`/`del` |
| `word-break: break-all` | 长网址、长代码行防溢出 |
| `opacity` | 次要信息可用，不建议低于 0.6 |
| `linear-gradient(...)` | 渐变背景可用（封面、装饰条、色块）；不要用 `background-clip: text` 做文字渐变 |
| `box-shadow`、`overflow-x: auto`、`transform` | `box-shadow` 做卡片浮层（本库卡片已用）、`overflow-x: auto` 做横向滑动条（必须放在 `<section style="display:flex; overflow-x:auto">` 中，整篇根容器也要是 `<section>`，**绝不能放在 `<td>` 里**——表格单元格会按内容撑宽，手机预览横向溢出）、轻微 `transform` 装饰 |

### 慎用（校验器会报 WARN）

| 写法 | 问题 | 替代 |
|------|------|------|
| `overflow: hidden` | 可能被剥离，别拿它裁切文字；图片圆角靠容器 padding | 去掉或只用在非文字装饰 |
| `z-index`、`transition`、`animation` | 基本无效 | 不要靠它们表达层级或动效 |
| 伪类/伪元素 `:hover`、`::before` 等 | 不支持 | 直接写内容或删掉 |
| `div` / `figure` / `figcaption` | 微信会改写成 `section` / `p` | 直接用 `section`、`p` |
| 内联 `svg` | 部分版本可能被清掉 | 可用 20px 线描 SVG 做图标，**必须配文字标签兜底**（三联网格卡就是这样做的） |
| 固定宽度 150–350px | 没配 `max-width` 在窄屏可能溢出 | 加 `max-width: 100%` |
| 下划线太多 / 锚点加粗太多 | 全篇到处都是重点等于没有重点 | 每段 ≤1 处下划线、标记段落 ≤75%、锚点加粗 ≤5 处 |
| 中文语境半角标点、英文直引号 | 排版不统一，也是高频返工点 | 按 `SKILL.md` 标点规范化处理 |

### 禁止（ERROR，粘贴后必出问题）

- 标签：`<style>`、`<script>`、`<link>`、`<form>`、`<input>`、`<button>`、`<textarea>`、`<select>`、`<video>`、`<audio>`、`<canvas>`、`<iframe>`、`<object>`、`<embed>`、`<meta>`、`<title>`、`<head>`、`<body>`、`<html>`、`<foreignObject>`
- SVG 动画标签：`<animate>`、`<animateTransform>`、`<animateMotion>`、`<set>`；SVG 内 `url(#id)` 引用（WARN）
- 属性：`class`、`id`、`on*` 事件；正文里的 `<a href="...">` 一律改用脚注；属性引号被转义（`style=\"...\"`）会截断样式
- 样式：`position: fixed/absolute/sticky`、`float`、`@media`/`@keyframes`/`@import`、`display: grid` / `inline-grid`、`var(--x)`、外链字体（`url(...woff/ttf/otf/eot)`）、外链背景图（`background...url(http...)`）、`white-space: pre` / `pre-wrap`、`background-clip: text` / `-webkit-text-fill-color: transparent`（文字会被剥成透明）
- 块级固定宽度超过 350px
- 正文文本未包 `<span leaf="">`；内容层为空

> 记住：**`flex`、`inline-block`、`box-shadow`、渐变背景、横向滚动都可用**，真正的硬伤只有上面「禁止」那一组；默认组件库用 `table` 是为了稳和好控宽，不是不能用。

---

## 3. 标签与结构约定

- 正文内容层只使用：`<table>`、`<tr>`、`<td>`、`<th>`、`<section>`、`<p>`、`<span>`、`<strong>`、`<em>`、`<u>`、`<s>`、`<del>`、`<sup>`、`<sub>`、`<br>`、`<img>`、内联 `svg`（图标用，必须配文字标签）；`<div>` 虽可用但会被改写，统一写 `<section>`。
- **整篇根容器用 `<section>`**（底色、内边距写在它上面），不要用 `<table>` 包裹整篇；表格只用于卡片/网格等局部布局，横向滚动条绝不能放进 `<td>`。
- 标题不要用 `h1`–`h6`（会被编辑器改写样式），一律 `<p>` + 内联样式。
- 所有样式内联；不允许 `class`/`id`。
- **文字包裹**：每一个含中文/英文/数字的文本节点都要有 `leaf` 属性的祖先元素，通常直接写 `<span leaf="">文字</span>`；`<strong style="..."><span leaf="">文字</span></strong>` 里层也要包。
- **一字一 `<p>` 一个字号**：同一个 `<p>` 里混多个 `font-size` 会被编辑器重写；需要不同字号就拆 `<p>`。`<strong>` 上不写 `font-size` / `border-bottom`，高亮与下划线放在外层 `<span>`。
- **根与对齐**：内容层最外层是 `<table>`（或 `<section>`），外层 `td` 写 `text-align: left`，并有不透明底色；正文顶层区块不依赖粘贴目标的默认对齐。
- 内容层不能带 `<!DOCTYPE>`、`<html>`、`<head>`、`<body>`、`<style>`、`<script>`。

---

## 4. 表格规则（本技能组件的主要布局手段）

1. 每个 `<table>` 必须带 `border="0" cellpadding="0" cellspacing="0"`，否则微信补默认灰框。
2. 每个 `<td>` / `<th>` 的 `style` 必须有 `border: none;`（要边框时再单独写某一边的 `border-*-width/style/color`）。
3. 带圆角的 `<table>` 必须同时写 `border-collapse: separate; border-spacing: 0;`；圆角也可以写在 `td` 上，内层不要 `overflow:hidden` 裁切。
4. 多列并排用嵌套 `table`：等分写 `width: 33.33%` / `50%`；序号块、色条等小元素写 3–48px 小宽度。
5. 卡片间距用 `padding` 与 `margin-bottom`；需要等分卡片留缝才用 `border-collapse: separate; border-spacing: 6px;`。
6. 表格内容太长时不要固定高度，让它自然撑开；超过 4 列的宽表在手机端可能拥挤，可改成要点卡/列表，但不得改变数据与对应关系。

---

## 5. 宽度与移动端

- 阅读区：手机约 350–400px，电脑约 677px；没有媒体查询，只能靠流式布局。
- 正文里不要写超过 350px 的固定宽度；统一用百分比或 `max-width`。小色条/序号/图标等本来就是固定小尺寸的除外。
- 长英文、URL、代码行加 `word-break: break-all`。
- 左右留白由最外层 `td` 统一给（通常 18–24px），组件内部不要再各自加大左右留白。
- 图片：`max-width: 100%; height: auto; display: block; margin: 0 auto; border-radius: …`，不要写 `width: 100%`（小图会被拉糊）。
- 图片容器不要套 `overflow:hidden`；图注只在原文自带说明时生成，`![](url)` 空 alt 不补图注。
- 占位图格式：`https://iph.href.lu/宽x高?text=说明`（如 `900x500`、`600x600`）。

---

## 6. 字体

- 只用系统字体：正文 `'PingFang SC','Microsoft YaHei',sans-serif`；衬线标题 `'Songti SC','STSong','SimSun',serif`；等宽 `'Courier New',Courier,monospace`。
- 禁止外链字体、`@font-face`。
- 正文字号 15–16px、行高 1.75–2.0；标题 17–24px；注释 12–13px。风格包里有具体值。

---

## 7. 深色模式与配色

- **不要整页深色底 + 浅色字**：外层背景被剥离后浅字会落在白底上；深色只放局部 `td` 卡片（如暗夜极客的 `#1e1e2e` 卡片）。
- 浅色主色（`#7ec8a4`、`#a78bfa`、`#e8845a` 等）不要直接当正文色/小字色，浅底上的彩色文字用各风格包的 `PRIMARY_DARK`。
- 文字背景用纯色浅底；渐变只做无文字装饰。
- 安全色参考：背景 `#ffffff` `#fdf8f2` `#fbfaf3` `#f5f0e8` `#fff0f2` `#eef6fd` `#eefaf3`；正文 `#333333` `#444444` `#3d4a42`；次要 `#7a8794` `#8a8f96`。

---

## 8. 链接与脚注

- 正文里任何 `http(s)` 外链在公众号不可点击；保留 `<a href>` 会被过滤成裸网址，校验器直接判 ERROR。
- 处理方式：文字保留，后面跟上标序号 `[n]`；文末按首次出现顺序列「参考资料」，同一 URL 复用同一编号；参考资料放在签名区之前。
- 原文没有外链不生成参考资料区。
- 指向公众号文章自身的链接也建议统一转脚注，避免端差异。

---

## 9. 标点、内容与校验

- 中文语境半角 `, . ; : ! ?` 与英文直引号在校验器里报 WARN，交付前必须清零；代码块/行内代码（等宽字体或 `white-space:pre` 区域内）不参与标点检查。
- 关键词下划线、`<strong>` 锚点数量会被统计，超过上限报 WARN（见 `SKILL.md` 第五节）。
- 校验器不检查"原文是否改字"——这靠流程和自觉；不要借排版之机改写句子。

---

## 10. 输出格式与复制链路

- `references/template.html` 是预览外壳：顶部工具栏（网页/手机切换、复制按钮）→ `#article-content` 内容层。
- `scripts/build_preview.py` 把正文片段套进模板并把 `#article-content` 内部作为被复制内容。
- 复制逻辑：克隆 `#article-content` → 把本地路径图片换成等比占位图（先记录原图实际渲染尺寸再克隆）→ 写入 `text/html` 剪贴板；失败时降级到 `contenteditable` + `execCommand('copy')`。
- 工具栏、预览容器、脚本都在内容层之外，**不会进入剪贴板**；不要整页全选复制。
- 成品文件交给用户后，由用户点「复制到公众号」去粘贴；本地图片、占位图需在公众号后台重新上传替换。

---

## 11. 风险速查表

| 写法 / 情况 | 级别 | 微信里的表现 | 正确做法 |
|-------------|------|--------------|----------|
| 文字没包 `<span leaf="">` | ERROR | 粘贴后样式大片丢失 | 每个文字节点包 leaf；装饰空元素用 `<span leaf=""><br></span>` |
| `<style>` / `<script>` / class / id | ERROR | 被剥离 | 内联样式 + 基础标签 |
| `display:grid` / `inline-grid` | ERROR | 布局失效 | `table` 或 `flex` |
| `background-clip:text` / 文字透明填充 | ERROR | 文字看不见 | 纯色文字 + 纯色/渐变卡片底 |
| `div` / `figure` | WARN | 被改写成 section/p | 直接写 `section` / `p` |
| 内联 `svg` | NOTE（不拦） | 个别版本被清掉 | 配文字标签兜底 |
| `position` / `float` | ERROR | 被移除或错位 | 正常流 + table |
| `overflow:hidden` | WARN | 可能被剥离 | 不用它裁文字/图片 |
| `white-space:pre` / `pre-wrap` | ERROR | 源码缩进变巨大空白 | 代码逐行写 `<p>` + 全角空格缩进 |
| `var(--x)` / 外链字体 | ERROR | 不支持 | 直接写色值 / 系统字体 |
| `table` 缺三属性、`td` 缺 `border` | ERROR | 出现默认灰框 | 补齐属性与 `border: none;` |
| 圆角 `table` 无 separate | ERROR | 圆角失效/缺角 | `border-collapse: separate; border-spacing: 0;` |
| 固定宽度 > 350px | ERROR | 手机横向滚动或裁切 | 百分比 / `max-width` |
| 正文 `<a href>` | ERROR | 不可点/被过滤 | 上标 `[n]` + 参考资料 |
| 外层无底色 | WARN | 粘贴后底色丢失 | 外层 `td` 写不透明 `background-color` |
| 整页深色底 | 设计禁止 | 白字落白底/深色反转 | 局部深色 `td` 卡片 |
| `<strong>` 上写 `font-size`/`border-bottom` | WARN | 编辑器重写样式 | 字号、下划线放外层 `<span>` |
| 中文半角标点 / 直引号 | WARN | 观感不统一 | 中文语境全角化，代码区不动 |
| 下划线/加粗过多 | WARN | 满屏重点 | 每段 ≤1 处划线、锚点 ≤5 |
| `<img>` 无 `max-width` 或写 `width:100%` | WARN | 大图溢出/小图糊 | `max-width:100%; height:auto; display:block` |
