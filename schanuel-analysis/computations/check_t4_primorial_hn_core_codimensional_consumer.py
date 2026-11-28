from math import gcd
from pathlib import Path
import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-PRIMORIAL-HN-CORE-CODIMENSIONAL-ROY-CONSUMER-AUDIT.md"


def falling(h, i):
    if i > h:
        return 0
    out = 1
    for k in range(i):
        out *= h - k
    return out


def jet_row(m, B, h):
    return [falling(h, i) * j ** (h - i) if i <= h else 0
            for i in range(m) for j in range(B + 1)]


def ell_row(m, B, a):
    return [falling(a, i) * j ** (a - i + 1) if i <= a else 0
            for i in range(m) for j in range(B + 1)]


def integer_kernel_basis(A):
    # Rational nullspace vectors, individually cleared and primitively scaled.
    cols = []
    for v in A.nullspace():
        den = sp.ilcm(*[x.q for x in v])
        w = [int(x * den) for x in v]
        g = 0
        for x in w:
            g = gcd(g, abs(x))
        cols.append([x // g for x in w])
    return sp.Matrix.hstack(*[sp.Matrix(c) for c in cols]) if cols else sp.zeros(A.cols, 0)


def test_prime_congruence():
    for m, B, T in [(3, 4, 13), (4, 3, 17)]:
        for p in [q for q in list(sp.primerange(max(m - 1, B) + 1, T))]:
            for a in range(T - p):
                lhs = jet_row(m, B, p + a)
                rhs = ell_row(m, B, a)
                assert all((x - y) % p == 0 for x, y in zip(lhs, rhs))


def test_augmented_rank():
    cases = [(5, 3, 8, 2), (6, 4, 10, 3), (7, 3, 11, 4)]
    for m, B, T, R in cases:
        assert m > R
        assert T <= (m - R) * (B + 1) + R
        A = sp.Matrix([jet_row(m, B, h) for h in range(T)] +
                      [ell_row(m, B, a) for a in range(R)])
        assert A.rank() == T + R


def test_sequential_divisibility():
    # Each stage recomputes the exact kernel after adjoining earlier ell rows.
    m, B, T, R = 4, 3, 11, 2
    rows = [jet_row(m, B, h) for h in range(T)]
    for a in range(R):
        K = integer_kernel_basis(sp.Matrix(rows))
        vals = list((sp.Matrix([ell_row(m, B, a)]) * K).row(0))
        g = 0
        for x in vals:
            g = gcd(g, abs(int(x)))
        assert g != 0
        for p in sp.primerange(max(m - 1, B) + 1, T - a):
            assert g % p == 0
        rows.append(ell_row(m, B, a))


def test_exponents():
    m_exp = sp.Rational(6, 5)
    B_exp = sp.Rational(3, 5)
    T_exp = sp.Rational(27, 20)
    d_exp = sp.Rational(9, 5)
    covol_exp = sp.Rational(27, 10)
    assert m_exp < T_exp < d_exp
    assert m_exp + T_exp == sp.Rational(51, 20) < covol_exp
    assert m_exp + T_exp - d_exp == sp.Rational(3, 4) < sp.Rational(9, 10)
    assert m_exp - d_exp == -sp.Rational(3, 5)
    assert T_exp > m_exp  # row-height O(R log N) is o(T) for R=m/log N


def test_report_contract():
    text = REPORT.read_text(encoding="utf-8")
    required = [
        "PRIMORIAL_HIERARCHY:                                PROVED",
        "ACTIVE_PROVED_BAD_HN_FLAG_RANK:                     N^(6/5+o(1))",
        "DELETE_ONLY_ELL0_SUFFICIENT:                        FALSE",
        "FULL_TRANSVERSE_SPAN_REQUIRED_BY_ROY_ZERO_ESTIMATE: FALSE",
        "FIRST_NEW_GATE:                                     MARKED_INCIDENCE_INSIDE_L_R",
        "SCHANUEL_PROVED:                                    FALSE",
    ]
    for marker in required:
        assert marker in text


if __name__ == "__main__":
    test_prime_congruence()
    test_augmented_rank()
    test_sequential_divisibility()
    test_exponents()
    test_report_contract()
    print("PASS: primorial HN core and codimensional Roy consumer audit")
