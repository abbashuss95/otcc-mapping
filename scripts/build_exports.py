#!/usr/bin/env python3
"""Regenerate exports/, docs/ and explorer/ from data/ and site/. CI fails if they are stale."""

import json
from pathlib import Path

import examples

from otcc_mapping.data import load
from otcc_mapping.export import controls_csv, mappings_csv, to_json, to_markdown

ROOT = Path(__file__).resolve().parent.parent


def offline_explorer(otcc_json: str) -> str:
    """The OTCC Explorer as one HTML file with the data inside, to open from disk with no install."""
    site = ROOT / "site"
    data = json.dumps(json.loads(otcc_json), separators=(",", ":"), ensure_ascii=False).replace("</", "<\\/")
    js = (site / "app.js").read_text(encoding="utf-8").replace(
        "async function load() {", "async function load() {\n  if (window.__DATA__) return window.__DATA__;"
    )
    html = (site / "index.html").read_text(encoding="utf-8")
    html = html.replace('<link rel="stylesheet" href="style.css">',
                        "<style>\n" + (site / "style.css").read_text(encoding="utf-8") + "</style>")
    html = html.replace('<script src="app.js"></script>',
                        "<script>window.__DATA__=" + data + ";</script>\n<script>\n" + js + "</script>")
    return html


def main() -> None:
    ds = load()
    otcc_json = to_json(ds)
    files = {
        "exports/otcc.json": otcc_json,
        "exports/otcc-controls.csv": controls_csv(ds),
        "exports/otcc-mappings.csv": mappings_csv(ds),
        "docs/official-mapping.md": to_markdown(ds, "official"),
        "docs/inferred-mapping.md": to_markdown(ds, "inferred"),
        "explorer/otcc-explorer.html": offline_explorer(otcc_json),
        **examples.files(ds),
    }
    for rel, text in files.items():
        path = ROOT / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="")
        print(f"wrote {rel}")


if __name__ == "__main__":
    main()
