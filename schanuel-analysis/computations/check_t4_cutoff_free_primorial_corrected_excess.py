"""Checks the cutoff-free primorial lemma and corrected-excess bookkeeping."""

from __future__ import annotations

from math import prod
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-CUTOFF-FREE-PRIMORIAL-CORRECTED-EXCESS-AUDIT.md"


def falling(a: int, i: int) -> int:
    return prod(a - r for r in range(i))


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


def full_primorial(t: int, k: int, a: int) -> int:
    return prod(
        p for p in list(sp.primerange(2, t + 1)) if k * p + a < t
    )


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "CUTOFF_FREE_PRIME_CONGRUENCE:                     PROVED",
        "FULL_SQUAREFREE_PRIMORIAL_DIVISOR:                PROVED",
        "LOW_PRIME_BASELINE_BLOCK_CHARGE:                  o(q_b^2)",
        "LOW_PRIME_BASELINE_GLOBAL_CHARGE:                 o(T^2/log_T)",
        "HIGHER_PRIME_POWER_SUCCESSIVE_SMITH_EXCESS:       OPEN",
        "NORMALIZED_SCHUR_ANGLE_EXCESS:                    OPEN",
        "CORRECTED_EXCESS_BLOCK_O_q2:                      OPEN",
        "SCHANUEL_PROVED:                                   FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def check_cutoff_free_congruence() -> None:
    # These ranges deliberately include p <= m and p <= B.
    for m in range(2, 9):
        for b_degree in range(2, 9):
            for p in list(sp.primerange(2, 12)):
                for k in range(1, 5):
                    for a in range(5):
                        left = row(m, b_degree, k * p + a)
                        right = row(m, b_degree, a, k)
                        assert all((x - y) % p == 0 for x, y in zip(left, right))


def individual_gcd(m: int, b_degree: int, t: int, k: int, a: int) -> int:
    base = sp.Matrix([row(m, b_degree, h) for h in range(t)])
    extended = base.col_join(sp.Matrix([row(m, b_degree, a, k)]))
    return determinantal_divisor(extended) // determinantal_divisor(base)


def check_exact_smith_certificates() -> None:
    cases = (
        (4, 5, 9, 1, 0, 210, 210, 1),
        (4, 5, 9, 2, 0, 12, 6, 2),
        (6, 7, 15, 2, 0, 420, 210, 2),
        (6, 7, 15, 3, 0, 18, 6, 3),
    )
    for m, b_degree, t, k, a, expected_g, expected_pi, expected_extra in cases:
        g = individual_gcd(m, b_degree, t, k, a)
        pi_star = full_primorial(t, k, a)
        assert g == expected_g
        assert pi_star == expected_pi
        assert g % pi_star == 0
        assert g // pi_star == expected_extra

    current = sp.Matrix([row(6, 7, h) for h in range(15)])
    current_delta = determinantal_divisor(current)
    expected_successive = (30030, 30030, 2310, 840, 36)
    for (k, a), expected in zip(
        ((1, 0), (1, 1), (1, 2), (2, 0), (3, 0)),
        expected_successive,
    ):
        extended = current.col_join(sp.Matrix([row(6, 7, a, k)]))
        extended_delta = determinantal_divisor(extended)
        assert extended_delta // current_delta == expected
        current = extended
        current_delta = extended_delta


def check_active_budget() -> None:
    t_exponent = sp.Rational(27, 20)
    m_exponent = sp.Rational(6, 5)
    q_exponent = t_exponent  # logarithms do not change the power exponent.
    assert m_exponent < q_exponent
    assert q_exponent + m_exponent < 2 * q_exponent
    # Globally Q has exponent T, so Q*M is below T^2/log T by the same gap.
    assert t_exponent + m_exponent < 2 * t_exponent


def operator_matrices(m: int, b_degree: int) -> tuple[sp.Matrix, sp.Matrix, sp.Matrix]:
    size = m * (b_degree + 1)
    partial = sp.zeros(size)
    euler = sp.zeros(size)
    for j in range(b_degree + 1):
        for i in range(m):
            column = j * m + i
            euler[column, column] = j
            if i > 0:
                partial[j * m + i - 1, column] = i
    evaluation = sp.zeros(1, size)
    for j in range(b_degree + 1):
        evaluation[0, j * m] = 1
    return partial, euler, evaluation


def check_first_p_adic_lift_symbol() -> None:
    m, b_degree, p = 4, 3, 5
    partial, euler, evaluation = operator_matrices(m, b_degree)
    d_operator = partial + euler
    numerator = d_operator**p - euler
    assert all(int(entry) % p == 0 for entry in numerator)
    h_operator = numerator.applyfunc(lambda entry: int(entry) // p)
    assert d_operator * h_operator == h_operator * d_operator
    assert euler * h_operator == h_operator * euler

    for k in range(1, 4):
        for a in range(3):
            defect = d_operator ** (a + k * p) - d_operator**a * euler**k
            geometric = sum(
                (
                    d_operator ** (p * (k - 1 - r))
                    * euler**r
                    for r in range(k)
                ),
                sp.zeros(d_operator.rows),
            )
            assert defect == p * d_operator**a * h_operator * geometric
            divided = defect.applyfunc(lambda entry: int(entry) // p)
            first_symbol = k * d_operator**a * euler ** (k - 1) * h_operator
            assert all(
                int(entry) % p == 0 for entry in divided - first_symbol
            )
            # Evaluation recovers the corresponding raw row defect.
            assert list(evaluation * defect) == [
                x - y
                for x, y in zip(
                    row(m, b_degree, a + k * p),
                    row(m, b_degree, a, k),
                )
            ]


def main() -> None:
    require_markers()
    check_cutoff_free_congruence()
    check_exact_smith_certificates()
    check_active_budget()
    check_first_p_adic_lift_symbol()
    print("PASS: cutoff-free primorial lemma and corrected-excess budget verified")


if __name__ == "__main__":
    main()
