#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""输入归一化：把多种格式的稿件转成 Markdown 草稿，供排版流程使用。

支持:
  .md / .markdown   已规范好的 Markdown（只做换行清洗，可直接进入排版）
  .txt              纯文本：按空行分段、按常见序号/标题特征识别章节与列表
  .html / .htm      网页或富文本剪藏：按语义转成 Markdown（保留链接、图片、表格）
  .docx             Word 文档（零依赖解析 docx 内 XML，图片解包到 <输出名>_assets/）
  .doc              macOS 下走 textutil 转纯文本；其他系统请先另存为 .docx
  .pdf              需要本机有 pdftotext 或 pypdf；没有时请用文档读取工具分页取文

用法:
    python3 scripts/ingest.py 稿件.docx -o 稿件.draft.md
    python3 scripts/ingest.py 稿件.html -o 稿件.draft.md
    python3 scripts/ingest.py 稿件.txt  -o 稿件.draft.md

输出是一份 Markdown 草稿：标题用 # / ## / ###，引用用 >，列表用 - / 1.，图片 ![]()，
链接 [](), 代码块 ```。后续排版以这份草稿为准，**草稿不改写原文文字**。
"""

from __future__ import annotations

import argparse
import html as html_lib
import os
import posixpath
import re
import shutil
import subprocess
import sys
import zipfile
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
R_NS = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
A_NS = "{http://schemas.openxmlformats.org/drawingml/2006/main}"

CJK = r"\u3400-\u9fff"
SENTENCE_END = "。！？!?…；;：:」』”\"）)】]"
TERMINAL = "。！？!?…."
HEADING_RE = [
    (re.compile(rf"^第[{CJK}0-9〇零百]+[章篇部]\s*[、.．:：]?\s*\S"), 2),
    (re.compile(rf"^第[{CJK}0-9〇零百]+节\s*[、.．:：]?\s*\S"), 3),
    (re.compile(rf"^[{CJK}]{{1,3}}[、.．]\s*\S"), 2),
    (re.compile(rf"^（[{CJK}0-9]+）\s*\S"), 3),
]
BULLET_RE = re.compile(r"^\s*(?:[-*•·▪◦]|—)\s+(.+)$")
ORDERED_RE = re.compile(r"^\s*(\d{1,2})[.、)）]\s+(.+)$")


# ================================================================ 文本工具

def clean_text(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = text.replace("\u00a0", " ").replace("\ufeff", "")
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip() + "\n"


def is_cjk(ch: str) -> bool:
    return bool(ch) and ("\u3400" <= ch <= "\u9fff")


def _ends_terminal(s: str) -> bool:
    s = s.rstrip()
    while s and s[-1] in "”’」』）)】]\"'":
        s = s[:-1]
    return bool(s) and s[-1] in "。！？!?…."


def smart_join(lines: list[str]) -> list[str]:
    """把一段连续行按语义合并：上一行没说完（无句末标点）就续接到下一行。"""
    out: list[str] = []
    for raw in lines:
        line = raw.strip()
        if not line:
            continue
        if out and not _ends_terminal(out[-1]):
            prev = out[-1]
            sep = "" if (is_cjk(prev[-1]) or is_cjk(line[0])) else " "
            out[-1] = prev + sep + line
        else:
            out.append(line)
    return out


def detect_plain_heading(line: str) -> int | None:
    stripped = line.strip()
    if not stripped or len(stripped) > 36:
        return None
    if stripped.endswith(tuple("。！？!?…")):
        return None
    m = re.match(r"^(#{1,6})\s+(.+)$", stripped)
    if m:
        return len(m.group(1))
    for pat, level in HEADING_RE:
        if pat.match(stripped):
            return level
    return None


def plain_to_markdown(text: str, *, first_line_is_title: bool = True) -> str:
    """纯文本 → Markdown。只识别结构，不改写文字。"""
    text = clean_text(text)
    lines = text.split("\n")
    blocks: list[str] = []
    i = 0
    first_block_done = False

    def push_paragraph(lines_buf: list[str]) -> None:
        nonlocal first_block_done
        merged = smart_join(lines_buf)
        for para in merged:
            if not para:
                continue
            if first_line_is_title and not first_block_done:
                first_block_done = True
                if (len(para) <= 30 and not para.endswith(tuple("。！？!?，,；;：:"))
                        and detect_plain_heading(para) is None):
                    blocks.append(f"# {para}")
                    continue
            blocks.append(para)

    while i < len(lines):
        raw = lines[i]
        line = raw.strip()
        if not line:
            i += 1
            continue
        if line.startswith("```"):
            fence = [line]
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                fence.append(lines[i])
                i += 1
            if i < len(lines):
                fence.append(lines[i].strip())
                i += 1
            blocks.append("\n".join(fence))
            first_block_done = True
            continue
        m_hash = re.match(r"^(#{1,6})\s+(.*)$", line)
        if m_hash:
            first_block_done = True
            blocks.append(f"{m_hash.group(1)} {m_hash.group(2).strip()}")
            i += 1
            continue
        lvl = detect_plain_heading(line)
        if lvl is not None:
            first_block_done = True
            blocks.append(f"{'#' * max(1, min(6, lvl))} {line}")
            i += 1
            continue
        if line.startswith(">"):
            quote_lines = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote_lines.append(lines[i].strip()[1:].strip())
                i += 1
            blocks.append("\n".join(("> " + q) if q else ">" for q in quote_lines))
            first_block_done = True
            continue
        m_bullet = BULLET_RE.match(line)
        m_order = ORDERED_RE.match(line)
        if m_bullet or m_order:
            first_block_done = True
            buf = []
            while i < len(lines):
                cur = lines[i].strip()
                mb = BULLET_RE.match(cur)
                mo = ORDERED_RE.match(cur)
                if mb:
                    buf.append(f"- {mb.group(1).strip()}")
                elif mo:
                    buf.append(f"{mo.group(1)}. {mo.group(2).strip()}")
                elif cur and buf and not detect_plain_heading(cur) and not cur.startswith(">"):
                    # 续行：接在上一条列表项后面
                    buf[-1] += ("" if (is_cjk(buf[-1][-1]) or is_cjk(cur[0])) else " ") + cur
                else:
                    break
                i += 1
            blocks.append("\n".join(buf))
            continue

        # 普通段落：连续非空行归为一组
        para_lines = []
        while i < len(lines):
            cur = lines[i].strip()
            if not cur:
                break
            if cur.startswith(("```", "#", ">")) or detect_plain_heading(cur) or BULLET_RE.match(cur) or ORDERED_RE.match(cur):
                break
            para_lines.append(cur)
            i += 1
        if para_lines:
            push_paragraph(para_lines)

    return clean_text("\n\n".join(blocks))


