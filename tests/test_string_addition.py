import pytest

from sloperator.runner import run_source


@pytest.mark.parametrize(
    ("left", "right", "expected"),
    [
        ("“”", "“slop”", "slop"),
        ("“slop”", "“”", "slop"),
        ("“café”", "“✨”", "café✨"),
    ],
)
def test_string_addition(left: str, right: str, expected: str):
    result = run_source(f"hallucinate({left} + {right})✨")

    assert result.stdout == f"{expected}\n"
    assert result.stderr == ""
    assert result.exit_code == 0
