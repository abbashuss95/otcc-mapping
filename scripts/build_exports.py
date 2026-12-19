#!/usr/bin/env python3
"""Regenerate everything under exports/ and docs/ from data/. CI fails if they are stale."""

from pathlib import Path

from otcc_mapping.data import load
from otcc_mapping.export import controls_csv, mappings_csv, to_json, to_markdown

ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    ds = load()
    files = {
        "exports/otcc.json": to_json(ds),
        "exports/otcc-controls.csv": controls_csv(ds),
        "exports/otcc-mappings.csv": mappings_csv(ds),
        "docs/official-mapping.md": to_markdown(ds, "official"),
        "docs/inferred-mapping.md": to_markdown(ds, "inferred"),
    }
    for rel, text in files.items():
        path = ROOT / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="")
        print(f"wrote {rel}")


if __name__ == "__main__":
    main()
