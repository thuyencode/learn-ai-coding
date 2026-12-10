"""Programs in examples/ either run cleanly or demonstrate a documented error."""

from pathlib import Path

import pytest

from sloperator.runner import run_source

EXAMPLES_DIR = Path(__file__).resolve().parent.parent / "examples"
# These examples intentionally end in an error, so they are checked separately below.
EXPECTED_ERRORS = {"division_by_zero", "loadbearing"}
EXAMPLES = sorted(p for p in EXAMPLES_DIR.glob("*.slop") if p.stem not in EXPECTED_ERRORS)


@pytest.mark.parametrize("path", EXAMPLES, ids=lambda p: p.stem)
def test_example_runs_cleanly(path: Path):
    result = run_source(path.read_text(encoding="utf-8"))
    assert result.stderr == ""
    assert result.exit_code == 0
    assert result.stdout != ""


def test_division_by_zero_example_reports_runtime_error():
    result = run_source((EXAMPLES_DIR / "division_by_zero.slop").read_text(encoding="utf-8"))
    assert result.stdout == ""
    assert result.stderr == "SlopLang runtime error at line 2: division by zero\n"
    assert result.exit_code == 1
    assert "Traceback" not in result.stderr


def test_loadbearing_example_reports_immutable_assignment():
    result = run_source((EXAMPLES_DIR / "loadbearing.slop").read_text(encoding="utf-8"))
    assert result.stdout == ""
    assert (
        result.stderr == "SlopLang runtime error at line 8: cannot assign to loadbearing 'LIMIT'\n"
    )
    assert result.exit_code == 1
