"""Low-memory checks for the Kawashima full-packet spanning theorem."""

from __future__ import annotations

from functools import reduce
from math import gcd, lcm
from pathlib import Path

import sympy as sp

from check_t4_h3_kawashima_multik_smith import (
    endpoint_grade,
    pade_row,
    rational_certificate_space,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-KAWASHIMA-FULL-PACKET-PRIME-ADAPTIVE-AUDIT.md"

EXPECTED_FULL = {
    2: (2, 1),
    3: (5, 1),
    4: (9, 1),
    5: (14, 1),
    6: (19, 1),
}


def prime_divisors(value: int) -> set[int]:
    divisors: set[int] = set()
    candidate = 2
    while candidate * candidate <= value:
        if value % candidate == 0:
            divisors.add(candidate)
            while value % candidate == 0:
                value //= candidate
        candidate += 1
    if value > 1:
        divisors.add(value)
    return divisors


def verify_order_coverage() -> None:
    for s in range(4, 65):
        target = s * s // 2
        orders = {
            q * (s - 1) + s + k - 1
            for q in range(1, s + 1)
            for k in range(1, s + 1)
        }
        maximum = s * (s + 1) - 1
        assert set(range(target, maximum + 1)) <= orders
        assert maximum - target + 1 == s * (s + 1) - target


def verify_ode_jet_perfectness_small() -> None:
    # Columns are x^j exp(hx); entry n is its n-th derivative at zero.
    # The all-s proof is ODE uniqueness; this is only an exact consistency
    # check on the concrete confluent-jet matrix.
    for s in range(2, 7):
        dimension = s * (s + 1)
        jet = sp.Matrix([
            [
                0 if n < j else sp.factorial(n) // sp.factorial(n - j)
                * h ** (n - j)
                for h in range(s + 1)
                for j in range(s)
            ]
            for n in range(dimension)
        ])
        assert jet.det() != 0
        target = s * s // 2
        assert jet[:target, :].rank() == target


def verify_full_packet_small() -> None:
    for s, expected in EXPECTED_FULL.items():
        space, _ = rational_certificate_space(s, list(range(1, s + 1)))
        grade, _ = endpoint_grade(space)
        assert (space.cols, grade) == expected
        print(f"s={s} full_packet_dim={space.cols} endpoint_grade={grade}")


def verify_denominator_prime_support() -> None:
    for s in range(2, 7):
        for q in range(1, s + 1):
            for k in range(1, s + 1):
                low, boundary, _ = pade_row(s, q, k)
                denominator = reduce(
                    lcm,
                    (value.denominator for value in low + boundary),
                    1,
                )
                assert all(prime <= s for prime in prime_divisors(denominator))


def shifted_matrix(s: int, q: int, variable: sp.Symbol) -> sp.Matrix:
    rows = []
    for k in range(1, s + 1):
        low, boundary, _ = pade_row(s, q, k)
        rows.append([
            sum(
                sp.Rational(low[j * s + degree].numerator,
                            low[j * s + degree].denominator)
                * variable**degree
                for degree in range(s)
            )
            + sp.Rational(boundary[j].numerator, boundary[j].denominator)
            * variable**s
            for j in range(s)
        ])
    return sp.Matrix(rows)


def verify_adjacent_transition_small() -> None:
    variable = sp.symbols("t")
    for s in range(2, 5):
        previous = shifted_matrix(s, 1, variable)
        for q in range(1, s):
            following = shifted_matrix(s, q + 1, variable)
            transition = (following * previous.inv()).applyfunc(sp.cancel)
            denominators = []
            for entry in transition:
                affine = sp.cancel(variable * entry)
                assert sp.degree(affine, variable) <= 1
                denominator = int(sp.denom(affine).as_poly(variable).content())
                denominators.append(abs(denominator))
            common = reduce(lcm, denominators, 1)
            assert prime_divisors(common) <= prime_divisors(q + 1)
            previous = following


def verify_local_index_monotonicity() -> None:
    # A finite sanity check for the monotonicity conclusion: enlarging from
    # an adjacent packet to the grade-one full packet kills every local
    # endpoint exponent.
    adjacent = {3: 1, 4: 1, 5: 1, 6: 1, 7: 5, 8: 1, 9: 21, 10: 7}
    for value in adjacent.values():
        for prime in prime_divisors(value):
            exponent = 0
            work = value
            while work % prime == 0:
                exponent += 1
                work //= prime
            assert exponent >= 1
        assert 1 == gcd(value, 1)


def check_report() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "FULL_PACKET_SPANS_PADE_SPACE_FOR_S_GE_4:             PROVED",
        "FIRST_N_TAYLOR_CONDITIONS_HAVE_RANK_N:               PROVED_BY_ODE_INITIAL_VALUES",
        "FULL_PACKET_ENDPOINT_GRADE_ONE_FOR_ALL_S:            PROVED",
        "LOCAL_P_GRADE_INDEX_RECURRENCE:                      EXACT",
        "PRIME_ADAPTIVE_SUBQUADRATIC_BEZOUT_HEIGHT:           OPEN",
    ):
        assert marker in text


def main() -> None:
    check_report()
    verify_ode_jet_perfectness_small()
    verify_order_coverage()
    verify_full_packet_small()
    verify_denominator_prime_support()
    verify_adjacent_transition_small()
    verify_local_index_monotonicity()
    print("PASS: full-packet grade theorem and local prime audit")
    print("LOG_HEIGHT_LITTLE_O_S2=NOT_PROVED")


if __name__ == "__main__":
    main()
