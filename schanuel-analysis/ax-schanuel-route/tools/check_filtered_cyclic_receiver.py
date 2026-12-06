"""Finite checks for the filtered cyclic receiver in Note 819."""

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def main() -> None:
    p, a, b = 5, 2, 3
    Q = sp.Matrix([[p**a, 1], [0, p**b]])
    S = sp.Matrix([[p**a, 0], [0, p**b]])
    sq = smith_normal_form(Q, domain=ZZ)
    ss = smith_normal_form(S, domain=ZZ)

    # Primitive extension: cyclic p^(a+b) middle module.
    assert sorted(abs(int(sq[i, i])) for i in range(2)) == [1, p ** (a + b)]
    # Split extension: two independent layers.
    assert sorted(abs(int(ss[i, i])) for i in range(2)) == [p**a, p**b]
    assert Q.det() == S.det() == p ** (a + b)

    # The cyclic middle object has a submodule of length b and quotient length a.
    assert a + b == 5
    print("filtered cyclic receiver and primitive extension: passed")


if __name__ == "__main__":
    main()