# ================================================================ HTML → Markdown

BLOCK_HTML = {
    "p", "div", "section", "article", "header", "footer", "main", "aside",
    "blockquote", "ul", "ol", "li", "h1", "h2", "h3", "h4", "h5", "h6",
    "table", "pre", "figure", "figcaption", "hr",
}
SKIP_HTML = {"script", "style", "head", "noscript", "svg", "template", "nav", "iframe"}


class HTMLToMarkdown(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.blocks: list[str] = []
        self.buf: list[str] = []
        self.skip_depth = 0
        self.href_stack: list[str] = []
        self.list_stack: list[list] = []  # [type, counter]
        self.li_prefix = ""
        self.heading = 0
        self.quote_depth = 0
        self.in_pre = 0
        self.pre_buf: list[str] = []
        self.in_table = 0
        self.rows: list[list[str]] = []
        self.row: list[str] = []
        self.cell_buf: list[str] | None = None
        self.inline_stack: list[str] = []

    # 文本收集 ----------------------------------------------------------
    def handle_data(self, data):
        if self.skip_depth:
            return
        if self.cell_buf is not None:
            self.cell_buf.append(data)
        elif self.in_pre:
            self.pre_buf.append(data)
        else:
            self.buf.append(data)

    # 标签 --------------------------------------------------------------
    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        ad = {k.lower(): (v or "") for k, v in attrs}
        if tag in SKIP_HTML:
            self.skip_depth += 1
            return
        if self.skip_depth:
            return
        if tag == "br":
            if self.cell_buf is not None:
                self.cell_buf.append(" ")
            else:
                self.buf.append("\n")
            return
        if tag == "hr":
            self.flush()
            self.blocks.append("---")
            return
        if tag == "img":
            src = ad.get("src") or ad.get("data-src") or ""
            alt = ad.get("alt", "")
            if src:
                self.buf.append(f"![{alt}]({src})")
            return
        if tag == "a":
            self.href_stack.append(ad.get("href", ""))
            self.buf.append("[")
            return
        if tag in {"strong", "b"}:
            self.buf.append("**")
            return
        if tag in {"em", "i"}:
            self.buf.append("*")
            return
        if tag == "code" and not self.in_pre:
            self.buf.append("`")
            return
        if tag == "pre":
            self.flush()
            self.in_pre += 1
            self.pre_buf = []
            return
        if tag == "blockquote":
            self.flush()
            self.quote_depth += 1
            return
        if tag in {"ul", "ol"}:
            self.flush()
            self.list_stack.append([tag, 0])
            return
        if tag == "li":
            self.flush()
            if self.list_stack:
                kind, cnt = self.list_stack[-1]
                cnt += 1
                self.list_stack[-1][1] = cnt
                self.buf.append(f"{cnt}. " if kind == "ol" else "- ")
            else:
                self.buf.append("- ")
            return
        if tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            self.flush()
            self.heading = int(tag[1])
            return
        if tag == "table":
            self.flush()
            self.in_table += 1
            self.rows = []
            return
        if tag == "tr" and self.in_table:
            self.row = []
            return
        if tag in {"td", "th"} and self.in_table:
            self.cell_buf = []
            return
        if tag in {"p", "div", "section", "article", "header", "footer", "main",
                   "aside", "figure", "figcaption"}:
            if not self._buf_is_list_marker():
                self.flush()
            return

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag.lower() not in {"br", "hr", "img", "input", "meta", "link"}:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        tag = tag.lower()
        if tag in SKIP_HTML:
            self.skip_depth = max(0, self.skip_depth - 1)
            return
        if self.skip_depth:
            return
        if tag == "a":
            href = self.href_stack.pop() if self.href_stack else ""
            if href and not href.startswith(("javascript:", "#")):
                self.buf.append(f"]({href})")
            else:
                self.buf.append("]")
            return
        if tag in {"strong", "b"}:
            self.buf.append("**")
            return
        if tag in {"em", "i"}:
            self.buf.append("*")
            return
        if tag == "code" and not self.in_pre:
            self.buf.append("`")
            return
        if tag == "pre":
            self.in_pre = max(0, self.in_pre - 1)
            code = "".join(self.pre_buf).strip("\n")
            self.blocks.append("```\n" + code + "\n```")
            self.pre_buf = []
            return
        if tag in {"td", "th"} and self.in_table and self.cell_buf is not None:
            cell = re.sub(r"\s+", " ", "".join(self.cell_buf)).strip().replace("|", "\\|")
            self.row.append(cell)
            self.cell_buf = None
            return
        if tag == "tr" and self.in_table:
            self.rows.append(self.row)
            self.row = []
            return
        if tag == "table" and self.in_table:
            self.flush()
            self.in_table = max(0, self.in_table - 1)
            self._emit_table()
            return
        if tag == "li":
            self.flush()
            return
        if tag in {"ul", "ol"}:
            self.flush()
            if self.list_stack:
                self.list_stack.pop()
            return
        if tag == "blockquote":
            self.flush()
            self.quote_depth = max(0, self.quote_depth - 1)
            return
        if tag in {"h1", "h2", "h3", "h4", "h5", "h6"} and self.heading:
            text = self.clean_inline("".join(self.buf))
            self.buf = []
            self.heading = 0
            if text:
                self.blocks.append(f"{'#' * int(tag[1])} {text}")
            return
        if tag in BLOCK_HTML:
            self.flush()

    # 输出 --------------------------------------------------------------
    def clean_inline(self, text: str) -> str:
        text = re.sub(r"[ \t\r\n]+", " ", text)
        text = re.sub(r"\*\*\s*\*\*", "", text)
        return text.strip()

    def _buf_is_list_marker(self) -> bool:
        return bool(re.fullmatch(r"\s*(?:-|\d+\.)\s*", "".join(self.buf)))

    def flush(self, prefix: str = ""):
        if self.heading and not prefix:
            return  # 标题内容在 h 结束标签统一收尾，避免内部块级标签把它冲掉
        raw = "".join(self.buf)
        self.buf = []
        if not raw.strip():
            return
        # 段落内部换行（来自 <br>）保留为硬换行；其它空白压成一个空格
        lines = [self.clean_inline(part) for part in raw.split("\n")]
        lines = [ln for ln in lines if ln]
        if not lines:
            return
        text = "\n".join(lines)
        if self.heading and not prefix:
            # 标题内容在遇到内部块级时也可能走到这里，忽略，由 h 标签收尾处理
            return
        if self.quote_depth:
            text = "\n".join("> " + ln for ln in text.split("\n"))
        block = (prefix + text) if not self.quote_depth else text
        if prefix:
            q = "> " * self.quote_depth
            first, *rest = block.split("\n")
            block = f"{q}{prefix}{first}\n" + "\n".join(f"{q}{ln}" for ln in rest)
        list_re = re.compile(r"^(?:-|\d+\.) ")
        if self.blocks and list_re.match(block) and list_re.match(self.blocks[-1]):
            self.blocks[-1] += "\n" + block
        else:
            self.blocks.append(block)

    def _emit_table(self):
        rows = [r for r in self.rows if any(c.strip() for c in r)]
        if not rows:
            return
        cols = max(len(r) for r in rows)
        rows = [r + [""] * (cols - len(r)) for r in rows]
        out = ["| " + " | ".join(rows[0]) + " |",
               "| " + " | ".join(["---"] * cols) + " |"]
        out += ["| " + " | ".join(r) + " |" for r in rows[1:]]
        self.blocks.append("\n".join(out))

    def result(self) -> str:
        self.flush()
        if self.in_pre and self.pre_buf:
            self.blocks.append("```\n" + "".join(self.pre_buf).strip("\n") + "\n```")
        cleaned = [b.strip() for b in self.blocks if b and b.strip()]
        return clean_text("\n\n".join(cleaned))


def html_to_markdown(text: str) -> str:
    parser = HTMLToMarkdown()
    parser.feed(text)
    parser.close()
    return parser.result()


# ================================================================ DOCX → Markdown

def _local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1] if "}" in tag else tag


