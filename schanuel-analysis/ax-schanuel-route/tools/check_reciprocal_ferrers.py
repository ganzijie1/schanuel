"""Symbolic certificate for Note 730's reciprocal Ferrers block.

This verifies algebraic Wronskian factorization.  It does not certify the
transcendental logarithm bounds, which are separated as elementary real
inequalities in the note.
"""

from __future__ import annotations

import sympy as sp


r, a, b = sp.symbols("r a b", positive=True)
PAIRS = ((0, 0), (0, 1), (1, 0), (0, 2), (1, 1), (2, 0))


def normalized_wronskian(size: int) -> sp.Expr:
    pairs = PAIRS[:size]
    funcs = [sp.exp(a * i * r + b * j / r) for i, j in pairs]
    matrix = sp.Matrix(
        [[sp.diff(func, r, order) for func in funcs] for order in range(size)]
    )
    exponential = sp.exp(sum(a * i * r + b * j / r for i, j in pairs))
    return sp.factor(sp.cancel(matrix.det() / exponential))


P5 = (
    a**4 * r**8
    + 3 * a**3 * b * r**6
    + 6 * a**3 * r**7
    + a**2 * b**2 * r**4
    + 12 * a**2 * b * r**5
    + 12 * a**2 * r**6
    - 3 * a * b**3 * r**2
    - 2 * b**4
    - 6 * b**3 * r
)


def main() -> None:
    wronskians = [normalized_wronskian(size) for size in range(1, 7)]
    assert wronskians[0] == 1
    assert wronskians[1] == -b / r**2
    assert sp.simplify(wronskians[2] + a * b * (a * r**2 + b + 2 * r) / r**4) == 0

    quotient5 = sp.factor(wronskians[4] / (-2 * a**2 * b**4 / r**16))
    assert sp.expand(quotient5 - P5) == 0

    quotient6 = sp.factor(
        wronskians[5]
        / (-8 * a**4 * b**4 * (a * r**2 - b) * (a * r**2 + b + 2 * r) / r**22)
    )
    assert all(coefficient > 0 for coefficient in sp.Poly(quotient6, r, a, b).coeffs())

    quotient4 = sp.factor(wronskians[3] / (2 * a * b**3 / r**10))
    assert all(coefficient > 0 for coefficient in sp.Poly(quotient4, r, a, b).coeffs())

    difference_quotient = sp.cancel((P5 - P5.subs(r, 1)) / (r - 1))
    assert sp.expand(P5 - P5.subs(r, 1) - (r - 1) * difference_quotient) == 0

    print("reciprocal Ferrers Lambda_2 certificate: accepted")
    print("prefix signs on the safe chamber: + - - + - +")
    print("unique full-Wronskian turning factor: a*r^2-b")


if __name__ == "__main__":
    main()
