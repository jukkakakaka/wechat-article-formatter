#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""公众号排版成品校验器（微信编辑器兼容性 + 内容规范）。

用法:
    python3 scripts/check_article.py 文章.html            # 校验预览成品的内容层
    python3 scripts/check_article.py 片段.html --fragment  # 校验独立正文片段
    python3 scripts/check_article.py 文章.html --strict    # 出现 WARN 也判失败

检查对象:
  - 文件里存在 id="article-content" 的元素时，只检查它内部（预览外壳不参与）
  - 否则把整个文件当作正文内容层

检查分两层（默认只拦 ERROR；加 --strict 时 WARN 也算不通过）：
  ERROR  平台硬伤：禁用标签/属性、外链与外部字体、定位/浮动/grid/CSS 变量/@media、
         white-space:pre、background-clip:text、<a href>、属性引号转义、
         文本未用 <span leaf=""> 包裹、表格属性与单元格边框、圆角表格缺 separate、
         固定宽度超限、空内容、结构错误
  WARN   兼容性提醒与编辑建议：div/figure 会被改写、overflow:hidden、
         z-index/动画/伪元素无效、中文半角标点、顶层对齐/底色不完整、
         关键词划线过多、锚点加粗过多、字体不在系统字体白名单、图片样式建议等
  NOTE   仅作提示、不影响通过：内联 SVG 可能被部分编辑器版本清掉等

注：flex、inline-block、box-shadow、线性渐变背景、overflow-x 横向滚动都按"可用"处理，
不再报错或警告（微信现代版本能正常渲染；只有 background-clip:text 文字裁切会被拦）。

