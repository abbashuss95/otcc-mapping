#!/usr/bin/env python3
"""Transcribe the mapping tables of the NCA "OTCC Methodology and Mapping Annex".

Usage (needs `pip install pdfplumber`):
    python scripts/import_annex.py <annex.pdf> --check
    python scripts/import_annex.py <annex.pdf> > data/mappings/official.yaml

How it works
------------
Each subdomain table has eight standards columns. pdfplumber reads the table
cells from the ruling lines in the PDF. In the English PDF the header
labels run in the opposite order to the data (an artefact of the bilingual
layout): the column labelled "DOE C2M2" holds IEC 62443-2-1 identifiers (ORG,
CM, ...), the one labelled "62443-2-1" holds DOE C2M2 identifiers (CPM, RM, ...),
and so on. COLUMN_ORDER below therefore lists the standards in the order their
identifiers actually appear, left to right, and the --check option reports any
cell whose identifier format does not fit its column.

The output must be reviewed against the PDF. The script only reformats what the
annex prints; it does not correct the annex.
"""

from __future__ import annotations

import argparse
import json
import re
import sys

# Left-to-right order of the identifier formats found in the data columns.
COLUMN_ORDER = [
    "iec62443-2-1",      # ORG 1.1, CM 1.2, AVAIL 1.2 ... (IEC 62443-2-1 draft 3 edit 8)
    "iec62443-3-2",      # ZCR 6.1 (IEC 62443-3-2:2020)
    "iec62443-3-3",      # SR 7.6 (IEC 62443-3-3:2013)
    "nist-csf-1.1",      # ID.GV-1 (NIST CSF; version not stated, IDs are CSF 1.x)
    "nist-sp800-53r4",   # PL-2, SA-11 (2) (NIST SP 800-53 rev4 / SP 800-82 rev2)
    "nog-104",           # ISBR 8 (Norwegian Oil and Gas guideline 104)
    "nerc-cip-v6",       # 003-R1 (NERC CIP version 6)
    "doe-c2m2",          # CPM-1, RM-3e (DOE C2M2)
]

FORMAT_CHECKS = {
    "iec62443-2-1": r"^[A-Z]{2,5} \d+(\.\d+)?( ?\((all|ALL)\))?$|^[A-Z]{2,5} \((all|ALL)\)$|^\d+(\.\d+){2,}$",
    "iec62443-3-2": r"^ZCR \d+(\.\d+)?$",
    "iec62443-3-3": r"^SR \d+(\.\d+)?( ?RE ?\(?\d+\)?)?( \(all\))?$",
    "nist-csf-1.1": r"^[A-Z]{2}\.[A-Z]{2}([-.]\d+| ?\((all|All)\))$",
    "nist-sp800-53r4": r"^[A-Z]{2}-\d+( ?\(\d+\))*( \(all\))?\*?$|^[A-Z]{2} \(all\)$|^[A-Z]{2}\*$",
    "nog-104": r"^ISBR \d+$",
    "nerc-cip-v6": r"^\d{3}-R\d+$",
    "doe-c2m2": r"^[A-Z]{2,4}-\d[a-z]?( ?\(all\))?$",
}

ROW_ID = re.compile(r"^[1-4]-\d{1,2}-\d{1,2}(?:-\d{1,2})?$")
NEW_ITEM = re.compile(
    r"\s+(?=(?:[A-Z]{2,5}[ .-]?\d|[A-Z]{2}\.[A-Z]{2}|\d{3}-R\d|\d+\.\d+\.\d))"
)


def clean(cell: str | None) -> list[str]:
    """Split one table cell into references, fixing only line-wrap artefacts."""
    if not cell:
        return []
    text = re.sub(r"\s+", " ", cell).strip()
    text = re.sub(r"([A-Z]{2,4})- (\d)", r"\1-\2", text)          # "MA- 1" -> "MA-1"
    text = re.sub(r"\bSR(\d)", r"SR \1", text)                      # "SR7.4" -> "SR 7.4"
    text = re.sub(r"[()]([A-Z]{2}-\d+) \((\d+)$", r"\1 (\2)", text)  # "(CP-7 (4" -> "CP-7 (4)" (RTL artefact)
    text = re.sub(r"[()]([A-Z]{2}-\d+) \((\d+),", r"\1 (\2),", text)
    out: list[str] = []
    for part in text.split(","):
        part = part.strip(" -")
        if not part:
            continue
        # Items the annex printed without a comma between them.
        out.extend(p.strip(" -") for p in NEW_ITEM.split(part) if p.strip(" -"))
    # Shorthand such as "ZCR 2.1, 3.1, 4.1" or "SR 4.1, 4.2": a bare number
    # takes the prefix of the item before it.
    for i in range(1, len(out)):
        m = re.match(r"^([A-Z]{2,5}) \d", out[i - 1])
        if m and re.fullmatch(r"\d+\.\d+", out[i]):
            out[i] = f"{m.group(1)} {out[i]}"
    return out


