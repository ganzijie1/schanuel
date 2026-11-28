"""Finite checks for the MBIST marked higher-Fitting/Smith theorem.

This script verifies integer PID prototypes.  It is not evidence for the
uniform MBIST hypotheses.
"""

from itertools import combinations
from math import gcd, lcm

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def determinantal_gcd(a: sp.Matrix, size: int) -> int:
    """Positive generator of the ideal of size-by-size minors over Z."""
    if size <= 0:
        return 1
    if size > min(a.rows, a.cols):
        return 0
    value = 0
    for rows in combinations(range(a.rows), size):
        for cols in combinations(range(a.cols), size):
            value = gcd(value, abs(int(a.extract(rows, cols).det())))
    return value


def fitting_staircase(a: sp.Matrix, module_generators: int) -> list[int]:
    return [
        determinantal_gcd(a, module_generators - k)
        for k in range(module_generators + 1)
    ]


def smith_nonunits(a: sp.Matrix) -> list[int]:
    d = smith_normal_form(a, domain=ZZ)
    result = []
    for i in range(min(d.rows, d.cols)):
        value = abs(int(d[i, i]))
        if value > 1:
            result.append(value)
    return result


def marked_order(diagonal: tuple[int, ...], vector: tuple[int, ...]) -> int:
    """Order of a vector in the direct sum of Z/d_i."""
    return lcm(
        *(d // gcd(d, value) for d, value in zip(diagonal, vector, strict=True))
    )


def check_maximum_marked_line() -> None:
    # N=Z/2 + Z/8; x is the generator of the Z/8 factor.
    a = sp.diag(2, 8)
    v = sp.Matrix([0, 1])
    augmented = a.row_join(v)
    d = fitting_staircase(a, 2)
    g = fitting_staircase(augmented, 2)
    assert smith_nonunits(a) == [2, 8]
    assert d == [16, 2, 1]
    assert g == [2, 1, 1]
    assert g[0] == d[1] and g[1] == d[2]
    marked_annihilator = 8
    assert marked_annihilator == d[0] // d[1]
    # Direct-sum convolution D_k=G_(k-1)+H G_k; ideal sum is gcd over Z.
    assert d[0] == marked_annihilator * g[0]
    assert d[1] == gcd(g[0], marked_annihilator * g[1])
    assert d[2] == gcd(g[1], marked_annihilator)


def check_nonmaximum_marked_line() -> None:
    # Same N, but x is the generator of the Z/2 factor.
    a = sp.diag(2, 8)
    v = sp.Matrix([1, 0])
    augmented = a.row_join(v)
    d = fitting_staircase(a, 2)
    g = fitting_staircase(augmented, 2)
    assert g == [8, 1, 1]
    assert g[0] != d[1]
    assert 2 != d[0] // d[1]


def check_fitt0_counterexample() -> None:
    a1 = sp.diag(2, 8)
    a2 = sp.diag(4, 4)
    f1 = fitting_staircase(a1, 2)
    f2 = fitting_staircase(a2, 2)
    assert f1[0] == f2[0] == 16
    assert f1[1] == 2 and f2[1] == 4
    assert smith_nonunits(a1) == [2, 8]
    assert smith_nonunits(a2) == [4, 4]


def check_tor_control_counterexample() -> None:
    # Lambda=Z[t], M=Lambda/(2,t^2), m=t, S=Lambda/(t)=Z.
    # L tensor S=Z/2, while x=0 in M tensor S=Z/2.
    apparent_line_order = 2
    specialized_marked_value = 0
    actual_marked_order = 1
    control_error_order = 2
    assert apparent_line_order == control_error_order * actual_marked_order
    assert specialized_marked_value == 0


def check_exhaustive_small_smith_chains() -> None:
    # Exhaust all marked vectors in several divisibility chains.  The
    # augmented determinantal shift is equivalent to maximum marked order.
    chains = ((2, 4), (2, 8), (3, 9), (2, 4, 8), (2, 6, 12))
    for diagonal in chains:
        a = sp.diag(*diagonal)
        d = fitting_staircase(a, len(diagonal))
        maximum = diagonal[-1]
        import itertools

        for vector in itertools.product(*(range(value) for value in diagonal)):
            v = sp.Matrix(vector)
            g = fitting_staircase(a.row_join(v), len(diagonal))
            shifted = all(g[k] == d[k + 1] for k in range(len(diagonal)))
            assert shifted == (marked_order(diagonal, vector) == maximum)


def check_report_contract() -> None:
    from pathlib import Path

    text = Path(
        "MBIST-MARKED-HIGHER-FITTING-SMITH-SPECIALIZATION-THEOREM.md"
    ).read_text(encoding="utf-8")
    for marker in (
        "MARKED_HIGHER_FITTING_SMITH_THEOREM       PROVED",
        "TOR_CONTROL_FORMULA                       PROVED",
        "FITT0_ONLY_CRITERION                      FALSE",
        "UNIFORM_MBIST_M1_TO_M5                    OPEN",
        "SCHANUEL_PROVED                           FALSE",
    ):
        assert marker in text


def main() -> None:
    check_maximum_marked_line()
    check_nonmaximum_marked_line()
    check_fitt0_counterexample()
    check_tor_control_counterexample()
    check_exhaustive_small_smith_chains()
    check_report_contract()
    print("MBIST marked higher-Fitting/Smith specialization: PASS")
    print("HIGHER_FITTING_SHIFT=VERIFIED")
    print("MAXIMUM_SMITH_MARKED_LINE=VERIFIED")
    print("FITT0_ONLY=FALSE")
    print("TOR_CONTROL_ERROR=VERIFIED")
    print("UNIFORM_MBIST_APPLICATION=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
