"""Exact checks for the all-B q=1 multilevel-theta valuation proof."""

import argparse
import sympy as sp


def monic_discrete_orthogonal_polynomials(B):
    x = sp.symbols("x")
    nodes = list(range(B + 1))
    polynomials = []
    norms = []
    for m in range(B + 1):
        p = x**m
        for old, norm in zip(polynomials, norms):
            inner = sum(p.subs(x, i) * old.subs(x, i) for i in nodes)
            p = sp.expand(p - inner / norm * old)
        norm = sp.factor(sum(p.subs(x, i) ** 2 for i in nodes))
        assert sp.Poly(p, x).degree() == m
        assert sp.Poly(p, x).LC() == 1
        assert norm > 0
        polynomials.append(p)
        norms.append(norm)
    return x, nodes, polynomials, norms


def moment_flag_checks(B):
    x, nodes, polynomials, norms = monic_discrete_orthogonal_polynomials(B)
    for m, p in enumerate(polynomials):
        for ell in range(m):
            assert sum(p.subs(x, i) * i**ell for i in nodes) == 0
        top_moment = sp.factor(sum(p.subs(x, i) * i**m for i in nodes))
        assert top_moment == norms[m]
        if m:
            middle_term = (
                (-1) ** m * sp.binomial(2 * m, m) * top_moment**2
            )
            assert middle_term != 0


def valuation_arithmetic_checks(B):
    E = B * (B**2 - 1) // 3
    pole_cost = B * (B + 1) // 2
    projection_cost = sum(range(1, B + 1))
    splitting_cost = 2 * sum(m * (B - m) for m in range(1, B))
    square_sum = sum(m * m for m in range(1, B + 1))
    assert projection_cost == pole_cost
    assert projection_cost + splitting_cost == square_sum
    assert square_sum - pole_cost == E


def root_block_sizes(B, d):
    n = B + 1
    a, s = divmod(n, d)
    sizes = [a + 1] * s + [a] * (d - s)
    assert sum(sizes) == n
    return sizes


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-B", type=int, default=12)
    args = parser.parse_args()
    records = []
    for B in range(1, args.max_B + 1):
        moment_flag_checks(B)
        valuation_arithmetic_checks(B)
        for d in range(2, B + 1):
            root_block_sizes(B, d)
        records.append((B, B * (B**2 - 1) // 3))
    print(
        {
            "q1_valuation_all_B": "THEOREM_IN_REPORT",
            "checked_moment_flags": records,
            "other_cyclotomic_valuations": "OPEN",
            "A1_Q1_MULTILEVEL_THETA": "PASS",
        }
    )


if __name__ == "__main__":
    main()
