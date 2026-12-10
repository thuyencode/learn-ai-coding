"""Every program in examples/ must run without errors."""

from pathlib import Path

import pytest

from sloperator.runner import run_source

EXAMPLES_DIR = Path(__file__).resolve().parent.parent / "examples"
# loadbearing.slop intentionally ends in a runtime error, so it is checked separately.
EXAMPLES = sorted(p for p in EXAMPLES_DIR.glob("*.slop") if p.stem != "loadbearing")


@pytest.mark.parametrize("path", EXAMPLES, ids=lambda p: p.stem)
def test_example_runs_cleanly(path: Path):
    result = run_source(path.read_text(encoding="utf-8"))
    assert result.stderr == ""
    assert result.exit_code == 0
    assert result.stdout != ""


def test_loadbearing_example_reports_immutable_assignment():
    result = run_source((EXAMPLES_DIR / "loadbearing.slop").read_text(encoding="utf-8"))
    assert result.stdout == ""
    assert (
        result.stderr == "SlopLang runtime error at line 8: cannot assign to loadbearing 'LIMIT'\n"
    )
    assert result.exit_code == 1
