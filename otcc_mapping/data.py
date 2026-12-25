"""Load the catalog and mapping sets from the data directory."""

from __future__ import annotations

import os
import sys
from dataclasses import dataclass, field
from pathlib import Path

import yaml


def _installed(name: str) -> Path:
    """data/ or schema/: next to the package in a clone, or under share/ after `pip install .`."""
    here = Path(__file__).resolve().parent.parent / name
    if here.is_dir():
        return here
    return Path(sys.prefix) / "share" / "otcc-mapping" / name


DEFAULT_DATA_DIR = _installed("data")

FRAMEWORK_LABELS = {
    # official (NCA Mapping Annex)
    "iec62443-2-1": "IEC 62443-2-1 (draft)",
    "iec62443-3-2": "IEC 62443-3-2",
    "iec62443-3-3": "IEC 62443-3-3",
    "nist-sp800-53r4": "NIST SP 800-53r4 / 800-82r2",
    "nist-csf-1.1": "NIST CSF 1.1",
    "nog-104": "NOG 104",
    "nerc-cip-v6": "NERC CIP v6",
    "doe-c2m2": "DOE C2M2",
    # inferred (this project)
    "nist-sp800-53r5": "NIST SP 800-53r5 (800-82r3 overlay)",
    "nist-csf-2.0": "NIST CSF 2.0",
}

OFFICIAL_FRAMEWORKS = ["iec62443-2-1", "iec62443-3-2", "iec62443-3-3", "nist-sp800-53r4",
                       "nist-csf-1.1", "nog-104", "nerc-cip-v6", "doe-c2m2"]
INFERRED_FRAMEWORKS = ["iec62443-3-3", "nist-sp800-53r5", "nist-csf-2.0"]


def data_dir(path: str | os.PathLike | None = None) -> Path:
    if path:
        return Path(path)
    env = os.environ.get("OTCC_DATA")
    return Path(env) if env else DEFAULT_DATA_DIR


@dataclass
class Control:
    id: str
    title: str
    kind: str  # "main" or "sub"
    domain_id: str
    domain: str
    subdomain_id: str
    subdomain: str
    parent: str | None
    levels: list[int] | None
    note: str | None = None
    domain_ar: str = ""
    subdomain_ar: str = ""
    children: list[str] = field(default_factory=list)


@dataclass
class Mapping:
    otcc_id: str
    framework: str
    target: str
    source: str  # "official" or "inferred"
    confidence: str
    note: str | None = None


@dataclass
class Dataset:
    framework: dict
    controls: dict[str, Control]
    mappings: list[Mapping]
    catalogs: dict
    raw_catalog: dict
    raw_mapping_sets: dict[str, dict]

    def mappings_for(self, otcc_id: str, framework: str | None = None,
                     source: str | None = None) -> list[Mapping]:
        return [m for m in self.mappings
                if m.otcc_id == otcc_id
                and (framework is None or m.framework == framework)
                and (source is None or m.source == source)]

    def reverse(self, framework: str, target: str) -> list[Mapping]:
        t = target.strip().lower()
        # "SR 5.1" also matches "SR 5.1 (all)" and "SR 5.1 RE(1)"; "CM-8" matches "CM-8 (2)".
        return [m for m in self.mappings
                if m.framework == framework
                and (m.target.lower() == t or m.target.lower().startswith(t + " ")
                     or m.target.lower().startswith(t + "("))]


def _load_yaml(path: Path) -> dict:
    with path.open(encoding="utf-8") as fh:
        return yaml.safe_load(fh) or {}


def flatten_catalog(catalog: dict) -> dict[str, Control]:
    controls: dict[str, Control] = {}
    for d in catalog["domains"]:
        for s in d["subdomains"]:
            for c in s["controls"]:
                main = Control(
                    id=c["id"], title=c["title"], kind="main",
                    domain_id=d["id"], domain=d["name"],
                    subdomain_id=s["id"], subdomain=s["name"],
                    parent=None, levels=c.get("levels"), note=c.get("note"),
                    domain_ar=d.get("name_ar", ""), subdomain_ar=s.get("name_ar", ""),
                )
                controls[main.id] = main
                for sc in c.get("subcontrols", []):
                    sub = Control(
                        id=sc["id"], title=sc["title"], kind="sub",
                        domain_id=d["id"], domain=d["name"],
                        subdomain_id=s["id"], subdomain=s["name"],
                        parent=main.id, levels=sc.get("levels"), note=sc.get("note"),
                        domain_ar=d.get("name_ar", ""), subdomain_ar=s.get("name_ar", ""),
                    )
                    controls[sub.id] = sub
                    main.children.append(sub.id)
    return controls


def flatten_mappings(mapping_set: dict) -> list[Mapping]:
    source = mapping_set["meta"]["source"]
    rows: list[Mapping] = []
    for otcc_id, entry in (mapping_set.get("mappings") or {}).items():
        confidence = entry.get("confidence", "official" if source == "official" else "")
        note = entry.get("note")
        for key, targets in entry.items():
            if key in ("confidence", "note"):
                continue
            for target in targets:
                rows.append(Mapping(otcc_id, key, target, source, confidence, note))
    return rows


def load(path: str | os.PathLike | None = None) -> Dataset:
    root = data_dir(path)
    catalog = _load_yaml(root / "otcc.yaml")
    catalogs = _load_yaml(root / "frameworks.yaml").get("frameworks", {})
    sets: dict[str, dict] = {}
    mappings: list[Mapping] = []
    for file in sorted((root / "mappings").glob("*.yaml")):
        ms = _load_yaml(file)
        sets[file.name] = ms
        mappings.extend(flatten_mappings(ms))
    return Dataset(
        framework=catalog["framework"],
        controls=flatten_catalog(catalog),
        mappings=mappings,
        catalogs=catalogs,
        raw_catalog=catalog,
        raw_mapping_sets=sets,
    )
