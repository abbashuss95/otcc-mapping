import pytest

from otcc_mapping.data import OFFICIAL_FRAMEWORKS, load
from otcc_mapping.validate import validate


@pytest.fixture(scope="module")
def ds():
    return load()


def test_dataset_is_valid(ds):
    assert validate(ds) == []


def test_counts_match_the_nca_document(ds):
    kinds = [c.kind for c in ds.controls.values()]
    assert kinds.count("main") == 47
    assert kinds.count("sub") == 122
    assert len({c.subdomain_id for c in ds.controls.values()}) == 23
    assert len({c.domain_id for c in ds.controls.values()}) == 4


def test_subcontrols_point_to_their_main_control(ds):
    c = ds.controls["2-1-1-1"]
    assert c.kind == "sub" and c.parent == "2-1-1"
    assert "2-1-1-1" in ds.controls["2-1-1"].children


def test_every_control_has_levels(ds):
    assert all(c.levels for c in ds.controls.values())
    assert ds.controls["1-1-1"].levels == [1, 2, 3]


def test_every_control_has_an_inferred_mapping(ds):
    covered = {m.otcc_id for m in ds.mappings if m.source == "inferred"}
    assert covered == set(ds.controls)


def test_official_mapping_uses_only_annex_frameworks(ds):
    official = [m for m in ds.mappings if m.source == "official"]
    assert official, "official mappings are missing"
    assert {m.framework for m in official} <= set(OFFICIAL_FRAMEWORKS)
    assert all(m.confidence == "official" for m in official)


def test_known_official_row(ds):
    # 1-1-1 as printed in the NCA Mapping Annex
    rows = {(m.framework, m.target) for m in ds.mappings_for("1-1-1", source="official")}
    assert ("iec62443-3-2", "ZCR 6.1") in rows
    assert ("nist-sp800-53r4", "PL-2") in rows
    assert ("nog-104", "ISBR 8") in rows


def test_reverse_lookup_matches_suffixed_targets(ds):
    hits = {m.otcc_id for m in ds.reverse("iec62443-3-3", "SR 5.1")}
    assert "2-4-1-1" in hits


def test_validator_catches_a_bad_target(ds):
    from dataclasses import replace
    bad = replace(ds.mappings[0], otcc_id="9-9-9", source="inferred",
                  framework="iec62443-3-3", target="SR 9.9")
    ds2 = replace(ds, mappings=ds.mappings + [bad])
    problems = validate(ds2)
    assert any("unknown OTCC control 9-9-9" in p for p in problems)
    assert any("SR 9.9" in p for p in problems)
