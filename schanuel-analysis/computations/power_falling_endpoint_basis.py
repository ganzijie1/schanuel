"""Exact regression checks for the power/falling endpoint basis."""

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def falling(x, order):
    return sp.prod(x - index for index in range(order))


def audit(A: int, B: int) -> dict[str, object]:
    x = sp.symbols("x")
    second = sp.zeros(A + 2)
    first = sp.zeros(A + 2)
    for k in range(A + 2):
        for s in range(k + 1):
            second[k, s] = sp.functions.combinatorial.numbers.stirling(k, s, kind=2)
            first[k, s] = sp.functions.combinatorial.numbers.stirling(
                k, s, kind=1, signed=True
            )
        assert sp.expand(
            x**k - sum(second[k, s] * falling(x, s) for s in range(k + 1))
        ) == 0
        assert sp.expand(
            falling(x, k) - sum(first[k, s] * x**s for s in range(k + 1))
        ) == 0
    assert second.det() == 1
    assert first.det() == 1
    assert second * first == sp.eye(A + 2)

    for color in range(B + 1):
        for row in range(A + 1):
            k = A + 1 - row
            endpoint = (
                (-1) ** (A - row)
                * sp.binomial(A + 1, row)
                * color**k
            )
            transformed = (
                (-1) ** (k - 1)
                * sp.binomial(A + 1, k)
                * sum(second[k, s] * falling(color, s) for s in range(k + 1))
            )
            assert endpoint == transformed

    evaluation = sp.Matrix(
        B + 1, B + 1, lambda j, s: falling(j, s)
    )
    smith = smith_normal_form(evaluation, domain=ZZ)
    diagonal = [abs(int(smith[index, index])) for index in range(B + 1)]
    assert diagonal == [sp.factorial(index) for index in range(B + 1)]
    return {
        "A": A,
        "B": B,
        "unimodular_stirling": True,
        "endpoint_expansion": True,
        "smith_diagonal": diagonal,
    }


if __name__ == "__main__":
    for A in range(0, 8):
        for B in range(0, 8):
            print(audit(A, B), flush=True)
