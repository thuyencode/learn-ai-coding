# AGENTS.md

Sloperator is a tree-walking interpreter for SlopLang, written in Python 3.13 and managed with `uv`. `docs/spec.md` is the language reference; `tests/` is the executable source of truth, including exact error messages.

## Commands

```bash
uv run pytest                              # full suite
uv run pytest tests/test_parser.py -k name # single test
uv run ruff format --check                 # formatting
uv run ruff check                          # linting
uv run ty check                            # type checking
```

Run all four checks before finishing. The `validate` skill (`.agents/skills/validate/SKILL.md`) runs the first three only; it does not run `ty`.

Run a program with:

```bash
uv run sloperator.py [--check] path/to/program.slop
```

`--check` only lexes/parses; it does not execute. Exit codes: `0` success, `1` SlopLang error, `2` usage/read error.

## Source language gotchas

- `.slop` files use smart quotes (`“ ”`), em dash comments (`—`), and emoji tokens (`✨`, `✅`, `❌`). Straight quotes, `;`, `//`, and the en dash `–` are intentional lexical errors with exact messages asserted in tests.
- Use the real Unicode characters in tests and examples, not ASCII substitutes. Identifiers are ASCII `[A-Za-z_][A-Za-z0-9_]*`.
- `tests/test_examples.py` runs every `examples/*.slop` and requires exit 0 with non-empty stdout. An intentionally failing example must be listed in `EXPECTED_ERRORS` there.

## Architecture

- Flow: `sloperator.py` -> `runner.py` (`run_program`/`check_program`) -> `lexer.tokenize` -> `parser.parse` -> `evaluator.Interpreter`. Tests call `runner.run_source` instead of the CLI.
- `run_source()` returns a `RunResult` dataclass (`stdout`, `stderr`, `exit_code`), not a tuple; `stderr` includes the trailing newline. `run_program`/`check_program` catch only `SlopError`; never let Python tracebacks escape.
- `parser/ast.py` defines immutable AST dataclasses; syntax changes usually require touching tokens, parser, AST, and interpreter together.
- `ship` uses the internal `ShipSignal` exception. Scopes are `Environment` chains. Call depth is capped at 500 (`MAX_CALL_DEPTH`); `runner.py` raises Python's recursion limit to 20,000.
- Parser/spec divergence: `docs/spec.md` says equality binds looser than comparison, but `parser.py` chains `logic_and -> comparison -> equality`, the reverse. No test covers it; confirm intent before changing.
- The root `sloperator.py` script and the importable `sloperator/` package intentionally coexist; importing `sloperator` gets the package, not the CLI.

## Tooling

- Config lives in `pyproject.toml`: Python >=3.13, Ruff line length 100 with `E,F,I,UP,B`, pytest `pythonpath = ["."]` and `testpaths = ["tests"]`.
- `uv.lock` is tracked but listed in `.ignore`, so some search tools skip it. Change dependencies in `pyproject.toml`, then run `uv lock`/`uv sync`.
- `uv run playground/server.py [port]` serves the editor on port 8080. It shells out to `sloperator.py` with a 5-second timeout and appends results to gitignored `logs/runs.log`.
- Prefer the custom `run_slop` OpenCode tool (`.opencode/plugins/run-slop.ts`) to run `.slop` files; it is pre-approved. `opencode.jsonc` denies reading `.env` and asks before shell commands.
- `SLOGANS.md` is flavor text, not documentation.
