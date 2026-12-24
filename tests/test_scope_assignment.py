from sloperator.runner import run_source


def test_assignment_updates_nearest_binding_in_nested_blocks():
    source = """slop score = 1✨
{
    slop score = 2✨
    {
        score = 3✨
    }
    hallucinate(score)✨
}
hallucinate(score)✨"""
    result = run_source(source)
    assert result.stdout == "3\n1\n"
    assert result.stderr == ""
    assert result.exit_code == 0


def test_nested_block_assignment_preserves_outer_binding():
    result = run_source(
        "slop n = 10✨ { slop n = 20✨ { n = 30✨ } hallucinate(n)✨ } hallucinate(n)✨"
    )
    assert result.stdout == "30\n10\n"
    assert result.stderr == ""
    assert result.exit_code == 0
