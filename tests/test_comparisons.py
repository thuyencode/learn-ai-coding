import pytest

from sloperator.lexer import TokenType, tokenize
from sloperator.parser import parse
from sloperator.parser.ast import Binary, ExprStmt, Literal
from sloperator.runner import run_source


def run(source: str) -> str:
    result = run_source(source)
    assert result.stderr == "", result.stderr
    assert result.exit_code == 0
    return result.stdout


def only_expression(source: str):
    (statement,) = parse(tokenize(source))
    assert isinstance(statement, ExprStmt)
    return statement.expression


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("1 < 2 == ✅", "✅"),
        ("1 < 2 == ❌", "❌"),
        ("1 == 1 < 2", "❌"),
        ("✅ == 2 > 1", "✅"),
        ("1 < 2 != ❌", "✅"),
    ],
)
def test_equality_binds_looser_than_comparison(expression: str, expected: str):
    assert run(f"hallucinate({expression})✨") == f"{expected}\n"


def test_equality_operands_are_comparison_nodes_in_the_ast():
    expr = only_expression("1 < 2 == ✅✨")
    assert isinstance(expr, Binary) and expr.operator.type is TokenType.EQUAL_EQUAL
    assert isinstance(expr.left, Binary) and expr.left.operator.type is TokenType.LESS
    assert isinstance(expr.right, Literal) and expr.right.value is True


def test_comparison_operands_are_term_nodes_in_the_ast():
    expr = only_expression("✅ == 1 < 2✨")
    assert isinstance(expr, Binary) and expr.operator.type is TokenType.EQUAL_EQUAL
    assert isinstance(expr.left, Literal) and expr.left.value is True
    assert isinstance(expr.right, Binary) and expr.right.operator.type is TokenType.LESS
