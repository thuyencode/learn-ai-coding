import pytest

from sloperator.lexer import TokenType, tokenize
from sloperator.parser import parse
from sloperator.parser.ast import Binary, ExprStmt, Unary
from sloperator.runner import run_source


def test_unary_not_negates_booleans():
    result = run_source("hallucinate(!✅, !❌, !!✅)✨")

    assert result.exit_code == 0
    assert result.stderr == ""
    assert result.stdout == "❌ ✅ ✅\n"


def test_unary_not_applies_to_a_grouped_expression():
    result = run_source("hallucinate(!(1 == 2))✨")

    assert result.exit_code == 0
    assert result.stderr == ""
    assert result.stdout == "✅\n"


def test_unary_not_binds_tighter_than_equality():
    (statement,) = parse(tokenize("!❌ == ✅✨"))
    assert isinstance(statement, ExprStmt)
    expr = statement.expression

    assert isinstance(expr, Binary) and expr.operator.type is TokenType.EQUAL_EQUAL
    assert isinstance(expr.left, Unary) and expr.left.operator.type is TokenType.BANG


@pytest.mark.parametrize(
    ("operand", "type_name"),
    [
        ("1", "number"),
        ("“hi”", "string"),
        ("nothing()", "nil"),
    ],
)
def test_unary_not_rejects_non_booleans(operand: str, type_name: str):
    result = run_source(f"clanker nothing() {{ }}\nhallucinate(!{operand})✨")

    assert result.exit_code == 1
    assert result.stdout == ""
    assert result.stderr == (
        f"SlopLang runtime error at line 2: operand of unary '!' must be a boolean, "
        f"got {type_name}\n"
    )
