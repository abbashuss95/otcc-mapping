"""Structural and referential checks for the dataset."""

from __future__ import annotations

import json
import re
from pathlib import Path

import jsonschema

from .data import OFFICIAL_FRAMEWORKS, Dataset

SCHEMA_DIR = Path(__file__).resolve().parent.parent / "schema"


def _schema(name: str) -> dict:
    return json.loads((SCHEMA_DIR / name).read_text(encoding="utf-8"))


def validate(ds: Dataset) -> list[str]:
    """Return a list of human-readable problems. An empty list means valid."""
    errors: list[str] = []

    # 1. JSON Schema
    for err in jsonschema.Draft202012Validator(_schema("catalog.schema.json")).iter_errors(ds.raw_catalog):
        errors.append(f"otcc.yaml: {'/'.join(map(str, err.path))}: {err.message}")
    ms_validator = jsonschema.Draft202012Validator(_schema("mappings.schema.json"))
    for name, ms in ds.raw_mapping_sets.items():
        for err in ms_validator.iter_errors(ms):
            errors.append(f"mappings/{name}: {'/'.join(map(str, err.path))}: {err.message}")
    if errors:
        return errors

    # 2. IDs are unique and nested correctly
    seen: set[str] = set()
    for d in ds.raw_catalog["domains"]:
        for s in d["subdomains"]:
            if not s["id"].startswith(d["id"] + "-"):
                errors.append(f"subdomain {s['id']} is not under domain {d['id']}")
            for c in s["controls"]:
                ids = [c["id"]] + [x["id"] for x in c.get("subcontrols", [])]
                for cid in ids:
                    if cid in seen:
                        errors.append(f"duplicate control id {cid}")
                    seen.add(cid)
                if not c["id"].startswith(s["id"] + "-"):
                    errors.append(f"control {c['id']} is not under subdomain {s['id']}")
                for x in c.get("subcontrols", []):
                    if not x["id"].startswith(c["id"] + "-"):
                        errors.append(f"subcontrol {x['id']} is not under control {c['id']}")

    # 3. Totals match what the NCA document states
    stated = ds.framework["stated_totals"]
    actual = {
        "domains": len(ds.raw_catalog["domains"]),
        "subdomains": sum(len(d["subdomains"]) for d in ds.raw_catalog["domains"]),
        "main_controls": sum(1 for c in ds.controls.values() if c.kind == "main"),
        "subcontrols": sum(1 for c in ds.controls.values() if c.kind == "sub"),
    }
    for key, value in actual.items():
        if stated.get(key) != value:
            errors.append(f"count mismatch for {key}: document states {stated.get(key)}, dataset has {value}")

    # 4. Mapping rows point at real OTCC controls and valid target IDs
    for m in ds.mappings:
        if m.otcc_id not in ds.controls:
            errors.append(f"{m.source} mapping references unknown OTCC control {m.otcc_id}")
        if m.source == "official" and m.framework not in OFFICIAL_FRAMEWORKS:
            errors.append(f"{m.otcc_id}: official mapping uses unknown framework '{m.framework}'")
        cat = ds.catalogs.get(m.framework)
        if m.source == "inferred":
            if cat is None:
                errors.append(f"{m.otcc_id}: unknown target framework '{m.framework}'")
                continue
            if not re.match(cat["id_pattern"], m.target):
                errors.append(f"{m.otcc_id}: '{m.target}' is not a valid {m.framework} id")
            items = cat.get("items")
            if items and m.target not in items:
                errors.append(f"{m.otcc_id}: '{m.target}' is not in the {m.framework} catalog")
            families = cat.get("families")
            if families and m.target.split("-")[0] not in families:
                errors.append(f"{m.otcc_id}: unknown control family in '{m.target}'")

    # 5. Levels are cumulative: a control required at level N is required at every level below N
    for c in ds.controls.values():
        if c.levels is not None and c.levels != list(range(1, max(c.levels) + 1)):
            errors.append(f"{c.id}: levels {c.levels} are not cumulative from Level 1")
        parent = ds.controls[c.parent] if c.parent else None
        if parent and c.levels and parent.levels and max(c.levels) > max(parent.levels):
            errors.append(f"{c.id}: applies to more levels than its main control {c.parent}")
    return errors
