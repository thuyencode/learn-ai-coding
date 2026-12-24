from sloperator.runner import run_source


def run(source: str) -> str:
    result = run_source(source)
    assert result.stderr == "", result.stderr
    assert result.exit_code == 0
    return result.stdout


def fails(source: str) -> str:
    result = run_source(source)
    assert result.exit_code == 1
    return result.stderr.rstrip("\n")


def test_compound_assignment_adds_numbers():
    source = """slop n = 2✨
n += 3 * 4✨
hallucinate(n)✨"""
    assert run(source) == "14\n"


def test_compound_assignment_concatenates_strings():
    source = """slop word = “slop”✨
word += “!”✨
hallucinate(word)✨"""
    assert run(source) == "slop!\n"


def test_compound_assignment_updates_nearest_binding():
    source = """slop score = 1✨
{
    slop score = 2✨
    {
        score += 3✨
    }
    hallucinate(score)✨
}
hallucinate(score)✨"""
    assert run(source) == "5\n1\n"


def test_compound_assignment_rejects_undefined_name():
    assert (
        fails("missing += 1✨") == "SlopLang runtime error at line 1: undefined variable 'missing'"
    )


def test_compound_assignment_rejects_immutable_bindings():
    assert (
        fails("loadbearing LIMIT = 10✨\nLIMIT += 1✨")
        == "SlopLang runtime error at line 2: cannot assign to loadbearing 'LIMIT'"
    )
    assert (
        fails("clanker f() { }\nf += 1✨")
        == "SlopLang runtime error at line 2: cannot assign to immutable binding 'f'"
    )


def test_compound_assignment_rejects_incompatible_types():
    assert fails("slop n = 1✨\nn += “x”✨") == (
        "SlopLang runtime error at line 2: operands of '+=' must both be numbers or both be "
        "strings, got number and string"
    )