退出码: 0 通过（--strict 下还要求 0 WARN）；1 未通过；2 文件无法读取。
"""

from __future__ import annotations

import argparse
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

# ---------------------------------------------------------------- 常量

VOID_TAGS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr",
}

BLOCK_TAGS = {
    "section", "p", "h1", "h2", "h3", "h4", "h5", "h6", "blockquote",
    "ul", "ol", "li", "figure", "figcaption", "td", "th",
}

FORBIDDEN_TAGS = {
    "style", "script", "link", "form", "input", "button",
    "textarea", "select", "option", "video", "audio", "canvas", "iframe",
    "object", "embed", "meta", "title", "head", "body", "html",
    "foreignobject", "animate", "animatetransform", "animatemotion", "set",
}

# (正则, 级别, 说明) —— 匹配 style 属性值（已转小写、压缩空白）
STYLE_RULES = [
    (r"position\s*:\s*(?:fixed|absolute|sticky)\b", "ERROR", "position fixed/absolute/sticky 不被支持"),
    (r"float\s*:", "ERROR", "float 不被支持，改用 table 或正常文档流"),
    (r"@(?:media|keyframes|import)\b", "ERROR", "@media / @keyframes / @import 不被支持"),
    (r"display\s*:\s*grid\b", "ERROR", "display:grid 不被支持，改用 table 布局"),
    (r"display\s*:\s*inline-grid\b", "ERROR", "display:inline-grid 不被支持"),
    (r"var\s*\(\s*--", "ERROR", "CSS 变量 var(--x) 不被支持"),
    (r"url\s*\([^)]*\.(?:woff2?|ttf|otf|eot)\b", "ERROR", "外部字体不被支持，只用系统字体"),
    (r"background(?:-image)?\s*:[^;]*url\s*\(\s*['\"]?https?://", "ERROR", "外链背景图会被屏蔽"),
    (r"white-space\s*:\s*pre", "ERROR", "white-space:pre/pre-wrap 不适合公众号代码块，请改成每行一个 <p>"),
    (r"background-clip\s*:\s*text\b", "ERROR", "background-clip:text 文字渐变会被剥离，文字可能看不见，请改用纯色"),
    (r"text-fill-color\s*:\s*transparent", "ERROR", "-webkit-text-fill-color:transparent 会让文字不可见，请改用纯色"),
    (r"overflow\s*:\s*hidden\b", "WARN", "overflow:hidden 可能被剥离，别拿它裁切文字（图片圆角装饰可接受）"),
    (r"z-index\s*:", "WARN", "z-index 在公众号内基本无效"),
    (r"(?:transition|animation)\s*:", "WARN", "过渡/动画在公众号内无效"),
    (r"::?(?:before|after|hover|focus|active|visited)\b", "WARN", "伪元素/交互伪类在公众号内无效"),
]

SIZE_RE = re.compile(r"(?:^|;)\s*width\s*:\s*(\d+(?:\.\d+)?)\s*px", re.I)
HAS_MAX_WIDTH = re.compile(r"max-width\s*:", re.I)
RADIUS_RE = re.compile(r"border-radius\s*:\s*([^;]+)", re.I)
BORDER_DECL = re.compile(
    r"(?:^|;)\s*border(?:-(?:top|right|bottom|left))?(?:-(?:width|style|color))?\s*:", re.I
)
BACKGROUND_PROP_RE = re.compile(r"(?:^|;)\s*background(?:-color|-image)?\s*:\s*([^;]+)", re.I)
GRADIENT_RE = re.compile(r"(?:repeating-)?(?:linear|radial|conic)-gradient\s*\(", re.I)
UNDERLINE_SPAN_RE = re.compile(
    r"(?:^|;)\s*(?:border-bottom(?:-width|-style|-color)?|text-decoration)\s*:\s*[^;]*(?:solid|underline)", re.I
)
ANCHOR_TAGS = {"strong", "b"}

CJK_RE = re.compile(r"[\u4e00-\u9fff\u3400-\u4dbf]")
ALNUM_RE = re.compile(r"[A-Za-z0-9]")
VISIBLE_CHAR_RE = re.compile(r"[\u3400-\u9fffA-Za-z0-9]")
CODE_STYLE_RE = re.compile(r"monospace|white-space\s*:\s*pre|courier|consolas|sf mono|FONT_MONO", re.I)
HALF_PUNCT_RE = re.compile(r"[\u4e00-\u9fff\u3400-\u4dbf][,.;:!?](?!\d)")
APOSTROPHE_WORD_RE = re.compile(r"[A-Za-z]'[A-Za-z]")
QUOTE_RE = re.compile(r"[\"']")
DASHED_FOURSIDE_RE = re.compile(r"(?:^|;)\s*border\s*:\s*[^;]*dashed", re.I)
MAX_FIXED_WIDTH = 350  # 块级固定像素宽上限
WARN_WIDTH = 150       # 超过该宽度且没有 max-width 时提醒
ALLOWED_FONTS = {
    "pingfang sc", "hiragino sans gb", "microsoft yahei", "songti sc", "stsong",
    "simsun", "courier new", "courier", "consolas", "menlo", "monaco", "sf mono",
    "georgia", "times new roman", "arial", "helvetica", "-apple-system",
    "blinkmacsystemfont", "sans-serif", "serif", "monospace", "system-ui",
    "inherit", "initial", "revert",
}
PLACEHOLDER_RE = re.compile(r"\{\{([^{}]{1,40})\}\}")
ALLOWED_PLACEHOLDERS = {"作者名", "一句话简介"}

MAX_ANCHORS = 5
MAX_MARK_RATIO = 0.75  # 有下划线标记的段落占比上限


class Issue:
    __slots__ = ("level", "line", "message")

    def __init__(self, level: str, line: int, message: str):
        self.level = level
        self.line = line
        self.message = message


# ---------------------------------------------------------------- 样式工具

def split_declarations(style: str) -> list[tuple[str, str]]:
    """按顶层分号拆分 CSS 声明；忽略引号/括号内的分号。"""
    decls: list[tuple[str, str]] = []
    buf: list[str] = []
    depth = 0
    quote: str | None = None
    i = 0
    while i < len(style):
        ch = style[i]
        if quote:
            buf.append(ch)
            if ch == "\\" and i + 1 < len(style):
                buf.append(style[i + 1])
                i += 2
                continue
            if ch == quote:
                quote = None
        elif ch in "\"'":
            quote = ch
            buf.append(ch)
        elif ch == "(":
            depth += 1
            buf.append(ch)
        elif ch == ")":
            depth = max(0, depth - 1)
            buf.append(ch)
        elif ch == ";" and depth == 0:
            decls.append("".join(buf))
            buf = []
        else:
            buf.append(ch)
        i += 1
    decls.append("".join(buf))
    out = []
    for part in decls:
        if ":" in part:
            key, value = part.split(":", 1)
            key = key.strip().lower()
            if key:
                out.append((key, value.strip()))
    return out


def get_decl(style: str, name: str) -> str:
    value = ""
    for key, val in split_declarations(style):
        if key == name:
            value = val
    return value


def is_opaque_color(value: str) -> bool:
    v = value.strip().lower()
    v = re.sub(r"!\s*important\s*$", "", v).strip()
    if not v or v in {"none", "transparent", "inherit", "initial", "unset"}:
        return False
    if "transparent" in v or "var(" in v:
        return False
    if "gradient(" in v:
        return True
    # 检查 rgba()/hsla() 的透明度
    for fn in re.finditer(r"(?:rgba?|hsla?)\(([^)]*)\)", v):
        args = fn.group(1).replace("/", ",").split(",")
        if len(args) == 4:
            alpha = args[3].strip()
            try:
                if alpha.endswith("%"):
                    if float(alpha[:-1]) < 100:
                        return False
                elif float(alpha) < 1:
                    return False
            except ValueError:
                return False
    for hexv in re.findall(r"#([0-9a-f]+)\b", v):
        if len(hexv) in (4, 8):
            alpha = hexv[-1] if len(hexv) == 4 else hexv[-2:]
            if alpha not in {"f", "ff"}:
                return False
    return bool(re.search(r"#[0-9a-f]{3,8}\b|(?:rgba?|hsla?)\(", v))


def has_opaque_background(style: str) -> bool:
    for key, val in split_declarations(style):
        if key in {"background", "background-color"} and is_opaque_color(val):
            return True
    return False


def has_any_background(style: str) -> bool:
    for key, val in split_declarations(style):
        if key in {"background", "background-color"}:
            v = val.strip().lower()
            if v and v not in {"none", "transparent", "inherit", "initial", "unset"}:
                return True
    return False


def has_gradient_background(style: str) -> bool:
    for key, val in split_declarations(style):
        if key in {"background", "background-image"} and GRADIENT_RE.search(val):
            return True
    return False


def text_align_of(style: str) -> str:
    raw = get_decl(style, "text-align").strip().lower()
    raw = re.sub(r"!\s*important\s*$", "", raw).strip()
    return raw


def normalize_style(style: str) -> str:
    return re.sub(r"\s+", " ", style or "").strip()


# ---------------------------------------------------------------- 内容层提取

def extract_content(raw: str) -> tuple[str, int]:
    """返回 (内容层 HTML, 起始行偏移)。没有 #article-content 时返回整份文件。"""
    m = re.search(
        r"<([a-zA-Z][\w-]*)\b[^>]*\bid\s*=\s*[\"']article-content[\"'][^>]*>", raw
    )
    if not m:
        return raw, 0
    tag = m.group(1)
    start = m.end()
    offset = raw.count("\n", 0, start)
    depth = 1
    pat = re.compile(r"<(/?)" + re.escape(tag) + r"\b[^>]*>", re.I)
    pos = start
    while True:
        mm = pat.search(raw, pos)
        if not mm:
            return raw[start:], offset
        if mm.group(1):
            depth -= 1
            if depth == 0:
                return raw[start:mm.start()], offset
        elif not mm.group(0).rstrip(">").rstrip().endswith("/"):
            depth += 1
        pos = mm.end()


