# Parser Rules

`parser.py` turns the token list from `lexer.scanner` into the immutable AST in `ast.py`. `parse(tokens)` returns a `Program` (a list of top-level statements) and raises `SlopSyntaxError` on the first problem.

## Grammar Methods

Each precedence level is a single method that parses its operand and then loops on the operators it owns:

- `expression` -> `logic_or` -> `logic_and` -> `equality` -> `comparison`
- `comparison` -> `term` -> `factor` -> `unary` -> `call` -> `primary`

Do not split a level into a separate `*_tail` helper; keep the `while self.match(...)` loop inside the level's method so the grammar stays one method per rule.

- `top_level` dispatches `clanker` declarations; everything else goes through `declaration`.
- `declaration` handles `slop` / `loadbearing`, then falls back to `statement`.
- `statement` handles `vibe`, `ralph`, `ship`, blocks, assignments (`IDENTIFIER EQUAL` or `IDENTIFIER PLUS_EQUAL`), and expression statements.
- `block` parses `{ declaration* }`; `terminator` requires `✨` after declarations, assignments, `ship`, and expression statements.
- `unary` handles prefix `-` and `!`; `call` parses repeated `(...)` argument lists; `primary` handles literals, names, and parenthesized expressions.

## Error Tokens

Errors are raised through `expect(type, message)` / `error(token, message)`, which format as `SlopLang syntax error at line N: <message>, found '<lexeme>'` (or `..., but reached end of file` for `EOF`). Keep messages exact; tests assert them.

- `✨` (`SPARKLES`): missing terminators report `expected ✨ after <what>`.
- `{` / `}` (`LEFT_BRACE` / `RIGHT_BRACE`): missing blocks and unclosed blocks have distinct messages.
- `(` / `)` (`LEFT_PAREN` / `RIGHT_PAREN`): call and grouping errors.
- `=`, `+=`, `==`, `!=`, `+`, `-`, `*`, `/`, `<`, `<=`, `>`, `>=`, `&&`, `||`: operator tokens consumed by the matching level or assignment statement.
- `EOF` is never consumed; `advance` stops on it and `at_end` checks it.
- `clanker` inside a block, `ship` outside a function, and duplicate parameter names are rejected explicitly.

Behavior is covered by `tests/test_parser.py`, `tests/test_precedence.py`, `tests/test_comparisons.py`, and `tests/test_compound_assignment_parser.py`.