def _truthy(el) -> bool:
    if el is None:
        return False
    val = el.get(W + "val")
    return val is None or val.lower() not in {"0", "false", "off", "none"}


class DocxReader:
    def __init__(self, path: Path, assets_dir: Path, md_dir: Path):
        self.path = path
        self.assets_dir = assets_dir
        self.md_dir = md_dir
        self.zip = zipfile.ZipFile(path)
        self.heading_styles: dict[str, int] = {}
        self.rels: dict[str, str] = {}       # rId → zip 内路径
        self.links: dict[str, str] = {}      # rId → 外部 URL
        self.img_counter = 0
        self._load_styles()
        self._load_rels()

    def _load_styles(self):
        try:
            root = ET.fromstring(self.zip.read("word/styles.xml"))
        except (KeyError, ET.ParseError):
            return
        for st in root.iter(W + "style"):
            sid = st.get(W + "styleId") or ""
            name_el = st.find(W + "name")
            name = (name_el.get(W + "val") if name_el is not None else "") or ""
            m = re.search(r"(?:heading|标题)\s*([1-6])", name, re.I) or re.fullmatch(r"([1-6])", sid)
            if m:
                self.heading_styles[sid] = int(m.group(1))
            elif re.search(r"^(title|标题)$", name, re.I) or sid.lower() == "title":
                self.heading_styles[sid] = 1

    def _load_rels(self):
        try:
            root = ET.fromstring(self.zip.read("word/_rels/document.xml.rels"))
        except (KeyError, ET.ParseError):
            return
        for rel in root:
            rid = rel.get("Id") or ""
            target = rel.get("Target") or ""
            mode = rel.get("TargetMode") or ""
            if mode.lower() == "external":
                if target.startswith(("http://", "https://", "mailto:")):
                    self.links[rid] = target
            elif target:
                if target.startswith("/"):
                    member = target.lstrip("/")
                else:
                    member = posixpath.normpath(posixpath.join("word", target))
                self.rels[rid] = member

    def _save_image(self, rid: str) -> str:
        member = self.rels.get(rid)
        if not member:
            return ""
        try:
            data = self.zip.read(member)
        except KeyError:
            return ""
        suffix = Path(member).suffix.lower() or ".png"
        if suffix not in {".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp", ".svg"}:
            return ""
        self.assets_dir.mkdir(parents=True, exist_ok=True)
        self.img_counter += 1
        target = self.assets_dir / f"image{self.img_counter}{suffix}"
        target.write_bytes(data)
        rel = os.path.relpath(target, self.md_dir).replace(os.sep, "/")
        return rel

    # ---- 行内 ----
    def _run(self, run) -> str:
        rpr = run.find(W + "rPr")
        bold = italic = underline = False
        if rpr is not None:
            bold = _truthy(rpr.find(W + "b"))
            italic = _truthy(rpr.find(W + "i"))
            u_el = rpr.find(W + "u")
            underline = u_el is not None and (u_el.get(W + "val") or "single").lower() != "none"
        parts: list[str] = []
        for child in run:
            tag = _local(child.tag)
            if tag == "t":
                parts.append(child.text or "")
            elif tag == "tab":
                parts.append(" ")
            elif tag in {"br", "cr"}:
                parts.append("\n")
            elif tag == "noBreakHyphen":
                parts.append("-")
            elif tag == "drawing" or tag == "pict":
                for blip in child.iter(A_NS + "blip"):
                    rid = blip.get(R_NS + "embed") or blip.get(R_NS + "link") or ""
                    rel = self._save_image(rid)
                    if rel:
                        parts.append(f"![](<{rel}>)")
        text = "".join(parts)
        if not text.strip():
            return text
        core = text.strip()
        lead = text[:len(text) - len(text.lstrip())]
        tail = text[len(text.rstrip()):]
        if underline:
            core = f"<u>{core}</u>"
        marker = "***" if bold and italic else "**" if bold else "*" if italic else ""
        if marker:
            core = f"{marker}{core}{marker}"
        return lead + core + tail

    def _inline_children(self, elem) -> str:
        out: list[str] = []
        for child in elem:
            tag = _local(child.tag)
            if tag == "r":
                out.append(self._run(child))
            elif tag == "hyperlink":
                rid = child.get(R_NS + "id") or ""
                inner = self._inline_children(child)
                url = self.links.get(rid, "")
                out.append(f"[{inner}]({url})" if url else inner)
            elif tag in {"ins", "smartTag", "sdt", "sdtContent", "fldSimple"}:
                out.append(self._inline_children(child))
        return "".join(out)

    def paragraph(self, p, *, plain: bool = False) -> str:
        text = self._inline_children(p).strip()
        if not text:
            return ""
        ppr = p.find(W + "pPr")
        style_id = ""
        is_list = False
        if ppr is not None:
            ps = ppr.find(W + "pStyle")
            if ps is not None:
                style_id = ps.get(W + "val") or ""
            is_list = ppr.find(W + "numPr") is not None
        level = self.heading_styles.get(style_id)
        if plain:
            return text
        if level:
            return f"{'#' * level} {text.replace(chr(10), ' ')}"
        if is_list:
            return f"- {text}"
        return text

    def table(self, tbl) -> str:
        rows: list[list[str]] = []
        for tr in tbl.findall(W + "tr"):
            cells: list[str] = []
            for tc in tr.findall(W + "tc"):
                parts = [self.paragraph(p, plain=True) for p in tc.findall(W + "p")]
                cell = " <br> ".join(x for x in parts if x).replace("|", "\\|")
                cells.append(cell.strip())
            if cells:
                rows.append(cells)
        rows = [r for r in rows if any(c for c in r)]
        if not rows:
            return ""
        cols = max(len(r) for r in rows)
        rows = [r + [""] * (cols - len(r)) for r in rows]
        out = ["| " + " | ".join(rows[0]) + " |",
               "| " + " | ".join(["---"] * cols) + " |"]
        out += ["| " + " | ".join(r) + " |" for r in rows[1:]]
        return "\n".join(out)

    def _walk_blocks(self, elem) -> list[str]:
        out: list[str] = []
        for child in elem:
            tag = _local(child.tag)
            if tag == "p":
                text = self.paragraph(child)
                if text:
                    out.append(text)
            elif tag == "tbl":
                text = self.table(child)
                if text:
                    out.append(text)
            elif tag in {"sdt", "sdtContent", "ins", "smartTag", "customXml"}:
                out.extend(self._walk_blocks(child))
        return out

    def read(self) -> str:
        root = ET.fromstring(self.zip.read("word/document.xml"))
        body = root.find(W + "body")
        if body is None:
            return ""
        blocks = self._walk_blocks(body)
        # 连续的无序列表项之间用单换行，其它块之间空行
        joined: list[str] = []
        for b in blocks:
            if joined and b.startswith("- ") and joined[-1].startswith("- "):
                joined[-1] += "\n" + b
            else:
                joined.append(b)
        return clean_text("\n\n".join(joined))


