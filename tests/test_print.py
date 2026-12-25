"""Printing the Explorer must keep text inside the page: a page margin on every side, and no scroll boxes."""

import re
from pathlib import Path

CSS = (Path(__file__).resolve().parent.parent / "site" / "style.css").read_text(encoding="utf-8")


def _print_block() -> str:
    start = CSS.index("@media print")
    depth, i = 0, CSS.index("{", start)
    for j in range(i, len(CSS)):
        depth += {"{": 1, "}": -1}.get(CSS[j], 0)
        if depth == 0:
            return CSS[i:j]
    raise AssertionError("unclosed @media print")


def test_page_has_margin_on_every_side():
    page = re.search(r"@page\s*{([^}]*)}", CSS)
    assert page, "site/style.css needs an @page rule"
    margin = re.search(r"margin\s*:\s*([^;]+);", page.group(1))
    assert margin, "@page needs a margin"
    values = margin.group(1).split()
    assert values and all(re.fullmatch(r"([1-9]\d*(\.\d+)?)(mm|cm|in|pt)", v) for v in values), (
        f"every side of the page needs a margin of at least 1 unit, got {margin.group(1)!r}"
    )


def test_print_removes_scroll_boxes_and_clipping():
    block = _print_block()
    assert re.search(r"\.list,\s*\.detail\s*{[^}]*max-height:\s*none[^}]*overflow:\s*visible", block)
    assert re.search(r"body\s*{[^}]*overflow:\s*visible", block)
    assert "overflow-wrap: anywhere" in block
