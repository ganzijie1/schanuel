"""Recompute the numerical and exact ledgers in Note 1776.

No transcendence theorem is proved by this script.
"""

from fractions import Fraction
from math import exp, log, sqrt


def y_singularities(m: int, n: int):
    a, b = 2 * m + 1, 2 * n + 1
    # Compute the small roots by reciprocity.  Direct subtraction
    # t-sqrt(t^2-1) is catastrophically unstable for the million-scale
    # parameters used below.
    a_plus = a + sqrt(a * a - 1)
    b_plus = b + sqrt(b * b - 1)
    a_roots = {-1: 1.0 / a_plus, 1: a_plus}
    b_roots = {-1: 1.0 / b_plus, 1: b_plus}
    out = []
    for sa in (-1, 1):
        for sb in (-1, 1):
            z = a_roots[sa] * b_roots[sb]
            out.append((sa, sb, z * z / (z - 1)))
    return out


def main():
    tau_flat = Fraction(1136, 289)
    tau_sharp = Fraction(78419, 242760)
    tau = tau_flat + tau_sharp
    assert tau == Fraction(1032659, 242760)

    rho = Fraction(1287, 2516)
    analytic_gap = log(256 * float(rho)) - float(tau)
    rank_cost = 10 / 17
    surplus = analytic_gap - rank_cost
    required_rho = exp(float(tau) + rank_cost) / 256

    assert analytic_gap > rank_cost
    assert abs(analytic_gap - 0.6209942094077725) < 1e-14
    assert abs(surplus - 0.0327589152901254) < 1e-14
    assert float(rho) > required_rho

    # Direct endpoint parametrization and the nearest elementary reduction.
    assert Fraction(1, 1) == 1  # log 2 = log(1+1/1)
    n_for_log3 = Fraction(1, 2)
    assert n_for_log3.denominator != 1
    ratio_gap = abs(Fraction(1, 2) - 1)
    assert ratio_gap == Fraction(1, 2)
    assert ratio_gap / Fraction(1, 10**6) == 500_000

    target = y_singularities(1, 2)
    expected = {
        (-1, -1): -0.0003057100840422557,
        (-1, 1): 4.130248024995239,
        (1, -1): -0.8430609460972853,
        (1, 1): 58.71311863118607,
    }
    for sa, sb, value in target:
        assert abs(value - expected[(sa, sb)]) < 1e-10

    # First convenient strict near-diagonal pair beyond the 10^-6 wall.
    mm, nn = 1_000_002, 1_000_001
    delta = Fraction(mm, nn) - 1
    assert 0 < delta < Fraction(1, 10**6)
    separated = y_singularities(mm, nn)
    absolute_values = sorted(abs(v) for _, _, v in separated)
    assert absolute_values[0] < 1e-24 / 16
    assert absolute_values[1] > 1e6

    # The source's printed equality is arithmetically false, but the larger
    # fixed disc is a safe containment when epsilon < 10^-6.
    eps = 1e-6
    true_cutoff = eps**4 / 16
    printed_cutoff = 1e-12 / 16
    assert true_cutoff < printed_cutoff

    print("CDT log-product window checks: ok")
    print(f"tau_flat={float(tau_flat):.12f}")
    print(f"tau_sharp={float(tau_sharp):.12f}")
    print(f"tau={float(tau):.12f}")
    print(f"analytic_gap={analytic_gap:.12f}")
    print(f"10/17={rank_cost:.12f}")
    print(f"certified_surplus={surplus:.12f}")
    print(f"rho={float(rho):.12f}, required_rho={required_rho:.12f}")
    print("target singularities (m,n)=(1,2):")
    for sa, sb, value in target:
        print(f"  ({sa:+d},{sb:+d}) {value:.12g}")
    print(f"strict near-diagonal delta for ({mm},{nn}) = {float(delta):.12g}")


if __name__ == "__main__":
    main()
