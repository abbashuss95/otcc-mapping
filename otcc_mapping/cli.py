"""Command-line interface: `otcc <command>` or `python -m otcc_mapping <command>`."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import Counter

from . import __version__
from .data import FRAMEWORK_LABELS, Dataset, load
from .export import controls_csv, mappings_csv, to_json, to_markdown
from .validate import validate


def _controls(ds: Dataset, args) -> list:
    out = []
    for c in ds.controls.values():
        if getattr(args, "domain", None) and c.domain_id != args.domain:
            continue
        if getattr(args, "subdomain", None) and c.subdomain_id != args.subdomain:
            continue
        if getattr(args, "kind", None) and c.kind != args.kind:
            continue
        if getattr(args, "level", None) and (c.levels is None or args.level not in c.levels):
            continue
        out.append(c)
    return out


def _print_rows(controls) -> None:
    for c in controls:
        indent = "  " if c.kind == "sub" else ""
        levels = "L" + ",".join(map(str, c.levels)) if c.levels else "L?"
        print(f"{indent}{c.id:<10} {levels:<8} {c.title}")


def cmd_list(ds, args):
    rows = _controls(ds, args)
    if args.json:
        print(json.dumps([c.__dict__ for c in rows], indent=2, ensure_ascii=False))
    else:
        _print_rows(rows)
        print(f"\n{len(rows)} controls", file=sys.stderr)
    return 0


def cmd_show(ds, args):
    c = ds.controls.get(args.id)
    if not c:
        print(f"Unknown OTCC control: {args.id}", file=sys.stderr)
        return 1
    print(f"{c.id}  {c.title}")
    print(f"  Domain     {c.domain_id} {c.domain}")
    print(f"  Subdomain  {c.subdomain_id} {c.subdomain}")
    print(f"  Type       {'main control' if c.kind == 'main' else 'subcontrol of ' + c.parent}")
    print(f"  Levels     {', '.join(map(str, c.levels)) if c.levels else 'unknown'}")
    if c.children:
        print(f"  Subcontrols {', '.join(c.children)}")
    for source in ("official", "inferred"):
        ms = ds.mappings_for(c.id, source=source)
        if not ms:
            continue
        label = " (NCA Mapping Annex)" if source == "official" else " (not NCA)"
        print(f"\n  {source.capitalize()} mappings{label}")
        by_fw: dict[str, list[str]] = {}
        for m in ms:
            by_fw.setdefault(m.framework, []).append(m.target)
        for fw, targets in by_fw.items():
            print(f"    {FRAMEWORK_LABELS.get(fw, fw):<38} {', '.join(targets)}")
        if source == "inferred":
            print(f"    {'confidence':<38} {ms[0].confidence}")
            if ms[0].note:
                print(f"    {'note':<38} {ms[0].note}")
    print(f"\n  Official text: {ds.framework['official_source']}")
    return 0


def cmd_search(ds, args):
    q = args.query.lower()
    rows = [c for c in _controls(ds, args)
            if q in c.title.lower() or q in c.subdomain.lower() or q == c.id]
    _print_rows(rows)
    print(f"\n{len(rows)} matches", file=sys.stderr)
    return 0 if rows else 1


def cmd_map(ds, args):
    ids = [args.id] + (ds.controls[args.id].children if args.id in ds.controls and args.with_subcontrols else [])
    found = False
    for cid in ids:
        for m in ds.mappings_for(cid, args.framework, args.source):
            found = True
            print(f"{m.otcc_id}\t{m.source}\t{m.framework}\t{m.target}")
    return 0 if found else 1


def cmd_reverse(ds, args):
    rows = ds.reverse(args.framework, args.target)
    if args.source:
        rows = [m for m in rows if m.source == args.source]
    # One line per OTCC control, in catalog order, saying which source maps it.
    sources: dict[str, set[str]] = {}
    for m in rows:
        sources.setdefault(m.otcc_id, set()).add(m.source)
    order = [cid for cid in ds.controls if cid in sources]
    for cid in order:
        src = "+".join(s for s in ("official", "inferred") if s in sources[cid])
        print(f"{cid:<10} {src:<18} {ds.controls[cid].title}")
    n_off = sum(1 for cid in order if "official" in sources[cid])
    n_inf = sum(1 for cid in order if "inferred" in sources[cid])
    label = FRAMEWORK_LABELS.get(args.framework, args.framework)
    print(f"\n{len(order)} OTCC controls map to {label} {args.target} "
          f"({n_off} in the NCA mapping, {n_inf} in the inferred mapping)", file=sys.stderr)
    return 0 if rows else 1


def cmd_export(ds, args):
    if args.format == "json":
        text = to_json(ds)
    elif args.format == "csv":
        text = controls_csv(ds) if args.table == "controls" else mappings_csv(ds)
    else:
        text = to_markdown(ds, args.source or "official")
    if args.output:
        with open(args.output, "w", encoding="utf-8", newline="") as fh:
            fh.write(text)
    else:
        sys.stdout.write(text)
    return 0


def cmd_validate(ds, args):
    errors = validate(ds)
    for e in errors:
        print(f"ERROR {e}")
    if errors:
        print(f"\n{len(errors)} problems", file=sys.stderr)
        return 1
    print(f"OK: {len(ds.controls)} controls, {len(ds.mappings)} mapping rows")
    return 0


def cmd_stats(ds, args):
    kinds = Counter(c.kind for c in ds.controls.values())
    print(f"Controls: {kinds['main']} main, {kinds['sub']} subcontrols")
    for level in (1, 2, 3):
        n = sum(1 for c in ds.controls.values() if c.levels and level in c.levels)
        print(f"  Level {level}: {n} controls and subcontrols")
    for source in ("official", "inferred"):
        rows = [m for m in ds.mappings if m.source == source]
        covered = len({m.otcc_id for m in rows})
        print(f"\n{source.capitalize()} mappings: {len(rows)} rows covering {covered} controls")
        for fw, n in Counter(m.framework for m in rows).most_common():
            print(f"  {FRAMEWORK_LABELS.get(fw, fw):<38} {n}")
    return 0


def cmd_gaps(ds, args):
    cat = ds.catalogs.get(args.framework, {})
    items = cat.get("items") or {}
    rows = [m for m in ds.mappings if m.framework == args.framework
            and (args.source is None or m.source == args.source)]
    # "SR 5.1 (all)" and "SR 2.2 RE(1)" count as coverage of "SR 5.1" and "SR 2.2".
    used = {re.split(r" ?\(| RE", m.target)[0].strip() for m in rows}
    unmapped_otcc = [c.id for c in ds.controls.values()
                     if not any(m.otcc_id == c.id for m in rows) and not c.children]
    if items:
        missing = [k for k in items if k not in used]
        print(f"{args.framework} items with no OTCC control mapped ({len(missing)}):")
        for k in missing:
            print(f"  {k:<8} {items[k]}")
    print(f"\nOTCC controls with no {args.framework} mapping ({len(unmapped_otcc)}):")
    print("  " + ", ".join(unmapped_otcc))
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="otcc", description="Query the NCA OTCC-1:2022 controls and their mappings (unofficial)."
    )
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    p.add_argument("--data", help="path to the data directory (default: the repository's data/, or $OTCC_DATA)")
    sub = p.add_subparsers(dest="command", required=True)
    sources = ["official", "inferred"]
    frameworks = sorted(FRAMEWORK_LABELS)

    def filters(sp):
        sp.add_argument("--domain", choices=["1", "2", "3", "4"])
        sp.add_argument("--subdomain", help="e.g. 2-4")
        sp.add_argument("--kind", choices=["main", "sub"])
        sp.add_argument("--level", type=int, choices=[1, 2, 3], help="only controls required at this facility level")

    sp = sub.add_parser("list", help="list controls")
    filters(sp)
    sp.add_argument("--json", action="store_true")
    sp.set_defaults(func=cmd_list)

    sp = sub.add_parser("show", help="show one control with its mappings")
    sp.add_argument("id")
    sp.set_defaults(func=cmd_show)

    sp = sub.add_parser("search", help="search control topics")
    filters(sp)
    sp.add_argument("query")
    sp.set_defaults(func=cmd_search)

    sp = sub.add_parser("map", help="print mapping rows for a control")
    sp.add_argument("id")
    sp.add_argument("--framework", choices=frameworks)
    sp.add_argument("--source", choices=sources)
    sp.add_argument("--with-subcontrols", action="store_true")
    sp.set_defaults(func=cmd_map)

    sp = sub.add_parser("reverse", help="find OTCC controls that map to a framework item")
    sp.add_argument("framework", choices=frameworks)
    sp.add_argument("target", help='e.g. "SR 5.1" or CM-8')
    sp.add_argument("--source", choices=sources)
    sp.set_defaults(func=cmd_reverse)

    sp = sub.add_parser("export", help="export to json, csv or markdown")
    sp.add_argument("--format", choices=["json", "csv", "md"], default="json")
    sp.add_argument("--table", choices=["controls", "mappings"], default="mappings", help="for csv")
    sp.add_argument("--source", choices=sources, help="for md")
    sp.add_argument("-o", "--output")
    sp.set_defaults(func=cmd_export)

    sp = sub.add_parser("validate", help="check the data against the schemas and cross-references")
    sp.set_defaults(func=cmd_validate)

    sp = sub.add_parser("stats", help="summary counts")
    sp.set_defaults(func=cmd_stats)

    sp = sub.add_parser("gaps", help="coverage gaps for one target framework")
    sp.add_argument("framework", choices=frameworks)
    sp.add_argument("--source", choices=sources)
    sp.set_defaults(func=cmd_gaps)
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    ds = load(args.data)
    try:
        return args.func(ds, args)
    except BrokenPipeError:  # output piped to `head` and closed early: stop quietly
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
        return 0
