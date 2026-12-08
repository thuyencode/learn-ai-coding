import pytest

from sloperator.lexer import TokenType, tokenize
from sloperator.parser import parse
from sloperator.parser.ast import Binary, ExprStmt, Literal
from sloperator.runner import run_source


def run(source: str) -> str:
    result = run_source(source)
    assert result.stderr == "", result.stderr
    return result.stdout


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("2 + 5 * 3", "17"),
        ("2 * 5 + 3", "13"),
        ("10 - 6 / 2", "7"),
        ("(2 + 5) * 3", "21"),
    ],
)
def test_arithmetic_precedence(expression: str, expected: str):
    assert run(f"hallucinate({expression})✨") == f"{expected}\n"


def test_multiplication_binds_tighter_than_addition_in_the_ast():
    (statement,) = parse(tokenize("2 + 5 * 3✨"))
    assert isinstance(statement, ExprStmt)
    expr = statement.expression

    assert isinstance(expr, Binary) and expr.operator.type is TokenType.PLUS
    assert isinstance(expr.left, Literal) and expr.left.value == 2
    assert isinstance(expr.right, Binary) and expr.right.operator.type is TokenType.STAR
    assert isinstance(expr.right.left, Literal) and expr.right.left.value == 5
    assert isinstance(expr.right.right, Literal) and expr.right.right.value == 3
