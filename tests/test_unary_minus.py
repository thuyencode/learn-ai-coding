import pytest

from sloperator.runner import run_source


@pytest.mark.parametrize("literal", ["✅", "❌"])
def test_unary_minus_rejects_boolean(literal: str):
    result = run_source(f"hallucinate(-{literal})✨")

    assert result.exit_code == 1
    assert result.stdout == ""
    assert result.stderr == (
        "SlopLang runtime error at line 1: operand of unary '-' must be a number, got boolean\n"
    )


def test_unary_minus_accepts_number():
    result = run_source("hallucinate(-1)✨")

    assert result.exit_code == 0
    assert result.stderr == ""
    assert result.stdout == "-1\n"
