<h1 align="center">otcc-mapping</h1>

<p align="center">
  <b>Saudi NCA OTCC-1:2022 as open, machine-readable data, mapped to IEC 62443 and NIST.</b><br>
  169 OT cybersecurity controls · 1,221 official cross-references · a no-install explorer for anyone
</p>

<p align="center">
  <a href="https://github.com/abbashuss95/otcc-mapping/actions/workflows/validate.yml"><img alt="validate" src="https://github.com/abbashuss95/otcc-mapping/actions/workflows/validate.yml/badge.svg"></a>
  <img alt="Python" src="https://img.shields.io/badge/python-3.10%2B-blue">
  <a href="LICENSE"><img alt="Code: MIT" src="https://img.shields.io/badge/code-MIT-green"></a>
  <a href="LICENSE-DATA"><img alt="Data: CC BY 4.0" src="https://img.shields.io/badge/data-CC%20BY%204.0-lightgrey"></a>
  <img alt="OTCC-1:2022" src="https://img.shields.io/badge/NCA-OTCC--1%3A2022-006C35">
  <img alt="No install" src="https://img.shields.io/badge/install-none-brightgreen">
</p>

<p align="center"><a href="README.ar.md"><b>اقرأ الدليل بالعربي ←</b></a></p>

<p align="center"><img src="docs/images/explorer-reverse-lookup.jpg" alt="OTCC Explorer: searching SR 5.1 lists the 17 OTCC controls it relates to, with the official NCA mapping of control 2-4-1-2 on the right" width="900"></p>

---

## Contents

