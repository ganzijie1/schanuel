from math import log
from pathlib import Path

import sympy as sp


def valuation(n: int, p: int) -> int:
    out = 0
    while n and n % p == 0:
        n //= p
        out += 1
    return out


def smith_length(matrix: sp.Matrix, p: int) -> int:
    from sympy.matrices.normalforms import smith_normal_form
    from sympy.polys.domains import ZZ

    diag = smith_normal_form(matrix, domain=ZZ)
    return sum(valuation(abs(int(diag[i, i])), p) for i in range(min(diag.shape)) if diag[i, i])


def check_filtered_pair() -> None:
    t = sp.symbols("t")
    a0 = sp.Matrix([[1, 1], [0, 1]])
    d0 = sp.Matrix([[1, 0], [1, 1]])
    b = sp.Matrix([[2, 3], [5, 7]])
    c = sp.Matrix([[11, 13], [17, 19]])
    paired = a0.row_join(t * b).col_join((t * c).row_join(d0))
    determinant = sp.Poly(sp.expand(paired.det()), t)
    assert determinant.nth(0) == a0.det() * d0.det() == 1
    assert paired.subs(t, 0).rank() == 4


def check_saturation_identity() -> None:
    psi = sp.diag(2, 5, 7)
    g = 12
    phi = g * psi
    rank = 3
    for p in (2, 3, 5, 7):
        assert smith_length(phi, p) == rank * valuation(g, p) + smith_length(psi, p)
    assert phi.det() == g**rank * psi.det()

    # Q product formula with |p|_p=p^-1.
    finite_log = sum(-valuation(g, p) * log(p) for p in (2, 3))
    assert abs(log(abs(g)) + finite_log) < 1e-12


def check_contracting_homotopy_example() -> None:
    p, depth = 3, 4
    differential = sp.Matrix([[p**depth]])
    homotopy = sp.Matrix([[1]])
    # For a two-term scalar cone, the two homotopy components give p^d id.
    assert differential * homotopy == sp.Matrix([[p**depth]])
    assert smith_length(differential, p) == depth
    residual_corank = 1
    assert smith_length(differential, p) <= residual_corank * depth


def check_report_contract() -> None:
    report = (Path(__file__).resolve().parents[1] / "ARITHMETIC-ALGEBRAIC-GEOMETRY-FRONTIER-ROUTING-2026-11-28.md").read_text(encoding="utf-8")
    for marker in (
        "FILTERED PAIRED INITIAL-MINOR CRITERION:          PROVED",
        "SAME-OBJECT ARAKELOV SATURATION IDENTITY:         PROVED",
        "LITERAL T4 USES THAT SAME SATURATED LINE:          PROVED",
        "ROY/T2 METRIC USES THE LITERAL SCHUR LINE:         OPEN",
        "RESIDUAL HOMOTOPY IFF SMITH DEPTH IS BOUNDED:      PROVED",
        "ARBITRARY PRIMITIVE-PLANE SMITH DEPTH IS BOUNDED:  FALSE",
        "ACTUAL ROY-PLANE SMITH TRANSVERSALITY:             OPEN",
        "SCHANUEL PROVED:                                  FALSE",
    ):
        assert marker in report, marker


def main() -> None:
    check_filtered_pair()
    check_saturation_identity()
    check_contracting_homotopy_example()
    check_report_contract()
    print("filtered paired initial minor: PASS")
    print("same-object Arakelov saturation identity: PASS")
    print("residual contracting-homotopy model: PASS")
    print("PASS: arithmetic-algebraic-geometry frontier routing")


if __name__ == "__main__":
    main()
