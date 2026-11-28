#!/usr/bin/env python3
"""Exact parity checks for a self-dual weight-three height owner."""

from sympy import Matrix, symbols


def dual_weight(weight: int) -> int:
    return -6 - weight


def main() -> None:
    assert dual_weight(0) == -6
    assert dual_weight(-6) == 0
    assert dual_weight(-3) == -3
    assert all(dual_weight(dual_weight(w)) == w for w in range(-10, 5))

    even_middle_weights = [w for w in range(-5, 0) if w % 2 == 0]
    assert even_middle_weights == [-4, -2]
    assert [dual_weight(w) for w in even_middle_weights] == [-2, -4]
    assert -3 not in even_middle_weights

    weight_set = (0, -2, -4, -6)
    assert tuple(dual_weight(w) for w in reversed(weight_set)) == weight_set
    ranks = (1, 2, 2, 1)
    assert ranks == tuple(reversed(ranks))

    h, x, y = symbols("h x y", real=True)
    alternating = Matrix([[0, h], [-h, 0]])
    vector = Matrix([x, y])
    assert (vector.T * alternating * vector)[0] == 0
    assert alternating.T * alternating == h**2 * Matrix.eye(2)

    print("PASS: self-dual single middle weight is odd (-3)")
    print("PASS: minimal Hodge-Tate self-dual weights are (0,-2,-4,-6)")
    print("PASS: alternating higher height has zero quadratic form")
    print("T4_WEIGHT3_SELFDUAL_BIEXTENSION_PARITY=PASS")
    print("FOUR_STEP_HIGHER_HEIGHT_POSITIVITY=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
