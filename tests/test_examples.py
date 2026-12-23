"""Programs in examples/ run cleanly; error fixtures live in tests/fixtures/."""

from pathlib import Path

import pytest

from sloperator.runner import run_source

ROOT = Path(__file__).resolve().parent.parent
EXAMPLES_DIR = ROOT / "examples"
FIXTURES_DIR = Path(__file__).resolve().parent / "fixtures"
EXAMPLES = sorted(EXAMPLES_DIR.glob("*.slop"))


@pytest.mark.parametrize("path", EXAMPLES, ids=lambda p: p.stem)
def test_example_runs_cleanly(path: Path):
    result = run_source(path.read_text(encoding="utf-8"))
    assert result.stderr == ""
    assert result.exit_code == 0
    assert result.stdout != ""


def test_division_by_zero_example_reports_runtime_error():
    result = run_source((FIXTURES_DIR / "division_by_zero.slop").read_text(encoding="utf-8"))
    assert result.stdout == ""
    assert result.stderr == "SlopLang runtime error at line 2: division by zero\n"
    assert result.exit_code == 1
    assert "Traceback" not in result.stderr


def test_loadbearing_example_reports_immutable_assignment():
    result = run_source((FIXTURES_DIR / "loadbearing.slop").read_text(encoding="utf-8"))
    assert result.stdout == ""
    assert (
        result.stderr == "SlopLang runtime error at line 8: cannot assign to loadbearing 'LIMIT'\n"
    )
    assert result.exit_code == 1
