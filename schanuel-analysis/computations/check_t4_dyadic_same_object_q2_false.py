"""Checks the same-object refutation of the bare dyadic O(q^2) theorem."""

from __future__ import annotations

from math import floor, log, prod
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-DYADIC-SAME-OBJECT-Q2-FALSE-AUDIT.md"


def falling(a: int, i: int) -> int:
    return prod(a - q for q in range(i))


def row(m: int, b_degree: int, a: int, k: int = 0) -> list[int]:
    return [
        falling(a, i) * j ** (a - i + k) if i <= a else 0
        for j in range(b_degree + 1)
        for i in range(m)
    ]


def determinantal_divisor(matrix: sp.Matrix) -> int:
    assert matrix.rank() == matrix.rows
    smith = smith_normal_form(matrix, domain=ZZ)
    return prod(abs(int(smith[i, i])) for i in range(matrix.rows))


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "BARE_DYADIC_LOG_G_OVER_V_O_q2:                    FALSE",
        "COUNTEREXAMPLE_BLOCK:                              k_EQUALS_1_ACTIVE_PREFIX",
        "SAME_OBJECT_COUNTEREXAMPLE:                       PROVED",
        "FIRST_BLOCK_LOG_G_OVER_V_LOWER:                   Omega(T^2/log_T)",
        "FIRST_BLOCK_q_SQUARED:                            Theta(T^2/log_T^2)",
        "CORRECTED_BASELINE_PLUS_q2_THEOREM:                OPEN",
        "GLOBAL_T2_OVER_LOGT_TERMINAL:                      OPEN",
        "SCHANUEL_PROVED:                                   FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def check_asymptotic_scale_separation() -> None:
    safety = 0.001
    ratios: list[float] = []
    for n_log in (20, 40, 80, 160):
        # Work in logarithms with active powers:
        # log T=(27/20)log N, log m=(6/5)log N, log B=(3/5)log N.
        log_t = 1.35 * n_log
        t = sp.Float(sp.exp(log_t), 50)
        m = sp.Float(sp.exp(1.2 * n_log), 50)
        b_degree = sp.Float(sp.exp(0.6 * n_log), 50)
        q = safety * t / log_t
        a_max = q
        numerator_bound = (
            a_max * sp.log(a_max)
            + (a_max + 1) * sp.log(b_degree)
            + log_t
        )
        prime_lower = t - a_max - m
        per_row_lower = prime_lower - numerator_bound
        assert per_row_lower > sp.Rational(9, 10) * t
        block_lower = q * per_row_lower
        ratio_to_q_squared = float(block_lower / (q * q))
        ratios.append(ratio_to_q_squared)
        assert block_lower > q * q
    assert ratios == sorted(ratios)
    assert ratios[-1] > 5 * ratios[0]


def check_exact_successive_divisibility() -> None:
    m, b_degree, t, r = 3, 4, 7, 4
    base = sp.Matrix([row(m, b_degree, h) for h in range(t)])
    base_delta = determinantal_divisor(base)
    current = base
    current_delta = base_delta
    for a in range(r):
        functional = sp.Matrix([row(m, b_degree, a, 1)])
        individual = base.col_join(functional)
        individual_gcd = determinantal_divisor(individual) // base_delta

        extended = current.col_join(functional)
        successive_gcd = determinantal_divisor(extended) // current_delta
        assert successive_gcd % individual_gcd == 0
        current = extended
        current_delta *= successive_gcd


def check_newton_unimodular_invariance() -> None:
    x, y = sp.symbols("x y")
    t = 4
    lengths = [3, 2]
    exponents = [(a, 0) for a in range(t)] + [
        (a, k)
        for k, length in enumerate(lengths, start=1)
        for a in range(length)
    ]
    index = {exponent: position for position, exponent in enumerate(exponents)}
    transform = sp.zeros(len(exponents))
    for target, (a, k) in enumerate(exponents):
        polynomial = sp.Poly(sp.prod(x - r for r in range(a)) * sp.prod(y - r for r in range(k)), x, y)
        for (x_degree, y_degree), coefficient in polynomial.terms():
            source = index[(x_degree, y_degree)]
            transform[target, source] = coefficient
    assert transform.det() == 1

    m, b_degree = 4, 5
    monomial_rows = sp.Matrix(
        [row(m, b_degree, a, k) for a, k in exponents]
    )
    newton_rows = transform * monomial_rows
    assert determinantal_divisor(newton_rows) == determinantal_divisor(monomial_rows)
    assert sp.factor((newton_rows * newton_rows.T).det() - (monomial_rows * monomial_rows.T).det()) == 0


def main() -> None:
    require_markers()
    check_asymptotic_scale_separation()
    check_exact_successive_divisibility()
    check_newton_unimodular_invariance()
    print("PASS: bare dyadic same-object O(q^2) theorem is false")


if __name__ == "__main__":
    main()
