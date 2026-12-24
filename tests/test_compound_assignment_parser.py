import pytest

from sloperator.errors import SlopSyntaxError
from sloperator.lexer import TokenType, tokenize
from sloperator.parser import parse
from sloperator.parser.ast import Assign, Binary, ExprStmt, Literal


def parse_source(source: str):
    return parse(tokenize(source))


def test_plus_equal_is_a_single_token():
    assert [token.type for token in tokenize("n += 1")] == [
        TokenType.IDENTIFIER,
        TokenType.PLUS_EQUAL,
        TokenType.NUMBER,
        TokenType.EOF,
    ]


def test_plus_is_still_a_single_character_token():
    assert [token.type for token in tokenize("1 + 2")] == [
        TokenType.NUMBER,
        TokenType.PLUS,
        TokenType.NUMBER,
        TokenType.EOF,
    ]


def test_compound_assignment_parses_as_assign_statement():
    (statement,) = parse_source("n += 3 * 4✨")
    assert isinstance(statement, Assign)
    assert statement.name.lexeme == "n"
    assert statement.operator.type is TokenType.PLUS_EQUAL
    assert isinstance(statement.value, Binary)
    assert statement.value.operator.type is TokenType.STAR


def test_compound_assignment_rhs_is_a_full_expression():
    (statement,) = parse_source("n += 1 + 2✨")
    assert isinstance(statement, Assign)
    assert isinstance(statement.value, Binary)


def test_compound_assignment_requires_an_expression():
    with pytest.raises(SlopSyntaxError, match=r"expected an expression, found '✨'"):
        parse_source("n += ✨")


def test_compound_assignment_is_not_an_expression():
    with pytest.raises(SlopSyntaxError, match=r"expected '\)' after arguments, found '\+='"):
        parse_source("hallucinate(n += 1)✨")


def test_plain_assignment_still_parses_with_equal_operator():
    (statement,) = parse_source("n = 2✨")
    assert isinstance(statement, Assign)
    assert statement.operator.type is TokenType.EQUAL


def test_compound_assignment_can_be_followed_by_statement():
    statements = parse_source("n += 1✨\nhallucinate(n)✨")
    assert isinstance(statements[0], Assign)
    assert isinstance(statements[1], ExprStmt)
    assert isinstance(statements[0].value, Literal)
