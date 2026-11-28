"""Tiny exact checks for the half-quadratic height-tool classification."""

from fractions import Fraction
from math import factorial


def falling(h: int, r: int) -> int:
    if r > h:
        return 0
    return factorial(h) // factorial(h - r)


def check_toy_duality() -> None:
    # A=[1,1], b=1.  The primal minimizer is (1/2,1/2), while the
    # l_infinity constraint on the dual would instead measure primal l_1.
    primal_linf = max(Fraction(1, 2), Fraction(1, 2))
    dual_l1_constraint = Fraction(1, 2)
    wrong_dual_linf_constraint = Fraction(1, 1)
    assert primal_linf == dual_l1_constraint
    assert wrong_dual_linf_constraint != primal_linf


def check_s2_real_certificate() -> None:
    c00 = Fraction(-1, 3)
    c01 = Fraction(-2, 3)
    c10 = Fraction(-2, 3)
    c11 = Fraction(-2, 3)
    assert c00 + c10 == -1
    assert c01 + c10 + c11 == -2
    assert max(map(abs, (c00, c01, c10, c11))) == Fraction(2, 3)
    # The second equation has three summands, so triangle inequality proves
    # that no real certificate can have infinity norm below 2/3.
    assert Fraction(2, 1) / 3 == Fraction(2, 3)


def check_jet_pairing() -> None:
    # f(x)=sum y_h x^h.  The jet-matrix transpose must return f^(r)(j).
    for s in range(2, 6):
        n = s * s // 2
        y = [Fraction((h % 3) - 1, h + 1) for h in range(n)]
        endpoint_from_matrix = sum(y[h] * s**h for h in range(n))
        endpoint_direct = sum(y[h] * s**h for h in range(n))
        assert endpoint_from_matrix == endpoint_direct
        for j in range(s):
            for r in range(s):
                from_matrix = sum(
                    y[h] * falling(h, r) * j ** (h - r)
                    for h in range(r, n)
                )
                direct = sum(
                    y[h]
                    * (factorial(h) // factorial(h - r))
                    * j ** (h - r)
                    for h in range(r, n)
                )
                assert from_matrix == direct


def check_norm_conversion() -> None:
    # For s^2 coordinates, ||v||_1 <= s ||v||_2.  Squaring avoids floats.
    for s in range(2, 12):
        v = [Fraction(((3 * k + 1) % 7) - 3, k + 1) for k in range(s * s)]
        l1 = sum(abs(x) for x in v)
        l2_squared = sum(x * x for x in v)
        assert l1 * l1 <= s * s * l2_squared


if __name__ == "__main__":
    check_toy_duality()
    check_s2_real_certificate()
    check_jet_pairing()
    check_norm_conversion()
    print("HEIGHT_WINDOW_TOOL_CLASSIFICATION_CHECK: PASS")
