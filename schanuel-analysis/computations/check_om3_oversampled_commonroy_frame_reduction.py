"""Low-memory exact audit for the oversampled Common--Roy frame reduction."""

from fractions import Fraction
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "OM3-OVERSAMPLED-COMMONROY-FRAME-REDUCTION.md"


def exact_entry_checks() -> None:
    b, y = sp.symbols("b y")
    for m, k, a in [(0, 3, 2), (1, 4, 3), (2, 5, 4), (3, 2, 3)]:
        parameter_form = (
            sp.diff(b**k * sp.exp(b * m * y), b, a)
            / (sp.factorial(a) * sp.factorial(k))
        )
        leibniz_form = sp.exp(b * m * y) * sum(
            (m * y) ** (a - r)
            / (sp.factorial(a - r) * sp.factorial(r))
            * b ** (k - r)
            / sp.factorial(k - r)
            for r in range(min(a, k) + 1)
        )
        assert sp.simplify(parameter_form - leibniz_form) == 0


def spectral_reduction_check(B: int = 3) -> None:
    q, h = sp.symbols("q h", nonzero=True)
    nodes = [q**j for j in range(B + 1)]
    U = sp.Matrix([[nodes[j] ** m for j in range(B + 1)] for m in range(B + 1)])
    L = sp.simplify(U.inv())
    T = sp.symbols("T")
    lagrange = [sp.expand(sum(L[beta, m] * T**m for m in range(B + 1)))
                for beta in range(B + 1)]
    for beta in range(B + 1):
        for j in range(B + 1):
            assert sp.simplify(lagrange[beta].subs(T, nodes[j]) - int(beta == j)) == 0

    # Verify the filtered formula with q=exp(y) represented algebraically.
    y = sp.symbols("y")
    for beta, spectral, a, k in [(0, 1, 2, 3), (2, 2, 1, 4), (3, 1, 3, 2)]:
        direct = 0
        for m in range(B + 1):
            entry = (
                sp.diff(h**k * sp.exp(h * m * y), h, a)
                / (sp.factorial(a) * sp.factorial(k))
            )
            direct += L[beta, m].subs(q, sp.exp(y)) * entry
        ell = lagrange[beta].subs(q, sp.exp(y))
        reduced = (
            sp.diff(h**k * ell.subs(T, sp.exp(h * y)), h, a)
            / (sp.factorial(a) * sp.factorial(k))
        )
        assert sp.simplify(direct.subs(h, spectral) - reduced.subs(h, spectral)) == 0


def exponent_checks() -> dict[str, str]:
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    s0 = Fraction(32, 25)
    s1 = Fraction(33, 50)
    u = Fraction(27, 20)
    assert s0 - t0 == Fraction(2, 25)
    assert s1 - t1 == Fraction(3, 50)
    assert (s0 - t0) + (s1 - t1) == Fraction(7, 50)
    assert 2 * t1 < u
    assert t0 < u
    assert s0 < u
    assert t1 + s1 < u
    assert t0 + 2 * t1 > u
    assert t0 + t1 > u
    return {
        "derivative_surplus": str(s0 - t0),
        "node_surplus": str(s1 - t1),
        "total_surplus": str((s0 - t0) + (s1 - t1)),
        "spectral_inverse_cost": str(2 * t1),
        "row_modulus_cost": str(t1 + s1),
        "divided_jet_scale": str(s0),
        "repeated_inverse_cost": str(t0 + 2 * t1),
        "target_u": str(u),
    }


def report_checks() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = [
        "MatrixHermiteMZ(y_*)",
        "RELATION_BASIS_METRIC_BOUND                    = REQUIRED SEPARATELY",
        "MATRIX_HERMITE_MZ_FOR_GROWING_A_B              = OPEN",
        "OVERSAMPLED_COMMONROY_FRAME                    = CONDITIONAL",
        "SCHANUEL                                      = NOT CLAIMED",
    ]
    for anchor in required:
        assert anchor in text, anchor


def main() -> None:
    exact_entry_checks()
    spectral_reduction_check()
    exponents = exponent_checks()
    report_checks()
    print({
        "divided_power_entry_formula": True,
        "spectral_vandermonde_reduction": True,
        "exponents": exponents,
        "matrix_hermite_mz": "OPEN",
        "relation_basis_metric": "REQUIRED",
        "oversampled_commonroy_frame": "CONDITIONAL",
        "schanuel": "NOT CLAIMED",
        "OM3_OVERSAMPLED_FRAME_REDUCTION": "PASS",
    })


if __name__ == "__main__":
    main()