# ---------------------------------------------------------------- 校验器

class Checker(HTMLParser):
    def __init__(self, line_offset: int, fragment: bool, allow_empty: bool = False):
        super().__init__(convert_charrefs=True)
        self.line_offset = line_offset
        self.fragment_mode = fragment
        self.allow_empty = allow_empty
        self.issues: list[Issue] = []
        self._seen: set[tuple[str, str]] = set()

        # 结构栈: 每项 (tag, is_leaf, is_code, alignment, gradient_active)
        self.stack: list[tuple[str, bool, bool, str, bool]] = []
        self.leaf_depth = 0
        self.code_depth = 0
        self.leaf_count = 0
        self.text_nodes = 0
        self.unwrapped: list[tuple[str, str]] = []

        # 文本与标点
        self.punct_parts: list[str] = []
        self.punct_samples: list[str] = []
        self.visible = False

        # 对齐 / 底色 / 渐变
        self.root_tag: str | None = None
        self.root_has_bg = False
        self.first_td_checked = False
        self.first_td_has_bg = False
        self.alignment_warned = False
        self.bg_warned = False
        self.gradient_warned = False
        self.gradient_active = False
        self.readability_issues: list[str] = []

        # 密度统计
        self.paragraph_count = 0
        self.marked_paragraphs: set[int] = set()
        self.mark_count = 0
        self.anchor_count = 0
        self.anchor_counted: set[int] = set()
        self.open_paragraphs: list[int] = []

    # ---- 工具 ----
    def line(self) -> int:
        return self.getpos()[0] + self.line_offset

    def add(self, level: str, message: str, dedupe: bool = True) -> None:
        key = (level, message)
        if dedupe and key in self._seen:
            return
        self._seen.add(key)
        self.issues.append(Issue(level, self.line(), message))

    def push(self, tag: str, is_leaf: bool, is_code: bool, align: str, grad: bool) -> None:
        self.stack.append((tag, is_leaf, is_code, align, grad))

    def pop_to(self, tag: str) -> None:
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                if i != len(self.stack) - 1:
                    dangling = "、".join(f"<{t}>" for t, *_ in self.stack[i + 1:])
                    self.add("WARN", f"标签嵌套有误：</{tag}> 之前缺少 {dangling} 的闭合标签")
                while len(self.stack) > i:
                    t, leaf, code, _, _ = self.stack.pop()
                    if leaf:
                        self.leaf_depth -= 1
                    if code:
                        self.code_depth -= 1
                        self.flush_punctuation()
                    if t == "p" and self.open_paragraphs:
                        self.open_paragraphs.pop()
                self.gradient_active = self.stack[-1][4] if self.stack else False
                return
        self.add("WARN", f"多余的闭合标签 </{tag}>，没有找到对应的起始标签")

    def inherited_alignment(self) -> str:
        for _, _, _, align, _ in reversed(self.stack):
            if align:
                return align
        return ""

    # ---- 标签检查 ----
    def handle_starttag(self, tag, attrs):
        raw = self.get_starttag_text() or ""
        line = self.line()
        if re.search(r"=\s*\\[\"']", raw):
            self.add("ERROR", "属性值引号被反斜杠转义，style 会被截断；请使用正常引号")

        ad = {k.lower(): (v if v is not None else "") for k, v in attrs}
        for key in ad:
            if key in {"class", "id"} or key.startswith("on"):
                self.add("ERROR", f"{key} 属性会被剥离，请使用静态内联样式")

        if tag in FORBIDDEN_TAGS:
            self.add("ERROR", f"<{tag}> 不被支持（正文只能使用 section/p/span/table 等基础标签）")

        style = ad.get("style", "") or ""
        style_norm = normalize_style(style)
        style_low = style_norm.lower()
        self.styles_checks(tag, ad, style_norm, style_low, line)

        if tag == "a" and "href" in ad:
            self.add("ERROR", "正文外链不可点击：请把 <a href> 转为上标序号 + 文末参考资料列表")

        if tag == "figure" or tag == "figcaption":
            self.add("WARN", f"<{tag}> 可能被微信改写，建议改用 p/section")
        if tag == "div":
            self.add("WARN", "<div> 会被微信改写成 section，建议直接写 section 或 p")
        if tag == "svg":
            self.add("NOTE", "内联 SVG 在部分编辑器版本里可能被清掉；已配文字标签的图标块不受影响")

        # SVG 内部引用
        for key in ("fill", "stroke", "filter", "clip-path", "mask", "style"):
            val = ad.get(key, "")
            if val and re.search(r"url\s*\(\s*['\"]?\s*#", val, re.I):
                self.add("WARN", "SVG 的 url(#id) 引用可能被过滤，改用自包含静态图形")

        if tag == "table":
            self.check_table(ad, style_low)
        if tag in {"td", "th"}:
            self.check_cell(tag, style_norm)
            if not self.first_td_checked:
                self.first_td_checked = True
                self.first_td_has_bg = has_any_background(style)

        if tag == "img":
            self.check_img(ad)

        if tag in ANCHOR_TAGS and style_low:
            if re.search(r"font-size\s*:|border-bottom", style_low):
                self.add("WARN", "不要在 <strong> 上写 font-size / border-bottom；把字号和高亮放在外层 <span> 上")
            if self.anchor_count < 1000:
                # 同一段落内的多个 strong 合并计一次锚点；用起始行去重同一标签
                self.anchor_count += 1
        if tag in {"strong", "b"} and not style_low:
            self.anchor_count += 1

        # 进入标签：维护 leaf / code / 对齐 / 渐变
        is_leaf = "leaf" in ad
        is_code = tag in {"code", "pre"} or bool(CODE_STYLE_RE.search(style))
        if tag in {"br", "svg"} or is_code:
            self.flush_punctuation()
        if is_leaf:
            self.leaf_count += 1

        own_align = text_align_of(style)
        if own_align in {"start", "end"}:
            self.add("WARN", "text-align 使用 start/end 跨端不一致，请改用 left/right/center")
        align = own_align if own_align and own_align not in {"inherit", "unset"} else self.inherited_alignment()

        if tag in BLOCK_TAGS and not self.fragment_mode and not self.alignment_warned:
            if align not in {"left", "right", "center", "justify"}:
                self.add("WARN", "正文顶层区块未显式设置 text-align（left/center/right），不要依赖粘贴目标默认对齐")
                self.alignment_warned = True

        # 根底色：看第一个顶层元素或其内第一个 td 是否有不透明底色
        if self.root_tag is None:
            self.root_tag = tag
            self.root_has_bg = has_any_background(style)

        if is_leaf:
            self.leaf_depth += 1
        if is_code:
            self.code_depth += 1

        # 文字渐变底检测（每个元素各自记录状态，出栈时恢复）
        if has_gradient_background(style):
            grad_state = True
        elif has_opaque_background(style):
            grad_state = False
        else:
            grad_state = self.gradient_active

        if tag == "p":
            self.paragraph_count += 1
            self.open_paragraphs.append(self.paragraph_count)

        # 关键词下划线 / 锚点密度统计
        if tag == "span" and style_low and UNDERLINE_SPAN_RE.search(style_low):
            self.mark_count += 1
            if self.open_paragraphs:
                self.marked_paragraphs.add(self.open_paragraphs[-1])

        if tag == "img":
            self.visible = True

        if tag not in VOID_TAGS:
            self.push(tag, is_leaf, is_code, align, grad_state)
            self.gradient_active = grad_state
        else:
            if is_leaf:
                self.leaf_depth -= 1
            if is_code:
                self.code_depth -= 1

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID_TAGS:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if tag in BLOCK_TAGS:
            self.flush_punctuation()
        self.pop_to(tag)

    # ---- 具体检查 ----
    def styles_checks(self, tag, ad, style_norm, style_low, line):
        if not style_low:
            return
        for pattern, level, message in STYLE_RULES:
            if re.search(pattern, style_low):
                key = (level, message)
                if key not in self._seen:
                    self._seen.add(key)
                    self.issues.append(Issue(level, line, f"<{tag}>: {message}"))
        for m in SIZE_RE.finditer(style_low):
            px = float(m.group(1))
            if px > MAX_FIXED_WIDTH:
                self.add("ERROR", f"<{tag}> 固定宽度 width:{m.group(1)}px 超过 {MAX_FIXED_WIDTH}px，改用百分比或 max-width")
            elif px >= WARN_WIDTH and not HAS_MAX_WIDTH.search(style_low):
                self.add("WARN", f"<{tag}> 固定宽度 width:{m.group(1)}px（≥{WARN_WIDTH}px）未配 max-width，手机端可能溢出")
        # 字体：只允许系统字体栈，避免外链/不存在字体被静默替换
        for fam in self._font_families(style_norm):
            if fam not in ALLOWED_FONTS and "{{" not in fam:
                self.add("WARN", f"font-family 里的「{fam}」不在系统字体白名单内，公众号里会回退成默认字体；请改用 FONT_SANS / FONT_SERIF / FONT_MONO 字体栈")

    @staticmethod
    def _font_families(style: str) -> list[str]:
        out: list[str] = []
        for key, val in split_declarations(style):
            if key != "font-family":
                continue
            for part in val.split(","):
                fam = part.strip().strip("\"\'").strip()
                fam = re.sub(r"\s+", " ", fam).lower()
                if fam:
                    out.append(fam)
        return out

    def check_table(self, ad, style_low):
        missing = []
        for key in ("border", "cellpadding", "cellspacing"):
            if ad.get(key, "").strip() != "0":
                missing.append(f'{key}="0"')
        if missing:
            self.add("ERROR", f"<table> 缺少 {' '.join(missing)}（否则会出默认灰框）")
        radius = RADIUS_RE.search(style_low)
        if radius and re.search(r"[1-9]", radius.group(1)):
            if not re.search(r"border-collapse\s*:\s*separate", style_low):
                self.add("ERROR", "带 border-radius 的 <table> 必须写 border-collapse: separate; border-spacing: 0;")
            elif not re.search(r"border-spacing\s*:\s*0", style_low):
                self.add("ERROR", "带 border-radius 的 <table> 必须写 border-spacing: 0;")

    def check_cell(self, tag, style_norm):
        if not style_norm:
            self.add("ERROR", f"<{tag}> 缺少内联 style（至少写 border: none;）")
        elif not BORDER_DECL.search(style_norm):
            self.add("ERROR", f"<{tag}> 的 style 缺少 border 声明（默认写 border: none;）")

    def check_img(self, ad):
        if not ad.get("src", "").strip():
            self.add("ERROR", "<img> 缺少 src")
        style_low = normalize_style(ad.get("style", "")).lower()
        if "max-width" not in style_low:
            self.add("WARN", "<img> 建议写 max-width:100%;height:auto;display:block;margin:0 auto")
        if re.search(r"(?<![-\w])width\s*:\s*100%", style_low):
            self.add("WARN", "<img> 不建议写 width:100%（小图会被拉糊），改用 max-width:100%")

    # ---- 文本节点 ----
    def handle_data(self, data):
        if any(t in {"script", "style", "head", "title"} for t, *_ in self.stack):
            return
        if any(t == "svg" for t, *_ in self.stack):
            return
        text = data.strip()
        if not text:
            return

        if self.code_depth == 0:
            self.punct_parts.append(data)

        if not VISIBLE_CHAR_RE.search(text):
            return
        self.visible = True
        self.text_nodes += 1
        if self.leaf_depth == 0:
            parent = next((t for t, *_ in reversed(self.stack)), "(root)")
            if len(self.unwrapped) < 8:
                snippet = text[:22] + ("…" if len(text) > 22 else "")
                self.unwrapped.append((snippet, parent))

    # ---- 标点汇总 ----
    def flush_punctuation(self):
        if not self.punct_parts:
            return
        text = "".join(self.punct_parts)
        self.punct_parts = []
        if not (CJK_RE.search(text) or ALNUM_RE.search(text)):
            return
        masked = APOSTROPHE_WORD_RE.sub(lambda m: " " * len(m.group()), text)
        hits = set(m.start() for m in HALF_PUNCT_RE.finditer(text))
        hits |= set(m.start() for m in QUOTE_RE.finditer(masked))
        for at in sorted(hits):
            left = max(0, at - 10)
            snippet = ("…" if left else "") + text[left:at + 16].replace("\n", " ")
            if len(self.punct_samples) < 60:
                self.punct_samples.append(snippet)

    # ---- 收尾 ----
    def finish(self) -> "Report":
        self.flush_punctuation()

        if self.unwrapped:
            sample = "；".join(f"「{s}」在 <{p}> 内" for s, p in self.unwrapped[:4])
            self.add("ERROR", f"{len(self.unwrapped)} 处文字未被 <span leaf=\"\"> 包裹（嵌套的 strong/span 内文字同样要包），粘贴后样式会丢失：{sample}")
        if self.text_nodes > 0 and self.leaf_count == 0:
            self.add("ERROR", "全文没有任何 <span leaf=\"\"> 包裹，粘贴到公众号后样式会大面积丢失")

        if self.punct_samples:
            uniq = list(dict.fromkeys(self.punct_samples))
            sample = "；".join(f"「{s}」" for s in uniq[:5])
            self.add("WARN", f"正文有 {len(self.punct_samples)} 处疑似半角标点/英文直引号（中文语境应改全角；代码区不计）：{sample}")

        if not self.fragment_mode and self.root_tag is not None:
            if not (self.root_has_bg or self.first_td_has_bg):
                self.add("WARN", "最外层容器没有不透明底色；请把页面底色写到外层 <td> 的 background-color 上")

        if self.paragraph_count > 0:
            marked_ratio = len(self.marked_paragraphs) / self.paragraph_count
            if self.mark_count > self.paragraph_count or marked_ratio > MAX_MARK_RATIO:
                self.add(
                    "WARN",
                    f"关键词下划线偏多：{self.mark_count} 处划线 / {self.paragraph_count} 段（标记段落占比 {marked_ratio:.0%}）。"
                    f"建议每段最多 1 处、标记段落不超过 {MAX_MARK_RATIO:.0%}（宁缺毋滥）",
                )
        if self.anchor_count > MAX_ANCHORS:
            self.add("WARN", f"锚点强调（<strong> 等）共 {self.anchor_count} 处，超过 {MAX_ANCHORS} 处上限；请收敛到 3–5 处")

        if self.stack:
            left = "、".join(f"<{t}>" for t, *_ in self.stack[:6])
            self.add("WARN", f"有 {len(self.stack)} 个标签没有闭合：{left}" + ("…" if len(self.stack) > 6 else ""))
        if not self.visible and not self.allow_empty:
            self.add("ERROR", "内容层为空：没有可发布的文字或图片")

        stats = {
            "leaf": self.leaf_count,
            "paragraphs": self.paragraph_count,
            "marks": self.mark_count,
            "marked_paragraphs": len(self.marked_paragraphs),
            "anchors": self.anchor_count,
            "text_nodes": self.text_nodes,
        }
        return Report(self.issues, stats)


