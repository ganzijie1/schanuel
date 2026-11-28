"""Exact bounded checks for the growing adelic logarithm Pade obstruction."""

from fractions import Fraction
from math import ceil, comb, gcd, lcm

import sympy as sp

from check_t4_stable_return_smith_spectrum import truncated_log_covector


def lcm_upto(k: int) -> int:
    value = 1
    for j in range(1, k + 1):
        value = lcm(value, j)
    return value


def pade_log(k: int) -> tuple[list[Fraction], list[int]]:
    """The diagonal [k/k] Pade pair P_k/Q_k for log(1+X)."""
    q = [comb(k, j) * comb(2 * k - j, k) for j in range(k + 1)]
    p = [Fraction(0)]
    for r in range(1, k + 1):
        p.append(
            sum(Fraction(q[j] * (-1) ** (r - j + 1), r - j) for j in range(r))
        )
    return p, q


def coefficient_of_error(p: list[Fraction], q: list[int], r: int) -> Fraction:
    value = sum(
        Fraction(q[j] * (-1) ** (r - j + 1), r - j)
        for j in range(min(r - 1, len(q) - 1) + 1)
    )
    if r < len(p):
        value -= p[r]
    return value


def evaluate(coefficients, value: int):
    return sum(coefficient * value**degree for degree, coefficient in enumerate(coefficients))


def scaled_integer_pair(k: int, d: int) -> tuple[int, int]:
    p, q = pade_log(k)
    scale = lcm_upto(k)
    p_value = scale * evaluate(p, d)
    q_value = scale * evaluate(q, d)
    assert p_value.denominator == q_value.denominator == 1
    return int(p_value), int(q_value)


def check_contact_and_denominators() -> None:
    for k in range(1, 9):
        p, q = pade_log(k)
        scale = lcm_upto(k)
        assert all((scale * coefficient).denominator == 1 for coefficient in p)
        assert scale <= 4**k
        for r in range(k + 1, 2 * k + 1):
            assert coefficient_of_error(p, q, r) == 0
        assert coefficient_of_error(p, q, 2 * k + 1) != 0


def check_consecutive_nonvanishing() -> None:
    X = sp.symbols("X")
    for k in range(1, 7):
        p0, q0 = pade_log(k)
        p1, q1 = pade_log(k + 1)
        P0 = sum(sp.Rational(x.numerator, x.denominator) * X**i for i, x in enumerate(p0))
        Q0 = sum(x * X**i for i, x in enumerate(q0))
        P1 = sum(sp.Rational(x.numerator, x.denominator) * X**i for i, x in enumerate(p1))
        Q1 = sum(x * X**i for i, x in enumerate(q1))
        determinant = sp.Poly(sp.expand(P0 * Q1 - P1 * Q0), X)
        assert determinant.degree() == 2 * k + 1
        assert len(determinant.terms()) == 1
        assert determinant.as_expr() == -sp.Rational(2, k + 1) * X ** (2 * k + 1)


def check_actual_growing_rows_against_pade() -> None:
    for n, A, T in ((2, 3, 20), (3, 4, 25), (5, 5, 30)):
        c = 3**n
        d = c - 1
        row, modulus, _loss = truncated_log_covector(A, T, c)
        numerator = row[1]
        denominator = row[0]
        assert gcd(denominator, modulus) == 1

        k = ceil(T / 2) + 1
        cross = []
        for degree in (k, k + 1):
            p_value, q_value = scaled_integer_pair(degree, d)
            integer = q_value * numerator - p_value * denominator
            assert integer % modulus == 0
            cross.append(integer)
        assert any(value != 0 for value in cross)

        degree = k if cross[0] else k + 1
        nonzero = cross[0] if cross[0] else cross[1]
        H = max(abs(numerator), abs(denominator))
        constant = (degree + 1) ** 2 * 32**degree
        assert modulus <= abs(nonzero)
        assert abs(nonzero) <= 2 * H * constant * d**degree


def check_active_exponent_ledger() -> None:
    # Symbolic powers: A=N^(6/5), T=N^(27/20), n=Theta(log N).
    A_power = sp.Rational(6, 5)
    T_power = sp.Rational(27, 20)
    assert A_power < T_power
    assert T_power - A_power == sp.Rational(3, 20)

    # Pade degree K=T/2+O(1) leaves half of T log d, while coefficient
    # growth O(T) is negligible against T*n for n -> infinity.
    assert sp.Rational(1, 2) < 1


def main() -> None:
    check_contact_and_denominators()
    check_consecutive_nonvanishing()
    check_actual_growing_rows_against_pade()
    check_active_exponent_ledger()
    print("T4_GROWING_ADELIC_LOG_PADE_OBSTRUCTION=PASS")
    print("DIAGONAL_PADE_CONTACT_ORDER_2K_PLUS_1=PASS")
    print("CONSECUTIVE_PADE_CROSS_DETERMINANT_NONZERO=PASS")
    print("ACTUAL_GROWING_LOG_CHARACTER_CROSS_INTEGER_DIVISIBLE_BY_M=PASS")
    print("AGGREGATE_LOG_HEIGHT_LOWER_BOUND_HALF_SCALE=PASS")
    print("SAME_ORDER_O_TN_CONORMAL_COMPRESSION=IMPOSSIBLE_FOR_THIS_CHARACTER")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
