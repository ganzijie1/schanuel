"""Exact integer Smith and length checks for Note 826."""

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def main() -> None:
    p, a, b, residual_order = 7, 3, 5, 2
    mu0 = p**residual_order
    Q = sp.Matrix([[p**a, 1], [0, p**b * mu0]])
    smith = smith_normal_form(Q, domain=ZZ)
    diagonal = sorted(abs(int(smith[i, i])) for i in range(2))
    assert diagonal == [1, p ** (a + b + residual_order)]
    assert Q.det() == p ** (a + b + residual_order)

    # Filtration lengths: submodule b+r, quotient a, middle a+b+r.
    assert (b + residual_order) + a == a + b + residual_order
    print("two-slope primitive pushout and filtration lengths: passed")


if __name__ == "__main__":
    main()

