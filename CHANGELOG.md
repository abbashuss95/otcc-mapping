# Changelog

## 0.2.0 - 2026-12-25

- README rewritten for first-time users: screenshots, Mermaid diagrams of how the project works and how OTCC is organized, step-by-step guides, example results and an FAQ.
- Full Arabic guide in `README.ar.md`.
- `docs/examples/`: real results (reverse lookups, Level 3 list, gaps, stats) and a blank Level 3 checklist CSV, generated and checked by CI.
- `docs/coverage.md`: charts of what is mapped.
- Arabic domain and subdomain names (`name_ar`) from the NCA Assessment and Compliance Tool, in the data, the exports and the Explorer, with Arabic search.
- Explorer: clickable example searches, clearer control IDs in Arabic, language button no longer squeezed on phones.
- `otcc reverse`: one line per control, saying whether the NCA, this project or both map it.
- Issue forms for mapping corrections, bugs and questions.
- `pip install .` (without `-e`) now works: data and schemas are installed too, and CI checks it.
- `otcc ... | head` no longer prints a broken-pipe error.
- Explorer prints cleanly (Ctrl+P or Save as PDF): 15 mm margin on every side so Arabic and English text never touches the edge, the whole list instead of the scroll window, no buttons. A test guards the print rules.

## 0.1.0 - 2026-12

- OTCC-1:2022 catalog: 4 domains, 23 subdomains, 47 main controls, 122 subcontrols, with facility levels from the NCA Assessment and Compliance Tool.
- Official mapping transcribed from the NCA OTCC Methodology and Mapping Annex (1,221 references, 8 standards), with annex issues recorded.
- Inferred mapping to IEC 62443-3-3, NIST SP 800-53 Rev. 5 (SP 800-82 Rev. 3 overlay) and NIST CSF 2.0 for all 169 controls.
- JSON Schemas, `otcc` CLI (list, show, search, map, reverse, gaps, stats, export, validate), tests and CI.
- OTCC Explorer: static bilingual search page in `site/`, an offline single-file build in `explorer/`, and a GitHub Pages workflow.
