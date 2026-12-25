# Contributing

Thanks for helping make OTCC easier to work with. The most useful contributions are corrections from people who apply OTCC in real facilities.

## Ground rules

1. **Keep official and inferred apart.** `data/mappings/official.yaml` only holds what the NCA annex prints. Opinions, improvements and newer standards go in `data/mappings/inferred.yaml`.
2. **Cite your source.** A change to `official.yaml` names the annex page. A change to `inferred.yaml` gives a one-line reason in the pull request, and sets `confidence` honestly.
3. **No official control text.** Titles are short paraphrases in your own words (under 140 characters). Link to the NCA document instead of copying it.
4. **No confidential material.** Nothing from an employer, client, audit or assessment: no asset names, IP addresses, findings or internal documents.

## Workflow

```bash
pip install -e ".[dev]"
# edit files under data/
otcc validate
pytest -q
ruff check .
python scripts/build_exports.py   # regenerate exports/, docs/ (examples, coverage) and explorer/, and commit them
```

CI runs the same steps and fails if `exports/`, `docs/` or `explorer/` are out of date.

Screenshots in `docs/images/` are taken by hand from `explorer/otcc-explorer.html`; retake them when the Explorer looks different.

## Reporting an issue

Use **Issues → New issue** and pick a form: **Mapping correction** (control ID, what is wrong, and the source), **Bug report**, or **Question**. Arabic or English are both fine.
