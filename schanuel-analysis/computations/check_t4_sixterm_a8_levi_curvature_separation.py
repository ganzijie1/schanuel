from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-SIXTERM-A8-LEVI-CURVATURE-SEPARATION-AUDIT.md"


def main() -> None:
    A, b = 8, 3
    remainder_bound = b + 4
    assert A > remainder_bound
    assert sp.Rational(remainder_bound, A) == sp.Rational(7, 8)

    # A symbolic holomorphic quadratic jet verifies the real block law.
    h11, h12, h22 = sp.symbols("h11 h12 h22", real=True)
    x, y, s, t = sp.symbols("x y s t", real=True)
    u, v = x + sp.I * y, s + sp.I * t
    q = sp.re((h11 * u**2 + 2 * h12 * u * v + h22 * v**2) / 2).expand()
    real_hessian = sp.hessian(q, (x, s, y, t))
    H = sp.Matrix([[h11, h12], [h12, h22]])
    assert real_hessian == sp.diag(H, -H)

    # Direct Wirtinger differentiation of Re(q_hol) is zero.
    q_hol = (h11 * u**2 + 2 * h12 * u * v + h22 * v**2) / 2
    q_anti = sp.conjugate(q_hol).subs({sp.conjugate(x): x, sp.conjugate(y): y,
                                      sp.conjugate(s): s, sp.conjugate(t): t})
    real_part = sp.expand((q_hol + q_anti) / 2)
    dz = (sp.diff(real_part, x) - sp.I * sp.diff(real_part, y)) / 2
    dz_dbar = (sp.diff(dz, x) + sp.I * sp.diff(dz, y)) / 2
    assert sp.simplify(dz_dbar) == 0

    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "A8_REAL_SLICE_HESSIAN: SPD",
        "A8_COMPLEX_LEVI_FORM: ZERO",
        "A8_FULL_REAL_SIGNATURE: (2,2)",
        "MAHLER_HESSIAN_EQUALS_POSITIVE_BIEXTENSION_CURVATURE: FALSE",
        "INDEPENDENT_HIGHER_HEIGHT_COMPARISON: NOT_SUPPLIED",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert marker in text, marker

    print("A8_DOMINANT_CHAMBER_RATIO: 7/8")
    print("A8_MAHLER_COMPLEX_LEVI: ZERO")
    print("A8_REAL_HESSIAN_COMPLETION: diag(H,-H)")
    print("T4_SIXTERM_A8_LEVI_CURVATURE_SEPARATION_AUDIT: PASS")


if __name__ == "__main__":
    main()