- [What is this, in plain words?](#what-is-this-in-plain-words)
- [Try it in 2 minutes](#try-it-in-2-minutes-no-install)
- [Screenshots](#screenshots)
- [How it works](#how-it-works)
- [How OTCC is organized](#how-otcc-is-organized)
- [Step-by-step guides](#step-by-step-guides)
- [Example results](#example-results-no-need-to-run-anything)
- [Who is it for?](#who-is-it-for) · [Words you'll see](#words-youll-see) · [FAQ](#faq)
- [For engineers and contributors](#for-engineers-and-contributors)

## What is this, in plain words?

Saudi organizations that run industrial systems (oil and gas, power, water, manufacturing) have to follow the NCA's **Operational Technology Cybersecurity Controls (OTCC)**. Most of them also follow international standards such as **IEC 62443** or **NIST**.

The NCA publishes a table showing which international requirements match each OTCC control, but only inside a PDF. This project turns that table into a searchable tool and open data, so you can answer questions like *"we already did X for IEC 62443, which OTCC controls does that help with?"* in seconds instead of scrolling a PDF.

> [!IMPORTANT]
> **Unofficial.** This project is not affiliated with or endorsed by the NCA. Control titles here are short summaries written for search, not the official control text. The Arabic version of OTCC is the binding text. Always check the [official documents](https://nca.gov.sa/en/regulatory-documents/controls-list/otcc/) before relying on a control.

## Try it in 2 minutes (no install)

1. Open **[`explorer/otcc-explorer.html`](explorer/otcc-explorer.html)** and click the **download** icon (top right of the file view).
2. Double-click the downloaded file. It opens in your browser: Chrome, Edge, Safari or Firefox, on a laptop or a phone.
3. Click one of the **Try:** examples under the search box, or type a topic such as `remote access`.
4. Click any control in the list to see what it maps to.

The file works offline and sends nothing anywhere. Press **العربية** at the top for Arabic.

> Once this repository is public, the same page will also be online at `https://abbashuss95.github.io/otcc-mapping/`.

## Screenshots

| Arabic interface, searching by subdomain name | Level 3 facility: 77 controls to implement | On a phone |
|---|---|---|
| <img src="docs/images/explorer-arabic.jpg" alt="Explorer in Arabic, searching إدارة الأصول" width="360"> | <img src="docs/images/explorer-level-3.jpg" alt="Explorer filtered to Level 3, showing 77 controls" width="360"> | <img src="docs/images/explorer-mobile.jpg" alt="Explorer on a phone-sized screen, in Arabic" width="180"> |

All screenshots are of the real Explorer file in this repository, taken in Chrome.

## How it works

```mermaid
flowchart TB
    subgraph NCA["Published by the NCA"]
        direction LR
        A1["OTCC-1:2022<br>control document"]
        A2["Methodology and<br>Mapping Annex (PDF)"]
        A3["Assessment and<br>Compliance Tool (Excel)"]
    end
    subgraph DATA["This repository: data/"]
        direction LR
        B1["otcc.yaml<br>169 controls, levels,<br>Arabic names"]
        B2["mappings/official.yaml<br>1,221 NCA references"]
        B3["mappings/inferred.yaml<br>this project's mapping<br>to current NIST versions"]
    end
    subgraph CHECK["Checked on every change"]
        direction LR
        C1["JSON Schemas<br>+ tests + CI"]
    end
    subgraph USE["What you use"]
        direction LR
        D1["OTCC Explorer<br>one HTML file"]
        D2["Excel / CSV<br>exports"]
        D3["JSON for tools"]
        D4["otcc command line"]
    end
    NCA -- "source" --> DATA --> CHECK --> USE
```

The official mapping is copied from the NCA annex exactly, mistakes included (they are listed, not silently fixed). The inferred mapping is kept in a separate file, so you always know whose claim you are reading.

## How OTCC is organized

```mermaid
flowchart TD
    O["OTCC-1:2022"] --> D1["1 Governance"] & D2["2 Defense"] & D3["3 Resilience"] & D4["4 Third-Party"]
    D2 --> S["Subdomain 2-1<br>Asset Management<br>(23 subdomains in total)"]
    S --> M["Main control 2-1-1<br>asset management requirements<br>(47 in total)"]
    M --> SC1["Subcontrol 2-1-1-1<br>keep an asset inventory"]
    M --> SC2["Subcontrol 2-1-1-2<br>collect inventory automatically"]
    M --> SC3["... (122 subcontrols in total)"]
    SC1 -.official.-> R1["IEC 62443-3-3 SR 1.2<br>NIST 800-53 CM-8<br>NERC CIP 002-R1 ..."]
    SC1 -.inferred.-> R2["SR 7.8 · CM-8 · CSF 2.0 ID.AM"]
```

**Facility levels** decide how many controls apply. Level 1 is the most critical, and levels are cumulative:

```mermaid
flowchart LR
    L3["Level 3<br>77 controls"] -- "plus 62 more" --> L2["Level 2<br>139 controls"] -- "plus 30 more" --> L1["Level 1<br>all 169 controls"]
```

## Step-by-step guides

### 1. Build a checklist for your facility (GRC, compliance, audit)

1. Open the Explorer (see [Try it in 2 minutes](#try-it-in-2-minutes-no-install)).
2. Set **Facility level** to your level, for example **Level 3**. The count shows **77 controls**.
3. Optional: pick a **Domain** or **Subdomain** to split the work between teams.
4. Click **Export to Excel (CSV)**. Open the file in Excel. Every control comes with its matching IEC 62443 and NIST references.

Want a blank sheet with *Status*, *Evidence*, *Owner* and *Due date* columns instead? Use the ready-made [Level 3 checklist](docs/examples/level-3-checklist.csv), or the full self-assessment workbook in [otcc-assessment-kit](https://github.com/abbashuss95/otcc-assessment-kit).

### 2. "We already follow IEC 62443. What does that cover in OTCC?" (OT security engineer)

1. Type the requirement ID in the search box, for example `SR 5.1` (network segmentation).
2. The list shows every OTCC control mapped to it: **17 controls** for SR 5.1.
3. Set **Mapping source** to **Official** to see only what the NCA itself mapped, or **Inferred** for this project's analysis.
4. Click a control, then click any reference chip (such as `SR 5.2`) to jump to the next lookup.

NIST works the same way: type `CM-8`, `SC-7` or `PR.AC-5`.

### 3. Prepare for an audit on one topic

1. Search the topic: `remote`, `backup`, `inventory`, `password`, `patch`, `log`.
2. Click each control and note the references your auditor may ask about.
3. Click **Copy for Excel** and paste the list into your audit workbook.

### 4. Load the data into Excel, Power BI or a GRC tool

| File | Use it for |
|---|---|
| [`exports/otcc-controls.csv`](exports/otcc-controls.csv) | One row per control: ID, domain, subdomain (English and Arabic), title, levels |
| [`exports/otcc-mappings.csv`](exports/otcc-mappings.csv) | One row per reference: control, standard, requirement ID, official or inferred |
| [`exports/otcc.json`](exports/otcc.json) | Everything in one file, for scripts and APIs |

Join the two CSV files on `otcc_id` to build a pivot table or a coverage dashboard.

## Example results (no need to run anything)

Real output from this repository's data. More in **[docs/examples](docs/examples/README.md)** and the **[coverage page](docs/coverage.md)** with charts.

**Which OTCC controls does IEC 62443-3-3 SR 5.1 relate to?** ([full result](docs/examples/reverse-sr-5-1.md))

| OTCC control | Mapped by | Summary |
|---|---|---|
| 2-3-1-7 | NCA + inferred | Dedicate, segment and harden engineering workstations and HMIs |
| 2-4-1-1 | NCA + inferred | Segment the OT/ICS environment logically or physically from other networks |
| 2-4-1-2 | NCA + inferred | Segment zones by level and route traffic through choke points |
| 2-4-1-3 | NCA + inferred | Segment Safety Instrumented Systems from other OT/ICS networks |
| 2-4-1-9 | NCA | Route corporate-to-OT access through a hardened jump host in a DMZ |
| ... | | 17 controls in total |

**What a Level 3 facility has to implement** ([full list](docs/examples/level-3.md), [as a checklist](docs/examples/level-3-checklist.csv))

| Facility level | Controls and subcontrols |
|---|---|
| Level 1 (most critical) | 169 |
| Level 2 | 139 |
| Level 3 | 77 |

**Which standards the NCA maps OTCC to** ([coverage page](docs/coverage.md))

```mermaid
pie showData title Official NCA references by standard (1221)
    "NIST SP 800-53r4 / 800-82r2" : 228
    "NERC CIP v6" : 225
    "NIST CSF 1.1" : 185
    "IEC 62443-2-1 (draft)" : 170
    "IEC 62443-3-3" : 135
    "DOE C2M2" : 128
    "NOG 104" : 105
    "IEC 62443-3-2" : 45
```

## Who is it for?

| You are | Start with | What you get |
|---|---|---|
| New to OT security | The Explorer and [How OTCC is organized](#how-otcc-is-organized) | A guided way to learn what OTCC asks for, area by area |
| GRC, compliance or audit | [Guide 1](#1-build-a-checklist-for-your-facility-grc-compliance-audit) | A control list for your facility level, with matching 62443 and NIST references |
| OT security engineer | [Guide 2](#2-we-already-follow-iec-62443-what-does-that-cover-in-otcc-ot-security-engineer) | Reverse lookups from 62443 SRs and NIST controls to OTCC |
| Tool builder | [Guide 4](#4-load-the-data-into-excel-power-bi-or-a-grc-tool) or the CLI | Clean, validated data for a GRC platform, SIEM or script |

## Words you'll see

| Term | Meaning |
|---|---|
| **OTCC** | NCA Operational Technology Cybersecurity Controls (OTCC-1:2022). Saudi requirements for securing industrial control systems. They add to the NCA's general Essential Cybersecurity Controls (ECC). |
| **Domain / Subdomain** | How OTCC is organized: 4 domains (Governance, Defense, Resilience, Third-Party) split into 23 subdomains such as *2-1 Asset Management*. |
| **Main control / Subcontrol** | A requirement such as `2-1-1`, and the detailed points under it such as `2-1-1-1`. There are 47 main controls and 122 subcontrols. |
| **Facility level** | How critical a facility is, from **Level 1** (most critical, every control applies) to **Level 3** (fewer controls). The NCA has a method to set each facility's level. |
| **IEC 62443** | The main international standard series for industrial cybersecurity. *62443-3-3* lists system requirements as **SRs**, for example *SR 5.1 Network segmentation*. *62443-2-1* covers the security program and *62443-3-2* covers risk assessment and zones and conduits. |
| **NIST SP 800-53 / 800-82** | US security controls (for example *CM-8 System component inventory*) and the NIST guide that applies them to OT. |
| **NIST CSF** | The NIST Cybersecurity Framework: high-level outcomes such as *ID.AM Asset Management*. |
| **NERC CIP, DOE C2M2, NOG 104** | Other energy-sector frameworks that the NCA also mapped. |
| **Official mapping** | What the NCA published in its *OTCC Methodology and Mapping Annex*, copied exactly. |
| **Inferred mapping** | This project's own mapping to newer versions (IEC 62443-3-3, NIST 800-53 Rev. 5, CSF 2.0), each with a confidence of high, medium or low. Useful for analysis, not proof of compliance. |

## FAQ

**Is this official?** No. It is an independent project. The NCA's own documents are the reference, and the Arabic text is binding.

**Why are the control titles in English and short?** They are summaries written for search, not the NCA's wording. Domain and subdomain names are shown in Arabic too, taken from the NCA's Assessment and Compliance Tool.

**What is the difference between "official" and "inferred"?** Official rows are copied from the NCA annex. Inferred rows are this project's own analysis against newer NIST versions, each with a confidence rating. Use official rows when you need to cite the NCA.

**Does the Explorer send my searches anywhere?** No. It is one HTML file with the data inside. It makes no network calls.

**The level counts differ from the OTCC document. Why?** See [NCA annex errata and known gaps](#nca-annex-errata-and-known-gaps). Check the NCA's official tool before using levels for scoping.

**I found a mistake or want a mapping added.** Open an issue with the **Mapping correction** form (Issues → New issue). It asks for the control, the reference and where it comes from, so it can be fixed without back-and-forth.

**Can I use this in my company's GRC tool?** Yes. Code is MIT and the project's own data is CC BY 4.0: keep the attribution and the "unofficial" note.

## Related project

- **[otcc-assessment-kit](https://github.com/abbashuss95/otcc-assessment-kit)**: self-assess a facility against OTCC in Excel or an offline web page, with a dashboard and gap report. It uses this repository's data.

---

# For engineers and contributors

## What's inside

| Path | What it holds |
|---|---|
| `data/otcc.yaml` | All 4 domains, 23 subdomains, 47 main controls and 122 subcontrols, with the facility levels each applies to |
| `data/mappings/official.yaml` | The NCA's own mapping, transcribed from the *OTCC Methodology and Mapping Annex*: 1,221 references to 8 standards |
| `data/mappings/inferred.yaml` | This project's mapping to current versions: IEC 62443-3-3, NIST SP 800-53 Rev. 5 (as used in the SP 800-82 Rev. 3 OT overlay) and NIST CSF 2.0, with a confidence rating per control |
| `data/frameworks.yaml` | Identifier catalogs used to validate mapping targets |
| `schema/` | JSON Schemas for the catalog and mapping files |
| `exports/` | Generated `otcc.json`, `otcc-controls.csv`, `otcc-mappings.csv` |
| `docs/` | Generated mapping tables ([official](docs/official-mapping.md), [inferred](docs/inferred-mapping.md)), [example results](docs/examples/README.md), the [coverage page](docs/coverage.md) and screenshots in `docs/images/` |
| `site/` | OTCC Explorer source (HTML, CSS, JS), published by the `pages` workflow |
| `explorer/otcc-explorer.html` | The same Explorer as one offline file with the data inside (generated) |
| `otcc_mapping/` | Python package and `otcc` CLI |
| `scripts/import_annex.py` | Re-transcribes the official mapping from the annex PDF |
| `scripts/build_exports.py` | Rebuilds everything generated: exports, docs, examples and the offline Explorer |
| `.github/ISSUE_TEMPLATE/` | Forms for mapping corrections, bugs and questions |

### Official vs. inferred

Every mapping row carries a `source`:

- **`official`**: exactly what the NCA annex prints. The annex maps OTCC to IEC 62443-2-1 (draft 3 edit 8), IEC 62443-3-2:2020, IEC 62443-3-3:2013, NIST SP 800-53 Rev. 4 / SP 800-82 Rev. 2, NIST CSF 1.x, NOG 104, NERC CIP v6 and DOE C2M2.
- **`inferred`**: written by this project, because the annex predates NIST SP 800-82 Rev. 3 (2023), SP 800-53 Rev. 5 and CSF 2.0 (2024). Each control has a `confidence` of `high`, `medium` or `low`. Treat these rows as a starting point for analysis, not as evidence of compliance.

The two are kept in separate files and never merged, so you always know whose claim you are reading.

## Command-line quick start

```bash
git clone https://github.com/abbashuss95/otcc-mapping.git
cd otcc-mapping
pip install -e .

otcc validate
otcc show 2-4-1-2
```

```
2-4-1-2  Segment zones by level and route traffic through choke points
  Domain     2 Cybersecurity Defense
  Subdomain  2-4 Network Security Management
  Type       subcontrol of 2-4-1
  Levels     1

  Official mappings (NCA Mapping Annex)
    IEC 62443-2-1 (draft)                  NET 1.1, NET 1.3
    IEC 62443-3-2                          ZCR 3.2
    IEC 62443-3-3                          SR 5.1 (all), SR 5.2 (all)
    NIST CSF 1.1                           PR.AC-5, PR.PT-4
    NIST SP 800-53r4 / 800-82r2            SC-7
    ...
  Inferred mappings (not NCA)
    IEC 62443-3-3                          SR 5.1, SR 5.2
    NIST SP 800-53r5 (800-82r3 overlay)    SC-7, AC-4
    NIST CSF 2.0                           PR.IR
    confidence                             high
```

More commands:

```bash
otcc list --level 3                      # what a Level 3 facility must implement
otcc list --subdomain 2-11               # logging and monitoring controls
otcc search "remote access"
otcc reverse iec62443-3-3 "SR 5.1"       # which OTCC controls cover network segmentation? (17)
otcc reverse nist-sp800-53r5 CM-8 --source inferred
otcc gaps iec62443-3-3 --source official # 62443-3-3 SRs the NCA annex never references (19 of 51)
otcc stats
otcc export --format csv --table mappings -o mappings.csv
otcc export --format md --source official
```

You can also use the data without the CLI: `exports/otcc.json` holds every control with its mappings, and the CSV files load straight into Excel, Power BI or a GRC import.

## Data model

```yaml
# data/otcc.yaml (one subdomain, shortened)
- id: "2-1"
  name: Asset Management
  name_ar: "إدارة الأصول"        # from the NCA Assessment and Compliance Tool
  controls:
    - id: "2-1-1"
      title: "OT/ICS asset management requirements to include the following"
      levels: [1, 2, 3]
      subcontrols:
        - {id: "2-1-1-1", title: "Maintain an electronic OT/ICS asset inventory and review it periodically", levels: [1, 2, 3]}
```

```yaml
# data/mappings/inferred.yaml
"2-1-1-1": {iec62443-3-3: [SR 7.8], nist-sp800-53r5: [CM-8], nist-csf-2.0: [ID.AM], confidence: high}
```

Facility levels follow OTCC: Level 1 is the most critical, and levels are cumulative, so a Level 1 facility implements everything.

## Coverage

| | Rows | Controls covered |
|---|---|---|
| Official (NCA annex) | 1,221 | 150 of 169 (the other 19 are main controls whose requirements sit in their subcontrols) |
| Inferred | 574 | 169 of 169 |

Run `otcc stats` for the breakdown by standard.

## NCA annex errata and known gaps

Found while transcribing the annex. They are recorded in the data (`meta.annex_issues` in `official.yaml`) so nothing is silently "fixed".

- **Reversed column headers.** In the English annex the standards headers run in the opposite order to the data (an artefact of the bilingual layout): the column labelled "DOE C2M2" holds IEC 62443-2-1 identifiers, the one labelled "62443-2-1" holds DOE C2M2 identifiers, and so on. Columns here are assigned by identifier format (`ORG`/`CM` = 62443-2-1, `ZCR` = 62443-3-2, `SR` = 62443-3-3, `ISBR` = NOG 104, `003-R1` = NERC CIP, `CPM`/`RM` = C2M2). See `scripts/import_annex.py`.
- **One shifted row.** For 2-11-1-4 the annex prints every value one column to the left. It is shifted back and listed under `meta.annex_issues`.
- **Eleven references in the wrong column or with typos** (for example `ISBR 6` under NIST SP 800-53, `R.AC-1` for `PR.AC-1`). They are kept as printed and listed under `meta.annex_issues` in `official.yaml`.
- **Level counts.** Levels come from the *Control Level* column of the NCA's OTCC Assessment and Compliance Tool. That gives 169 / 139 / 77 controls and subcontrols for Levels 1 / 2 / 3, while the OTCC document states 151 / 117 / 56. The difference may come from how the document counts main controls; check the official tool before using levels for scoping.
- **Old target versions in the official mapping.** The annex cites IEC 62443-2-1 as a committee draft (the final edition was published in 2024 with different clause numbering) and NIST SP 800-53 Rev. 4. The inferred mapping covers the current NIST versions; IEC 62443-2-1:2024 and 62443-3-2 are not yet in the inferred set.
- **No ECC cross-reference yet.** Many OTCC controls apply "in addition to" an ECC-1:2018 control. That link is not modelled yet.

## Rebuilding the official mapping

```bash
pip install -e ".[import]"
# download the annex PDF from nca.gov.sa first
python scripts/import_annex.py annex.pdf --check     # list cells that don't fit their column
python scripts/import_annex.py annex.pdf > data/mappings/official.yaml
python scripts/build_exports.py    # also rebuilds explorer/otcc-explorer.html
```

To work on the Explorer, serve the repository and open `http://localhost:8000/site/`:

```bash
python -m http.server 8000
```

The source PDFs are not committed. They are published by the NCA as *Document Classification: Public, TLP:WHITE*; download them from the official page.

## Use cases

- **Gap assessments:** filter by facility level and export a checklist per subdomain.
- **Multi-framework programs:** show how an existing IEC 62443 or NIST SP 800-82 program already covers OTCC, and where it doesn't (`otcc gaps`).
- **Monitoring and detection:** tag OT detections and sensor coverage with OTCC IDs, for example everything under 2-11 and 2-3-1-11 to 2-3-1-13.
- **GRC import:** load `exports/otcc-mappings.csv` into your platform's framework library.

## Contributing

Corrections are welcome, especially from people who work with OTCC every day. See [CONTRIBUTING.md](CONTRIBUTING.md). Every change to `official.yaml` must point to the page of the annex it comes from; every change to `inferred.yaml` needs a short reason.

## Author

Maintained by **Abbas Alhamed**, OT cybersecurity engineer (Saudi Arabia).

## License

- Code: [MIT](LICENSE)
- Data written for this project (titles, inferred mappings, schemas): [CC BY 4.0](LICENSE-DATA)
- OTCC, its annex and control identifiers belong to the National Cybersecurity Authority. IEC 62443 and NIST identifiers belong to their publishers. Only identifiers are reproduced here; buy or download the standards for their text.

---

---

## بالعربي

هذا المشروع يحوّل **ضوابط الأمن السيبراني للأنظمة التشغيلية (OTCC-1:2022)** إلى أداة بحث وبيانات مفتوحة، ويربط كل ضابط بالمعايير الدولية مثل IEC 62443 وNIST. المشروع **غير رسمي** وما له علاقة بالهيئة الوطنية للأمن السيبراني.

**الدليل الكامل بالعربي، بالخطوات والصور:** [README.ar.md](README.ar.md)
