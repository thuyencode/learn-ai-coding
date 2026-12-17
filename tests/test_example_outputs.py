"""Examples print exactly what docs/spec.md documents."""

from pathlib import Path

from sloperator.runner import run_source

EXAMPLES_DIR = Path(__file__).resolve().parent.parent / "examples"


def test_equality_example_prints_comparison_results():
    result = run_source((EXAMPLES_DIR / "equality.slop").read_text(encoding="utf-8"))
    assert result.stdout == "✅\n❌\n❌\n"
    assert result.stderr == ""
    assert result.exit_code == 0


def test_short_circuit_example_skips_division_by_zero():
    result = run_source((EXAMPLES_DIR / "short-circuit.slop").read_text(encoding="utf-8"))
    assert result.stdout == "❌\n✅\n"
    assert result.stderr == ""
    assert result.exit_code == 0
