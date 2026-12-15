# AGENTS.md

Sloperator is a tree-walking interpreter for SlopLang, written in Python 3.13 and managed with `uv`.

## Project layout

| Path | Purpose |
| --- | --- |
| `sloperator.py` | CLI entrypoint: `uv run sloperator.py [--check] <file.slop>` |
| `sloperator/` | Importable package: `lexer/`, `parser/`, `evaluator/`, and `runner.py` |
| `tests/` | Pytest suite; the executable source of truth |
| `examples/` | Every `.slop` here is executed by `tests/test_examples.py` |
| `docs/spec.md` | Language specification |
| `playground/` | Optional web editor; not needed for tests |

`--check` lexes/parses without executing. Tests normally call `sloperator.runner.run_source`, which returns a `RunResult(stdout, stderr, exit_code)`, not a tuple.

## Validation

```bash
uv run pytest
uv run ruff format --check
uv run ruff check
uv run ty check
```

After any code change, run `uv run ruff format` to apply formatting. Then run all four checks before finishing. The `validate` skill runs the first three only; it does not run `ty`.

Run the comparison precedence regression tests with:

```bash
uv run pytest tests/test_comparisons.py
```

## Regression tests

Add or update a regression test whenever behavior changes:

- Bug fixes: first add a test that reproduces the bug, then fix it.
- Lexer/parser changes: cover tokens, AST shape, and precedence in `tests/test_lexer.py`, `tests/test_parser.py`, `tests/test_precedence.py`, or `tests/test_comparisons.py`.
- Runtime changes: use `run_source` and assert `stdout`, `stderr`, and `exit_code` in `tests/test_evaluator.py`.
- Diagnostic changes: update every exact-message assertion that applies (`tests/test_errors.py`, `tests/test_cli.py`, `tests/test_examples.py`).
- CLI changes: cover arguments and exit codes in `tests/test_cli.py`.
- New examples: every `examples/*.slop` must exit 0 with non-empty stdout; for an intentional failure, add its stem to `EXPECTED_ERRORS` and add an explicit error assertion in `tests/test_examples.py`.

Use real SlopLang Unicode (`“ ”`, `—`, `✨`, `✅`, `❌`) in tests, not ASCII substitutes.

## Language behavior

See [docs/spec.md](docs/spec.md) for syntax, semantics, and diagnostics. Keep it in sync with behavior changes. The spec and `parser.py` agree that `==`/`!=` bind looser than comparison operators; `tests/test_comparisons.py` covers this precedence.

## Lessons

When given a lesson ID, run it from the project root first, without submitting:

```bash
bootdev run <lesson-id>
```

If every step passes, submit the lesson with the `-s` flag:

```bash
bootdev run <lesson-id> -s
```

If any step fails, fix the code, rerun the validation commands above, then run the lesson again before submitting. Never submit a lesson that has failing steps. On later CLI lessons, `bootdev run` without an ID runs the next lesson.

## Maintaining this file

Keep this file current as the repository evolves: when behavior, commands, paths, or conventions change, check whether `AGENTS.md` is stale. If an update is needed, propose the change and ask for permission first. Never edit `AGENTS.md` without explicit user approval.
