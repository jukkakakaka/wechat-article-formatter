#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""资产体检：把组件库、风格规范包、风格样张和成品示例都过一遍校验器。

用法:
    python3 scripts/lint_assets.py [技能根目录] [--strict]

检查范围:
  - references/styles/*.html     按完整正文片段校验
  - examples/*.html              按预览成品校验（只看 #article-content 内容层）
  - references/**/*.md 里的 ```html 代码块   按组件片段校验

退出码: 0 全部通过；1 有 ERROR（--strict 下有 WARN 也算失败）。
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_article import audit_html  # noqa: E402

HTML_FENCE_RE = re.compile(r"```html\s*\n(.*?)```", re.S)


def collect_targets(root: Path) -> list[tuple[str, str, bool]]:
    """返回 [(展示名, HTML 文本, 是否片段模式)]"""
    targets: list[tuple[str, str, bool]] = []
    for path in sorted((root / "references" / "styles").glob("*.html")):
        targets.append((str(path.relative_to(root)), path.read_text(encoding="utf-8"), False))
    for path in sorted((root / "examples").glob("*.html")):
        targets.append((str(path.relative_to(root)), path.read_text(encoding="utf-8"), False))
    for path in sorted((root / "references").rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        blocks = HTML_FENCE_RE.findall(text)
        for idx, block in enumerate(blocks, 1):
            targets.append((f"{path.relative_to(root)}#html{idx}", block, True))
    return targets


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="组件库 / 风格包 / 示例资产体检")
    ap.add_argument("root", nargs="?", default=str(Path(__file__).resolve().parent.parent))
    ap.add_argument("--strict", action="store_true", help="有 WARN 也算失败")
    args = ap.parse_args(argv)

    root = Path(args.root).resolve()
    targets = collect_targets(root)
    if not targets:
        print("没有找到可检查的资产文件")
        return 1

    total_err = total_warn = clean = 0
    print(f"资产体检: {len(targets)} 个检查对象（{root}）\n")
    for name, html, fragment in targets:
        report = audit_html(html, fragment=fragment, allow_empty=fragment)
        if not report.issues:
            clean += 1
            continue
        errs, warns = report.errors, report.warnings
        total_err += len(errs)
        total_warn += len(warns)
        print(f"── {name} ──")
        for issue in sorted(report.issues, key=lambda i: (i.line, i.level)):
            where = f"第 {issue.line} 行: " if issue.line else ""
            print(f"  [{issue.level}] {where}{issue.message}")

    print(
        f"\n汇总: {clean}/{len(targets)} 个对象完全干净 · ERROR {total_err} · WARN {total_warn}"
    )
    if total_err:
        print("未通过：请先修复 ERROR。")
        return 1
    if args.strict and total_warn:
        print("未通过（--strict）：请把 WARN 也清零。")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