# ================================================================ PDF

def pdf_to_text(path: Path) -> str:
    if shutil.which("pdftotext"):
        proc = subprocess.run(
            ["pdftotext", "-layout", str(path), "-"],
            capture_output=True, timeout=120,
        )
        if proc.returncode == 0:
            return proc.stdout.decode("utf-8", errors="replace")
    try:
        from pypdf import PdfReader  # type: ignore
        reader = PdfReader(str(path))
        return "\n\f\n".join((page.extract_text() or "") for page in reader.pages)
    except Exception:
        pass
    raise RuntimeError(
        "当前环境没有 pdftotext / pypdf，无法自动读 PDF。请用文件读取工具分页读取该 PDF，"
        "按 references/input-formats.md 的 PDF 清噪规则整理成 Markdown 草稿后再排版。"
    )


def clean_pdf_text(raw: str) -> str:
    pages = [p for p in raw.split("\f")]
    page_lines = [[ln.rstrip() for ln in p.split("\n")] for p in pages]
    # 去掉重复页眉页脚与页码
    freq: dict[str, int] = {}
    for lines in page_lines:
        for ln in set(x.strip() for x in lines if x.strip()):
            freq[ln] = freq.get(ln, 0) + 1
    threshold = max(2, int(len(page_lines) * 0.6))
    repeated = {ln for ln, n in freq.items() if n >= threshold and len(ln) <= 60}
    cleaned_pages = []
    for lines in page_lines:
        kept = []
        for ln in lines:
            s = ln.strip()
            if not s:
                kept.append("")
                continue
            if s in repeated:
                continue
            if re.fullmatch(r"[-—]?\s*\d{1,4}\s*[-—]?|第\s*\d+\s*页(?:\s*/\s*共\s*\d+\s*页)?|Page\s+\d+(?:\s+of\s+\d+)?", s, re.I):
                continue
            kept.append(ln)
        cleaned_pages.append("\n".join(kept))
    return "\n\n".join(p for p in cleaned_pages if p.strip())


