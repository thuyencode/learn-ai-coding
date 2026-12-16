---
name: create-test-program
description: Given a language feature, read docs/spec.md, write an example program in examples/, and add an exact-output test in tests/test_example_outputs.py
---

# Create Test Program

Language feature given. Do:

1. Read `docs/spec.md`. Find section for feature. Match syntax, semantics, diagnostics exact. Behavior undocumented or spec disagrees with interpreter? Report first. Write nothing.
2. Write small example in `examples/`. Name after feature, lowercase snake_case, `.slop`. First line: em-dash comment saying what it shows. Program must exit 0, stdout non-empty. Intentional failure? Add stem to `EXPECTED_ERRORS` in `tests/test_examples.py`, assert error there, not here.
3. Run `uv run sloperator.py examples/<name>.slop`. Capture exact stdout.
4. Add exact-output test in `tests/test_example_outputs.py`. File missing? Create it, match existing test style. Use `sloperator.runner.run_source`. Assert full `stdout` exact, plus `stderr == ""` and `exit_code == 0`.
5. Run `uv run ruff format`. Then run `validate` skill. Say which checks passed, which failed. Failures before fixes.
