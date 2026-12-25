import csv
import io
import json

from otcc_mapping.cli import main


def run(capsys, *args):
    code = main(list(args))
    out = capsys.readouterr().out
    return code, out


def test_validate(capsys):
    code, out = run(capsys, "validate")
    assert code == 0 and out.startswith("OK")


def test_show(capsys):
    code, out = run(capsys, "show", "2-4-1-2")
    assert code == 0
    assert "Official mappings" in out and "Inferred mappings" in out


def test_show_unknown(capsys):
    assert main(["show", "9-9-9"]) == 1


def test_list_by_level(capsys):
    code, out = run(capsys, "list", "--level", "3", "--domain", "2")
    assert code == 0
    assert "2-1-1-1" in out


def test_search(capsys):
    code, out = run(capsys, "search", "inventory")
    assert code == 0 and "2-1-1-1" in out


def test_export_json(capsys):
    _, out = run(capsys, "export", "--format", "json")
    data = json.loads(out)
    assert len(data["controls"]) == 169


def test_export_csv(capsys):
    _, out = run(capsys, "export", "--format", "csv")
    rows = list(csv.DictReader(io.StringIO(out)))
    assert {"official", "inferred"} == {r["source"] for r in rows}


def test_export_markdown(capsys):
    _, out = run(capsys, "export", "--format", "md", "--source", "inferred")
    assert "| 2-1-1-1 |" in out and "Inferred" in out


def test_reverse(capsys):
    code, out = run(capsys, "reverse", "nist-sp800-53r5", "CM-8")
    assert code == 0 and "2-1-1-1" in out


def test_reverse_one_line_per_control(capsys):
    code, out = run(capsys, "reverse", "iec62443-3-3", "SR 5.1")
    lines = [ln for ln in out.splitlines() if ln.strip()]
    ids = [ln.split()[0] for ln in lines]
    assert code == 0 and len(ids) == len(set(ids)) == 17
    assert any(ln.startswith("2-4-1-2") and "official+inferred" in ln for ln in lines)
