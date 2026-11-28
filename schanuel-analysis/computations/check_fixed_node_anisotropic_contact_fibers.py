"""Exact low-memory checks for anisotropic fixed-node contact pencils."""

from __future__ import annotations

from functools import reduce
from itertools import combinations
from math import gcd
from pathlib import Path

import sympy as sp

from tropical_plucker_scan import prolongation_matrix_from_rows


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "FIXED-NODE-DERIVATIVE-PRIMITIVE-CERTIFICATE-NOGO.md"
T, Z, W = sp.symbols("T Z W")


PENCILS = {
    (2, 1, 4): sp.expand(
        4 * T * W * Z**2
        + 3 * T * W * Z
        + 2 * T * W
        + T * Z**2
        + 40 * T * Z
        - 13 * W * Z**2
        + 25 * W * Z
        + 3 * W
        - 27 * Z**2
        - 56 * Z
        - 6
    ),
    (3, 1, 5): sp.expand(
        T * W * Z**3
        - 15 * T * W * Z**2
        + 88 * T * W * Z
        - 196 * T * W
        - 2 * T * Z**3
        - 18 * T * Z**2
        - 80 * T * Z
        - 144 * T
        + W * Z**3
        - 17 * W * Z**2
        + 102 * W * Z
        - 228 * W
        + 6 * Z**3
        + 58 * Z**2
        + 252 * Z
        + 456
    ),
}


WITNESSES = {
    (2, 1, 4): {
        "fibers": (0, 1),
        "plus": ((0, 1, 4), (0, 1, 5), (0, 1, 6), (0, 1, 7), (0, 2, 4)),
        "full": (
            (0, 1, 2, 4),
            (0, 1, 2, 5),
            (0, 1, 2, 6),
            (0, 1, 2, 7),
            (0, 1, 3, 4),
        ),
        "profiles": (3, 2),
    },
    (3, 1, 5): {
        "fibers": (0, 1, 2),
        "plus": (
            (0, 1, 2, 5),
            (0, 1, 2, 6),
            (0, 1, 2, 7),
            (0, 1, 2, 8),
            (0, 1, 2, 9),
            (0, 1, 3, 5),
            (0, 1, 3, 6),
        ),
        "full": (
            (0, 1, 2, 3, 5),
            (0, 1, 2, 3, 6),
            (0, 1, 2, 3, 7),
            (0, 1, 2, 3, 8),
            (0, 1, 2, 3, 9),
            (0, 1, 2, 4, 5),
        ),
        "profiles": (4, 2),
    },
}


def derivation(poly: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(poly, Z) + W * sp.diff(poly, W))


def selected_minors(matrix: sp.Matrix, selections: tuple[tuple[int, ...], ...]) -> list[sp.Poly]:
    return [sp.Poly(sp.expand(matrix[:, columns].det()), T) for columns in selections]


def polynomial_gcd(polynomials: list[sp.Poly]) -> sp.Poly:
    return reduce(sp.gcd, polynomials).monic()


def check_case(case: tuple[int, int, int]) -> None:
    additive_degree, spectral_degree, jet_count = case
    assert jet_count > additive_degree + spectral_degree
    source = PENCILS[case]
    data = WITNESSES[case]
    fibers = data["fibers"]

    derivatives = []
    current = source
    for _ in range(jet_count):
        derivatives.append(sp.Poly(sp.expand(current.subs(W, 2)), Z))
        current = derivation(current)

    coefficient_matrix = sp.Matrix(
        [
            [derivative.coeff_monomial(Z**degree) for derivative in derivatives]
            for degree in range(additive_degree + 1)
        ]
    )
    assert coefficient_matrix.rank() == additive_degree + 1

    for value in fibers:
        specialized = coefficient_matrix.subs(T, value)
        veronese = sp.Matrix([[value**degree for degree in range(additive_degree + 1)]])
        assert veronese * specialized == sp.zeros(1, jet_count)

    full = prolongation_matrix_from_rows(coefficient_matrix)
    nonconstant = full[1:, :]
    for value in fibers:
        assert full.subs(T, value).rank() == additive_degree + 1
        assert nonconstant.subs(T, value).rank() == additive_degree + 1

    plus_minors = selected_minors(nonconstant, data["plus"])
    full_minors = selected_minors(full, data["full"])
    plus_gcd = polynomial_gcd(plus_minors)
    full_gcd = polynomial_gcd(full_minors)
    contact_factor = sp.Poly(sp.prod(T - value for value in fibers), T).monic()
    assert plus_gcd.degree() == 0
    assert full_gcd == contact_factor

    plus_max_degree = max(poly.degree() for poly in plus_minors)
    full_max_degree = max(poly.degree() for poly in full_minors)
    assert plus_max_degree == additive_degree + 1
    assert full_max_degree == additive_degree + 2

    # Rank loss proves contact_factor divides every full maximal minor;
    # selected gcd proves there is no further common polynomial factor.
    plus_primitive_degree = plus_max_degree
    full_primitive_degree = full_max_degree - contact_factor.degree()
    assert (plus_primitive_degree, full_primitive_degree) == data["profiles"]
    defect = plus_primitive_degree - full_primitive_degree

    # Every listed source is primitive as an integer coefficient pencil.
    source_content = reduce(gcd, (abs(int(value)) for value in sp.Poly(source, T, Z, W).coeffs()))
    assert source_content == 1
    print(
        f"case={case} fibers={len(fibers)} profiles="
        f"({plus_primitive_degree},{full_primitive_degree}) defect={defect}"
    )


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "K_GT_A_PLUS_B_ANISOTROPIC_DEFECT_EXAMPLES:       VERIFIED",
        "ACTIVE_ANISOTROPIC_AB_OVER_K_LOWER_BOUND:         OPEN",
    ):
        assert marker in text, marker


def main() -> None:
    for case in PENCILS:
        check_case(case)
    check_report_contract()
    print("FIXED_NODE_ANISOTROPIC_CONTACT_FIBERS_CHECK=PASS")


if __name__ == "__main__":
    main()