# Rows where the annex printed every value one column to the left of where its
# identifier format belongs. Shifted back, and listed under meta.annex_issues.
SHIFTED_LEFT = {"2-11-1-4"}


def apply_corrections(rows: dict[str, dict[str, list[str]]]) -> list[dict]:
    notes = []
    for cid in SHIFTED_LEFT:
        if cid in rows:
            vals = [rows[cid][fw] for fw in COLUMN_ORDER]
            if not vals[0] and not vals[-1]:
                shifted = [[]] + vals[:-1]
                rows[cid] = dict(zip(COLUMN_ORDER, shifted, strict=True))
                notes.append({"otcc": cid, "issue": "all values printed one column to the left; "
                              "shifted back by identifier format"})
    return notes


def find_issues(rows: dict[str, dict[str, list[str]]]) -> list[dict]:
    issues = []
    for cid, cols in rows.items():
        for fw, refs in cols.items():
            for ref in refs:
                if not re.match(FORMAT_CHECKS[fw], ref):
                    issues.append({"otcc": cid, "framework": fw, "value": ref,
                                   "issue": "identifier format does not fit this column; kept as printed"})
    return issues


def parse(pdf_path: str) -> dict[str, dict[str, list[str]]]:
    import pdfplumber  # only needed for importing

    rows: dict[str, dict[str, list[str]]] = {}
    last: str | None = None
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            for table in page.extract_tables():
                for row in table:
                    if len(row) != 9:
                        continue
                    first = (row[0] or "").strip()
                    cells = row[1:]
                    if ROW_ID.match(first):
                        rows[first] = {fw: clean(c) for fw, c in zip(COLUMN_ORDER, cells, strict=True)}
                        last = first
                    elif not first and last and not any("DOE C2M2" in (c or "") for c in cells):
                        # Row continued from the previous page.
                        if any((c or "").strip() for c in cells) and "Standards" not in (row[1] or ""):
                            for fw, c in zip(COLUMN_ORDER, cells, strict=True):
                                rows[last][fw].extend(clean(c))
                    elif first:
                        last = None if not ROW_ID.match(first) else last
    return rows


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("pdf", help="the English annex PDF downloaded from nca.gov.sa")
    ap.add_argument("--check", action="store_true", help="report cells that do not fit their column's format")
    args = ap.parse_args()
    rows = parse(args.pdf)
    for cols in rows.values():  # drop references the annex repeats within one cell
        for fw in cols:
            cols[fw] = list(dict.fromkeys(cols[fw]))
    corrections = apply_corrections(rows)
    issues = find_issues(rows)

    if args.check:
        for i in issues:
            print(f"{i['otcc']}\t{i['framework']}\t{i['value']!r}")
        print(f"# {len(rows)} rows, {len(issues)} cells outside the expected format, "
              f"{len(corrections)} rows corrected", file=sys.stderr)
        return 0

    out = [
        "# OFFICIAL mappings transcribed from the NCA \"OTCC Methodology and Mapping Annex\"",
        "# (OTCCMM-1:2022, classification Public, sharing indicator TLP:WHITE).",
        "#",
        "# Generated by scripts/import_annex.py, then reviewed by hand. References are kept",
        "# exactly as the annex prints them, including any errors in the annex itself.",
        "# Column labels in the English PDF run opposite to the data; see the script docstring.",
        "",
        "meta:",
        "  source: official",
        "  document: \"OTCC Methodology and Mapping Annex (OTCCMM-1:2022)\"",
        "  publisher: National Cybersecurity Authority (NCA)",
        "  official_source: https://nca.gov.sa/en/regulatory-documents/controls-list/otcc/",
        "  relationship: as_published",
        "  status: complete",
        "  target_versions:",
        "    iec62443-2-1: \"ISA/IEC 62443-2-1 Draft 3, Edit 8 (CDV)\"",
        "    iec62443-3-2: \"ISA/IEC 62443-3-2:2020\"",
        "    iec62443-3-3: \"ISA/IEC 62443-3-3:2013\"",
        "    nist-csf-1.1: \"NIST Cybersecurity Framework (version not stated; identifiers are CSF 1.x)\"",
        "    nist-sp800-53r4: \"NIST SP 800-53 rev4 / SP 800-82 rev2\"",
        "    nog-104: \"Norwegian Oil and Gas Association guideline 104\"",
        "    nerc-cip-v6: \"NERC CIP version 6\"",
        "    doe-c2m2: \"DOE C2M2 (version not stated)\"",
        "  annex_issues:",
    ]
    for item in corrections + issues:
        parts = ", ".join(f"{k}: {json.dumps(v)}" for k, v in item.items())
        out.append(f"    - {{{parts}}}")
    out += ["", "mappings:"]
    for cid, cols in rows.items():
        if not any(cols.values()):
            continue
        out.append(f"  \"{cid}\":")
        out.append("    confidence: official")
        for fw in COLUMN_ORDER:
            refs = ", ".join('"' + r.replace('"', "'") + '"' for r in cols[fw])
            out.append(f"    {fw}: [{refs}]")
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
