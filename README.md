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
</p>

---

## Try it in 2 minutes (no install)

1. Download **[`explorer/otcc-explorer.html`](explorer/otcc-explorer.html)** (on that page, click the download icon).
2. Open the file in any browser: Chrome, Edge, Safari, on a laptop or a phone.
3. Type a topic such as `remote access`, or pick your facility level, and click a control.

That's it. The file works offline and sends nothing anywhere. Switch to Arabic with the button at the top.

> Once this repository is public, the same page will also be online at `https://abbashuss95.github.io/otcc-mapping/`.

## What is this, in plain words?

Saudi organizations that run industrial systems (oil and gas, power, water, manufacturing) have to follow the NCA's **Operational Technology Cybersecurity Controls (OTCC)**. Most of them also follow international standards such as **IEC 62443** or **NIST**.

The NCA publishes a table showing which international requirements match each OTCC control, but only inside a PDF. This project turns that table into a searchable tool and open data, so you can answer questions like *"we already did X for IEC 62443, which OTCC controls does that help with?"* in seconds instead of scrolling a PDF.

> [!IMPORTANT]
> **Unofficial.** This project is not affiliated with or endorsed by the NCA. Control titles here are short summaries written for search, not the official control text. The Arabic version of OTCC is the binding text. Always check the [official documents](https://nca.gov.sa/en/regulatory-documents/controls-list/otcc/) before relying on a control.

## Who is it for?

| You are | Start with | What you get |
|---|---|---|
| New to OT security | The Explorer | A guided way to learn what OTCC asks for, area by area |
| GRC, compliance or audit | The Explorer, then **Export to Excel** | A filtered control list for your facility level, with matching 62443 and NIST references |
| OT security engineer | The Explorer or the `otcc` CLI | Reverse lookups from 62443 SRs and NIST controls to OTCC |
| Tool builder | `exports/otcc.json` or the CSV files | Clean, validated data to load into a GRC platform, SIEM or script |

## Everyday questions it answers

| Question | How, in the Explorer |
|---|---|
| What does a Level 3 facility have to implement? | Facility level: **Level 3**. Then **Export to Excel** for a checklist. |
| What does OTCC say about asset inventory? | Search `inventory` |
| We follow IEC 62443. Which OTCC controls does SR 5.1 (network segmentation) relate to? | Search `SR 5.1` |
| Which OTCC controls touch NIST 800-53 CM-8? | Search `CM-8` |
| What does the NCA itself map, versus this project's own analysis? | Mapping source: **Official** or **Inferred** |
| Everything about remote access, for an audit | Search `remote access`, then **Export to Excel** |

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
| `docs/` | Generated mapping tables in Markdown ([official](docs/official-mapping.md), [inferred](docs/inferred-mapping.md)) |
| `site/` | OTCC Explorer source (HTML, CSS, JS), published by the `pages` workflow |
| `explorer/otcc-explorer.html` | The same Explorer as one offline file with the data inside (generated) |
| `otcc_mapping/` | Python package and `otcc` CLI |
| `scripts/import_annex.py` | Re-transcribes the official mapping from the annex PDF |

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
otcc reverse iec62443-3-3 "SR 5.1"       # which OTCC controls cover network segmentation?
otcc reverse nist-sp800-53r5 CM-8 --source inferred
otcc gaps iec62443-3-3 --source official # 62443-3-3 SRs the NCA annex never references (19 of 51)
otcc stats
otcc export --format csv --table mappings -o mappings.csv
otcc export --format md --source official
```

You can also use the data without the CLI: `exports/otcc.json` holds every control with its mappings, and the CSV files load straight into Excel, Power BI or a GRC import.

## Data model

```yaml
# data/otcc.yaml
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

## ملخص بالعربي

هذا المشروع يحوّل **ضوابط الأمن السيبراني للأنظمة التشغيلية (OTCC-1:2022)** الصادرة من الهيئة الوطنية للأمن السيبراني إلى أداة بحث وبيانات مفتوحة، ويربط كل ضابط بالمعايير الدولية مثل IEC 62443 وNIST.

**جرّبه بدون أي تثبيت:** نزّل ملف [`explorer/otcc-explorer.html`](explorer/otcc-explorer.html) وافتحه في أي متصفح، في الجوال أو اللابتوب. تقدر تبحث بموضوع مثل «remote access»، أو تختار مستوى منشأتك، أو تكتب رقم معيار مثل `SR 5.1` وتشوف وش يقابله في OTCC، وبعدها تصدّر النتيجة لـ Excel. وفيه زر يحوّل الواجهة للعربي.

- **الضوابط:** 4 مكونات أساسية، 23 مكون فرعي، 47 ضابط أساسي، 122 ضابط فرعي، مع مستوى المنشأة لكل ضابط.
- **الربط الرسمي:** منقول من ملحق المنهجية والمواءمة الصادر من الهيئة.
- **الربط المستنتج:** ربط إضافي بالإصدارات الحديثة (NIST 800-53 Rev.5 وCSF 2.0)، ومعلَّم بوضوح إنه مو من الهيئة.

المشروع **غير رسمي** وما له علاقة بالهيئة. عناوين الضوابط مختصرة بصياغة المشروع، والنص العربي في وثيقة الهيئة هو المرجع المعتمد.