class Report:
    def __init__(self, issues: list[Issue], stats: dict):
        self.issues = issues
        self.stats = stats

    @property
    def errors(self) -> list[Issue]:
        return [i for i in self.issues if i.level == "ERROR"]

    @property
    def warnings(self) -> list[Issue]:
        return [i for i in self.issues if i.level == "WARN"]

    @property
    def notes(self) -> list[Issue]:
        return [i for i in self.issues if i.level == "NOTE"]


def audit_html(raw: str, *, fragment: bool = False, allow_empty: bool = False) -> Report:
    content, offset = extract_content(raw)
    checker = Checker(offset, fragment, allow_empty)
    checker.feed(content)
    checker.close()
    report = checker.finish()
    if not fragment:
        left = sorted({m.group(1).strip() for m in PLACEHOLDER_RE.finditer(content)} - ALLOWED_PLACEHOLDERS)
        if left:
            hint = "；".join("{{" + x + "}}" for x in left[:6])
            report.issues.append(Issue("WARN", 0, f"还有模板占位符未替换：{hint}（签名区的 {{{{作者名}}}}/{{{{一句话简介}}}} 可保留）"))
    return report


def summarize(report: Report, *, strict: bool = False, show_stats: bool = True) -> int:
    errors = report.errors
    warns = report.warnings
    if show_stats:
        s = report.stats
        print(
            f"统计: leaf 包裹 {s['leaf']} 处 · 段落 {s['paragraphs']} 个 · 下划线 {s['marks']} 处"
            f"（涉及 {s['marked_paragraphs']} 段）· 锚点 <strong> {s['anchors']} 处"
        )
    for issue in sorted(report.issues, key=lambda i: (i.line, i.level)):
        where = f"第 {issue.line} 行: " if issue.line else ""
        print(f"  [{issue.level}] {where}{issue.message}")
    notes = report.notes if hasattr(report, "notes") else []
    print(f"结果: {len(errors)} 个错误，{len(warns)} 个警告" + (f"，{len(notes)} 条提示" if notes else ""))
    if errors:
        print("未通过：修复以上 ERROR 后重新检查。")
        return 1
    if strict and warns:
        print("未通过（--strict）：WARN 也要清零后再交付。")
        return 1
    if warns:
        print("通过（仍有警告，交付前建议逐条清零）。")
    else:
        print("通过：0 错误 0 警告。")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="公众号排版成品校验")
    ap.add_argument("file", help="HTML 文件（预览成品或正文片段）")
    ap.add_argument("--fragment", action="store_true", help="按独立片段校验：不要求顶层对齐与根底色")
    ap.add_argument("--strict", action="store_true", help="出现 WARN 也返回失败（交付前推荐）")
    args = ap.parse_args(argv)

    path = Path(args.file)
    try:
        raw = path.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"读取失败: {exc}", file=sys.stderr)
        return 2
    if not raw.strip():
        print("读取失败: 文件为空", file=sys.stderr)
        return 2

    print(f"校验: {path}")
    report = audit_html(raw, fragment=args.fragment)
    return summarize(report, strict=args.strict)


if __name__ == "__main__":
    sys.exit(main())
