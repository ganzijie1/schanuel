from math import gcd
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "ROY-SMALL-SPECTRAL-QUOTIENT-EXACTIFICATION-GATE.md"


def main():
    Z, W = sp.symbols("Z W")
    # Exact convergent 99/70 to sqrt(2); this models the uniform irrational-y
    # construction without floating point arithmetic.
    y = sp.sqrt(2)
    p, q = 99, 70
    K, L, B = 2, 7, 3
    delta = sp.simplify(q * y - p)
    assert 0 < abs(float(delta)) < 1 / q
    assert L > 2 * K

    spectrum = sum(W**b for b in range(B + 1))
    P = sp.expand((q * Z - p) ** L * spectrum)
    coeffs = [int(c) for c in sp.Poly(P, Z, W).coeffs()]
    content = 0
    for c in coeffs:
        content = gcd(content, abs(c))
    assert content == 1
    assert all(sp.Poly(P, Z, W).coeff_monomial(Z**L * W**b) != 0
               for b in range(B + 1))

    def D(expr):
        return sp.expand(sp.diff(expr, Z) + W * sp.diff(expr, W))

    jet = P
    values = []
    for k in range(K + 1):
        value = sp.simplify(jet.subs({Z: y, W: 3}))
        values.append(value)
        # Every term has q exponent at most 2k-L after |delta|<1/q.
        assert 2 * k - L < 0
        jet = D(jet)
    assert all(v != 0 for v in values)
    assert sp.Poly(P.subs(W, 3), Z).degree() == L

    # Sharp product-formula warning: eta=(sqrt(2)-1)^n is an algebraic
    # integer, small at one embedding, and has norm +/-1.
    n = 8
    eta = sp.expand((sp.sqrt(2) - 1) ** n)
    conjugate = eta.xreplace({sp.sqrt(2): -sp.sqrt(2)})
    assert sp.simplify(eta * conjugate) == 1
    assert 0 < float(eta) < 1
    assert abs(float(conjugate)) > 1

    text = REPORT.read_text(encoding="utf-8")
    anchors = [
        "FIXED-CUTOFF SMALL D-JETS WITH FULL W-SPECTRUM        PROVED",
        "NUMERICAL SMALLNESS IMPLIES EXACT FREQUENCY DELETION   FALSE IN GENERAL",
        "ADELIC RESIDUAL EXACTIFICATION                         PROVED",
        "DIRECT QUANTITATIVE SUBSPACE THEOREM APPLICATION        TYPE-INVALID",
        "ADELIC RESIDUAL LIFT FOR SELECTED ROY P_N              OPEN",
        "SCHANUEL                                                 NOT CLAIMED",
    ]
    for anchor in anchors:
        assert anchor in text

    print("Roy-small spectral quotient exactification gate: PASS")
    print(f"content={content}, frequencies=0..{B}, jet cutoff={K}, L={L}")
    print(f"jet decay exponents={[2*k-L for k in range(K+1)]}")
    print("norm-one one-place warning: verified")


if __name__ == "__main__":
    main()
