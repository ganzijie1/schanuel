#!/usr/bin/env python3
"""Exact Kummer/resultant and exponent ledgers for Note 1627."""

import math
from functools import reduce

import sympy as sp


Y, Z, W = sp.symbols("Y Z W")


def l1_norm(poly: sp.Expr, *variables: sp.Symbol) -> int:
    return sum(abs(int(c)) for c in sp.Poly(poly, *variables).coeffs())


def exact_resultant_ledgers() -> None:
    examples = [
        (2, {0: 1 + 2 * Y * W, 1: 1 + 3 * Y * W}),
        (3, {1: 1 + 2 * Y * W + (Y * W) ** 2}),
        (4, {1: 1 + Y * W, 3: 2 - Y * W + 2 * (Y * W) ** 2}),
    ]
    # Entries above use W as a placeholder for the argument's root power.
    for q, data in examples:
        factors = []
        expected_degree = 0
        input_l1 = 1
        for j, template in data.items():
            base = sp.expand(template.subs(W, W**j if j else 1))
            factors.append(base)
            degree = sp.degree(template, W)
            expected_degree += (q + j) * degree
            # F_j(T) has the same coefficient norm as F_j(Y W^j).
            input_l1 *= l1_norm(template.subs({Y: 1}), W)
        product = sp.expand(sp.prod(factors))
        resultant = sp.expand(sp.resultant(W**q - Y, product, W))
        assert sp.degree(resultant, Y) == expected_degree
        assert l1_norm(resultant, Y) <= input_l1**q


def reduced_denominator_ledger() -> None:
    # Q=6 and numerators {2,4} reduce by g=2 to Q'=3, j'={1,2}.
    q = 6
    indices = (2, 4)
    g = reduce(math.gcd, (q, *indices))
    reduced_q = q // g
    assert (g, reduced_q) == (2, 3)

    full_b = (1 + Y * Z**2) * (2 + Y * Z**4)
    reduced_b = (1 + Y * W) * (2 + Y * W**2)
    full_norm = sp.expand(sp.resultant(Z**q - Y, full_b, Z))
    reduced_norm = sp.expand(sp.resultant(W**reduced_q - Y, reduced_b, W))
    assert sp.expand(full_norm - reduced_norm**g) == 0

    # A consecutive packet containing j=1 has no reduction.
    for q in range(2, 30):
        assert reduce(math.gcd, (q, 0, 1, 2)) == 1


def other_root_count_and_degree() -> None:
    for q in range(1, 20):
        assert len(range(1, q)) == q - 1
        for degrees in ((1,), (2, 3), (1, 2, 4)):
            if len(degrees) > q:
                continue
            indices = tuple(range(len(degrees)))
            exact_degree = sum((q + j) * d for j, d in zip(indices, degrees))
            total_degree = sum(degrees)
            assert q * total_degree <= exact_degree < 2 * q * total_degree


def exponent_gap_ledger() -> None:
    # Optimistic gain A^2 H versus priced Kummer measure Q^4 A^3 H/log(QA).
    ratios = []
    for a in (16, 32, 64, 128, 256, 512):
        q = 7
        ratio = q**4 * a / math.log(q * a + 2)
        ratios.append(ratio)
    assert all(right > left for left, right in zip(ratios, ratios[1:]))

    # Every nontrivial denominator worsens the original A/log A deficit.
    for a in range(2, 100):
        original = a / math.log(a + 2)
        for q in range(2, 12):
            kummer = q**4 * a / math.log(q * a + 2)
            assert kummer > original

    # Jointly norming M equal centers introduces an M^3 ratio penalty.
    q, degree, height = 5, 11, 13
    for centers in range(1, 10):
        measure_scale = q**4 * centers**4 * degree**3 * height
        selected_gain = centers * degree**2 * height
        ratio = measure_scale / selected_gain
        assert ratio == q**4 * centers**3 * degree


if __name__ == "__main__":
    exact_resultant_ledgers()
    reduced_denominator_ledger()
    other_root_count_and_degree()
    exponent_gap_ledger()
    print("multicenter Kummer/Waldschmidt gap checks: PASS")
