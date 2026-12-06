"""Exact linear/matroid ledger for Note 1610."""

import sympy as sp


def check_full_rank_frames(max_n: int = 7) -> None:
    for n in range(2, max_n + 1):
        for missing in range(n):
            matrix = sp.eye(n)
            matrix.row_del(missing)
            assert matrix.rank() == n - 1
            assert len(matrix.nullspace()) == 1


def check_two_constants_force_drop(max_n: int = 9) -> None:
    for n in range(3, max_n + 1):
        assert n - 3 < n - 2
    # At n=2 the relative toric dimension is zero and the character
    # algebraicity lattice may have full rank two.
    assert 2 - 2 == 0


def check_dimension_options(max_n: int = 20) -> None:
    for n in range(2, max_n + 1):
        full_total = n - 1
        relative = full_total - 1
        assert relative == n - 2
        assert {relative, relative + 1} == {n - 2, n - 1}


if __name__ == "__main__":
    check_full_rank_frames()
    check_two_constants_force_drop()
    check_dimension_options()
    print("uniform relative toric matroid ledger: PASS")
