#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把正文片段装配进预览外壳，生成带「网页/手机切换 + 复制到公众号」按钮的成品 HTML。

用法:
    python3 scripts/build_preview.py 正文片段.html --title "文章标题" --style "暗夜极客" [-o 输出.html]

正文片段只放 #article-content 里面那一段（以 <section> 或 <table> 开头），
不要带 <!DOCTYPE>/<html>/<head>/<body>。生成后会自动跑一遍 check_article.py 的检查。
"""

from __future__ import annotations

import argparse
import html as html_lib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "references" / "template.html"
START_MARK = "<!--ARTICLE_CONTENT_START-->"
END_MARK = "<!--ARTICLE_CONTENT_END-->"
DOC_TAG_RE = re.compile(r"<\s*(!doctype|html|head|body)\b", re.I)

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_article import audit_html, summarize  # noqa: E402


def safe_filename(title: str) -> str:
    name = re.sub(r'[\\/:*?"<>|\r\n\t]', "", title).strip()
    name = re.sub(r"\s+", "_", name)
    name = name.strip("._") or "未命名文章"
    return name[:80]


def build(content: str, title: str, style_name: str) -> str:
    content = content.strip()
    if not content:
        raise ValueError("正文片段为空")
    hit = DOC_TAG_RE.search(content)
    if hit:
        raise ValueError(
            f"传入的是完整 HTML 文档（出现 <{hit.group(1)}>），这里只接收正文片段"
        )

    tpl = TEMPLATE.read_text(encoding="utf-8")
    for mark in (START_MARK, END_MARK):
        if mark not in tpl:
            raise ValueError(f"模板缺少标记 {mark}")
    tpl = tpl.replace("{{TITLE}}", html_lib.escape(title))
    tpl = tpl.replace("{{STYLE_NAME}}", html_lib.escape(style_name))

    left, rest = tpl.split(START_MARK, 1)
    _, right = rest.split(END_MARK, 1)
    return f"{left}{START_MARK}\n{content}\n{END_MARK}{right}"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="把正文片段套进微信预览外壳")
    ap.add_argument("content", help="正文片段文件路径；传 - 表示从标准输入读取")
    ap.add_argument("--title", help="文章标题（默认取正文文件名）")
    ap.add_argument("--style", default="自定义风格", help="风格名，显示在工具栏左侧")
    ap.add_argument("-o", "--out", help="输出文件路径（默认 ./{标题}.html）")
    ap.add_argument("--no-check", action="store_true", help="生成后不跑自检")
    ap.add_argument("--allow-warnings", action="store_true", help="有 WARN 时也返回 0（默认要求 0 ERROR 0 WARN）")
    args = ap.parse_args(argv)

    try:
        if args.content == "-":
            content = sys.stdin.read()
            default_title = "未命名文章"
        else:
            src = Path(args.content)
            content = src.read_text(encoding="utf-8")
            default_title = src.stem
    except OSError as exc:
        print(f"读取失败: {exc}", file=sys.stderr)
        return 2

    title = args.title or default_title
    out_path = Path(args.out) if args.out else Path.cwd() / f"{safe_filename(title)}.html"

    try:
        page = build(content, title, args.style)
    except ValueError as exc:
        print(f"构建失败: {exc}", file=sys.stderr)
        return 1

    out_path.write_text(page, encoding="utf-8")
    print(f"已生成: {out_path}")

    if not args.no_check:
        print("自检:")
        report = audit_html(page)
        code = summarize(report, strict=not args.allow_warnings)
        if code != 0:
            print("提示: 文件已写出，但自检未通过，请修复正文片段后重新构建。")
        return code
    return 0


if __name__ == "__main__":
    sys.exit(main())
