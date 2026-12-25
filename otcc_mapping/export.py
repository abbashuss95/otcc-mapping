"""Export the dataset to JSON, CSV and Markdown."""

from __future__ import annotations

import csv
import io
import json

from .data import FRAMEWORK_LABELS, INFERRED_FRAMEWORKS, OFFICIAL_FRAMEWORKS, Dataset


def to_json(ds: Dataset) -> str:
    out = {
        "framework": ds.framework,
        "disclaimer": "Unofficial. Titles are paraphrases, not NCA text. Inferred mappings are not NCA's.",
        "controls": [],
    }
    for c in ds.controls.values():
        out["controls"].append({
            "id": c.id, "kind": c.kind, "parent": c.parent,
            "domain_id": c.domain_id, "domain": c.domain,
            "subdomain_id": c.subdomain_id, "subdomain": c.subdomain,
            "domain_ar": c.domain_ar, "subdomain_ar": c.subdomain_ar,
            "title": c.title, "levels": c.levels,
            "mappings": [
                {"framework": m.framework, "target": m.target, "source": m.source,
                 "confidence": m.confidence, **({"note": m.note} if m.note else {})}
                for m in ds.mappings_for(c.id)
            ],
        })
    return json.dumps(out, indent=2, ensure_ascii=False) + "\n"


def controls_csv(ds: Dataset) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["otcc_id", "kind", "parent", "domain_id", "domain", "subdomain_id", "subdomain", "title", "levels",
                "domain_ar", "subdomain_ar"])
    for c in ds.controls.values():
        levels = "" if c.levels is None else ";".join(map(str, c.levels))
        w.writerow([c.id, c.kind, c.parent or "", c.domain_id, c.domain, c.subdomain_id, c.subdomain, c.title, levels,
                    c.domain_ar, c.subdomain_ar])
    return buf.getvalue()


def mappings_csv(ds: Dataset) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["otcc_id", "framework", "target", "source", "confidence", "note"])
    for m in ds.mappings:
        w.writerow([m.otcc_id, m.framework, m.target, m.source, m.confidence, m.note or ""])
    return buf.getvalue()


def to_markdown(ds: Dataset, source: str = "official") -> str:
    fws = OFFICIAL_FRAMEWORKS if source == "official" else INFERRED_FRAMEWORKS
    if source == "official":
        intro = ("References as published by the NCA in the OTCC Methodology and Mapping Annex. "
                 "Topics are paraphrases written for this project, not NCA text.")
    else:
        intro = ("**Inferred** by this project, not published by the NCA. A starting point for "
                 "analysis, not evidence of compliance. Topics are paraphrases, not NCA text.")
    lines = [f"# OTCC-1:2022 {source} mapping", "", intro, ""]
    current = None
    for c in ds.controls.values():
        if c.subdomain_id != current:
            current = c.subdomain_id
            extra = " Confidence |" if source == "inferred" else ""
            lines += ["", f"## {c.subdomain_id} {c.subdomain}", "",
                      "| OTCC | Topic | Levels | " + " | ".join(FRAMEWORK_LABELS[f] for f in fws) + " |" + extra,
                      "|---|---|---|" + "---|" * len(fws) + ("---|" if extra else "")]
        cells = [", ".join(m.target for m in ds.mappings_for(c.id, f, source)) or "-" for f in fws]
        levels = "-" if c.levels is None else ",".join(map(str, c.levels))
        row = f"| {c.id} | {c.title} | {levels} | " + " | ".join(cells) + " |"
        if source == "inferred":
            conf = next((m.confidence for m in ds.mappings_for(c.id, source="inferred")), "-")
            row += f" {conf} |"
        lines.append(row)
    return "\n".join(lines) + "\n"
