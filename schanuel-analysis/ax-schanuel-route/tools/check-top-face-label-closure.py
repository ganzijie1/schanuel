"""Audit label closure and the row-image warning in Note 1107."""

from argparse import ArgumentParser

import sympy as sp


def audit(s: int) -> tuple[int, int]:
    B = s * s + 3 * s + 1
    J = B + s
    D = 2 * s + 1
    R = 2 * (s + 1) ** 2

    old = {
        (q, d)
        for q in range(B)
        for d in range(R)
    } | {
        (q, d)
        for q in range(B, J)
        for d in range(2, R)
    }

    defects = {(q + 1, d + 1) for q, d in old if (q + 1, d + 1) not in old}
    relevant = {(q, d) for q, d in defects if d < R and q <= J}
    expected = {(B, 1)} | {(J, d) for d in range(3, R)}
    assert relevant == expected

    # After the boundary projection and current deficit cutoff, only the
    # current top face remains.
    projected = {(q, d) for q, d in relevant if d >= 2 and d <= D}
    assert projected == {(J, d) for d in range(3, D + 1)}

    # The projected (1+x)^2 spill is fed by exactly the last two old slices.
    for k in range(3, D + 1):
        assert (J - 1, k - 1) in old
        if k >= 4:
            assert (J - 2, k - 2) in old

    top_dimension = D - 2
    triangular_top_labels = s
    return top_dimension, triangular_top_labels


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--max-s", type=int, default=8)
    args = parser.parse_args()

    for s in range(1, args.max_s + 1):
        top, triangle = audit(s)
        if s >= 2:
            assert top > triangle

    P = sp.Matrix([[1, 0, 0]])
    T = sp.Matrix([[0, 1, 1]])
    S = sp.Matrix([[0, 1, 0]])
    assert P.col_join(T).rank() == 2
    assert P.col_join(T).col_join(S).rank() == 3

    print(f"top-face label closure: passed for s=1..{args.max_s}")
    print("row-image pivot-label counterexample: passed")


if __name__ == "__main__":
    main()