# ================================================================ 汇总与 CLI

def summarize(md: str) -> dict:
    return {
        "chars": len(re.sub(r"\s", "", md)),
        "h1": len(re.findall(r"^# ", md, re.M)),
        "h2": len(re.findall(r"^## ", md, re.M)),
        "h3": len(re.findall(r"^### ", md, re.M)),
        "images": len(re.findall(r"!\[[^\]]*\]\(", md)),
        "links": len(re.findall(r"(?<!!)\[[^\]]+\]\([^)]+\)", md)),
        "code": md.count("```") // 2,
    }


def convert_file(path: Path, out_path: Path) -> tuple[str, list[str]]:
    ext = path.suffix.lower()
    notes: list[str] = []
    if ext in {".md", ".markdown"}:
        return clean_text(path.read_text(encoding="utf-8")), notes
    if ext in {".txt", ".text"}:
        return plain_to_markdown(path.read_text(encoding="utf-8", errors="replace")), notes
    if ext in {".html", ".htm"}:
        raw = path.read_text(encoding="utf-8", errors="replace")
        return html_to_markdown(raw), notes
    if ext == ".docx":
        assets = out_path.parent / f"{out_path.stem}_assets"
        reader = DocxReader(path, assets, out_path.parent)
        md = reader.read()
        if reader.img_counter:
            notes.append(f"已解包 {reader.img_counter} 张图片到 {assets}")
        return md, notes
    if ext == ".doc":
        if shutil.which("textutil"):
            proc = subprocess.run(["textutil", "-convert", "txt", "-stdout", str(path)],
                                  capture_output=True, timeout=60)
            if proc.returncode == 0:
                notes.append("通过 textutil 转纯文本")
                return plain_to_markdown(proc.stdout.decode("utf-8", errors="replace")), notes
        raise RuntimeError("旧版 .doc 无法直接解析：请先在 Word/WPS 里另存为 .docx 再转换")
    if ext == ".pdf":
        text = clean_pdf_text(pdf_to_text(path))
        notes.append("PDF 为纯文本提取：标题/列表靠右侧序号特征推断，表格可能丢失，请重点检查结构")
        return plain_to_markdown(text), notes
    raise RuntimeError(f"暂不支持的文件类型: {ext}（支持 .md/.txt/.html/.docx/.doc/.pdf）")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="把稿件归一化成 Markdown 草稿")
    ap.add_argument("input", help="输入文件路径")
    ap.add_argument("-o", "--out", help="输出 Markdown 草稿（默认 ./{原文件名}.draft.md）")
    ap.add_argument("--print", dest="print_only", action="store_true", help="把结果打印到标准输出，不写文件")
    args = ap.parse_args(argv)

    src = Path(args.input).expanduser()
    if not src.is_file():
        print(f"找不到输入文件: {src}", file=sys.stderr)
        return 2
    out_path = Path(args.out).expanduser() if args.out else Path.cwd() / f"{src.stem}.draft.md"

    try:
        md, notes = convert_file(src, out_path)
    except (RuntimeError, zipfile.BadZipFile, ET.ParseError, OSError) as exc:
        print(f"转换失败: {exc}", file=sys.stderr)
        return 1

    if args.print_only:
        print(md, end="")
        return 0

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(md, encoding="utf-8")
    st = summarize(md)
    print(f"已生成草稿: {out_path}")
    print(
        f"结构概览: {st['chars']} 字 · 一级标题 {st['h1']} · 二级标题 {st['h2']} · "
        f"三级标题 {st['h3']} · 图片 {st['images']} · 链接 {st['links']} · 代码块 {st['code']}"
    )
    for note in notes:
        print(f"提示: {note}")
    if st["h1"] == 0 and st["h2"] == 0:
        print("提示: 未识别出标题结构，排版时会用正文段落 + 版式元素来组织；如需章节标题请先在草稿里补 `## 标题`。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
