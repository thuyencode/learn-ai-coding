from sloperator.runner import run_source


def test_ralph_false_condition_does_not_run_body():
    source = """ralph ❌ {
    hallucinate(“never”)✨
}"""
    result = run_source(source)

    assert result.stdout == ""
    assert result.stderr == ""
    assert result.exit_code == 0
