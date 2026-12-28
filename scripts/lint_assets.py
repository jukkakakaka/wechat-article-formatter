#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""资产体检：把组件库、风格规范包、风格样张和成品示例都过一遍校验器。

用法:
    python3 scripts/lint_assets.py [技能根目录] [--strict]

检查范围:
  - references/styles/*.html     按完整正文片段校验
  - examples/*.html              按预览成品校验（只看 #article-content 内容层）
  - references/**/*.md 里的 ```html 代码块   按组件片段校验
  - references/styles/*.md       额外检查“风格包完备度”：必备章节是否齐全、10 类展开组件（A–J）是否齐、展开的 html 块 ≥ 12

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


REQUIRED_SECTIONS = [
    "## 令牌", "## 行内标记", "## 标志组件", "## 丰富组件（展开即用）",
    "## 完整文章骨架", "## 文章类型 → 配方", "## Markdown → 排版映射",
]
REQUIRED_COMPONENTS = [
    "### A. 封面标题卡", "### B. 目录卡", "### C. 金句 / 引用卡", "### D. 要点 / 小贴士卡",
    "### E. 编号步骤卡", "### F. 装饰分割线", "### G. 文末签名卡",
    "### H. 章节标题·进阶版", "### I. 高亮子标题", "### J. 文末互动三联卡",
]


def check_style_pack_completeness(root: Path) -> list[str]:
    problems: list[str] = []
    for path in sorted((root / "references" / "styles").glob("*.md")):
        text = path.read_text(encoding="utf-8")
        name = path.relative_to(root)
        for sec in REQUIRED_SECTIONS:
            if sec not in text:
                problems.append(f"{name}: 缺少章节「{sec}」")
        for comp in REQUIRED_COMPONENTS:
            if comp not in text:
                problems.append(f"{name}: 缺少展开组件「{comp}」")
        if len(HTML_FENCE_RE.findall(text)) < 12:
            problems.append(f"{name}: 展开的 html 组件不足 12 个（当前 {len(HTML_FENCE_RE.findall(text))} 个）")
    return problems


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

    total_err = 0
    total_warn = 0
    clean = 0
    print(f"资产体检: {len(targets)} 个检查对象（{root}）\n")
    for name, html, fragment in targets:
        report = audit_html(html, fragment=fragment, allow_empty=fragment)
        if not report.errors and not report.warnings:
            clean += 1
            for note in report.notes:
                print(f"  [NOTE] {name}: {note.message}")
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

    pack_problems = check_style_pack_completeness(root)
    if pack_problems:
        print(f"\n风格包完备度检查：{len(pack_problems)} 个问题")
        for problem in pack_problems:
            print(f"  [ERROR] {problem}")
        total_err += len(pack_problems)
    else:
        print("风格包完备度检查：10 套风格 × 10 类展开组件（A–J）+ 必备章节 全部齐备")

    if total_err:
        print("未通过：请先修复 ERROR。")
        return 1
    if args.strict and total_warn:
        print("未通过（--strict）：请把 WARN 也清零。")
        return 1
    print("通过：资产全部合规且风格包齐备。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
