from sloperator.lexer import tokenize
from sloperator.parser import parse
from sloperator.parser.ast import Call, ExprStmt, Literal, Variable


def test_nested_call_is_an_argument():
    (statement,) = parse(tokenize("hallucinate(add(1, 2))✨"))
    assert isinstance(statement, ExprStmt)

    outer = statement.expression
    assert isinstance(outer, Call)
    assert isinstance(outer.callee, Variable)
    assert outer.callee.name.lexeme == "hallucinate"

    (argument,) = outer.arguments
    assert isinstance(argument, Call)
    assert isinstance(argument.callee, Variable)
    assert argument.callee.name.lexeme == "add"
    assert [type(value) for value in argument.arguments] == [Literal, Literal]
