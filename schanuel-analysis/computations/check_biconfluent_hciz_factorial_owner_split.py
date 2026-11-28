"""Low-memory exact audit of the bi-confluent HCIZ factorial owners."""

from __future__ import annotations

from itertools import combinations
from math import comb, factorial, gcd
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "BI-CONFLUENT-HCIZ-FACTORIAL-OWNER-SPLIT-AUDIT.md"


def superfactorial(t: int) -> int:
    out = 1
    for k in range(t):
        out *= factorial(k)
    return out


def vp(value: int, prime: int) -> int:
    out = 0
    while value and value % prime == 0:
        value //= prime
        out += 1
    return out


def vp_superfactorial_formula(t: int, prime: int) -> int:
    out = 0
    power = prime
    while power < t:
        q, e = divmod(t, power)
        out += power * q * (q - 1) // 2 + q * e
        power *= prime
    return out


def hasse_matrix(nodes: int, multiplicity: int) -> list[list[int]]:
    n = nodes * multiplicity
    # Rows are monomial degrees; columns are (node, Hasse order).
    return [
        [
            comb(degree, order) * node ** (degree - order)
            if degree >= order
            else 0
            for node in range(nodes)
            for order in range(multiplicity)
        ]
        for degree in range(n)
    ]


def determinant(matrix: list[list[int]]) -> int:
    """Fraction-free Bareiss determinant."""
    work = [row[:] for row in matrix]
    n = len(work)
    if n == 0:
        return 1
    sign = 1
    previous = 1
    for column in range(n - 1):
        pivot = next((row for row in range(column, n) if work[row][column]), None)
        if pivot is None:
            return 0
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            sign *= -1
        pivot_value = work[column][column]
        for row in range(column + 1, n):
            for index in range(column + 1, n):
                work[row][index] = (
                    work[row][index] * pivot_value
                    - work[row][column] * work[column][index]
                ) // previous
        previous = pivot_value
        for row in range(column + 1, n):
            work[row][column] = 0
    return sign * work[-1][-1]


def smith_invariants_small(matrix: list[list[int]]) -> tuple[int, ...]:
    n = len(matrix)
    divisors = [1]
    rows = range(n)
    columns = range(n)
    for size in range(1, n + 1):
        content = 0
        for row_set in combinations(rows, size):
            for column_set in combinations(columns, size):
                minor = [[matrix[i][j] for j in column_set] for i in row_set]
                content = gcd(content, abs(determinant(minor)))
                if content == 1:
                    break
            if content == 1:
                break
        divisors.append(content)
    return tuple(divisors[k] // divisors[k - 1] for k in range(1, n + 1))


def check_hasse_determinants_and_smith() -> None:
    expected_smith = {
        (2, 2): (1, 1, 1, 1),
        (2, 3): (1, 1, 1, 1, 1, 1),
        (3, 2): (1, 1, 1, 1, 4, 4),
    }
    for (nodes, multiplicity), expected in expected_smith.items():
        matrix = hasse_matrix(nodes, multiplicity)
        det = abs(determinant(matrix))
        predicted = superfactorial(nodes) ** (multiplicity * multiplicity)
        assert det == predicted, (nodes, multiplicity, det, predicted)
        assert smith_invariants_small(matrix) == expected


def check_local_valuation_formula() -> None:
    for t in range(1, 25):
        value = superfactorial(t)
        for prime in (2, 3, 5, 7, 11, 13, 17, 19, 23):
            assert vp(value, prime) == vp_superfactorial_formula(t, prime)


def owner_values(r: int, s: int) -> tuple[int, int, int]:
    n = r * s
    universal = superfactorial(n)
    hasse_two_side = superfactorial(s) ** (2 * r * r)
    ordinary_two_side = (
        superfactorial(r) ** (2 * s) * hasse_two_side
    )
    return universal, hasse_two_side, ordinary_two_side


def check_owner_counterexamples() -> None:
    assert owner_values(2, 2) == (12, 1, 1)
    assert owner_values(3, 2) == (34560, 1, 16)
    assert owner_values(2, 3) == (34560, 256, 256)

    # The (2,3) coincidence at p=2 does not extend to p=3 or p=5.
    universal, hasse, ordinary = owner_values(2, 3)
    assert vp(universal, 2) == vp(hasse, 2) == vp(ordinary, 2) == 8
    assert vp(universal, 3) == 3 and vp(hasse, 3) == 0
    assert vp(universal, 5) == 1 and vp(hasse, 5) == 0


def shuffle_valuation(r: int, s: int, R: int, H: int, prime: int) -> int:
    assert r * s == R * H
    n = r * s
    return (
        vp_superfactorial_formula(n, prime)
        - R * vp_superfactorial_formula(H, prime)
        - s * vp_superfactorial_formula(r, prime)
        - H * H * vp_superfactorial_formula(R, prime)
        - r * r * vp_superfactorial_formula(s, prime)
    )


def check_naive_shuffle_index_failure() -> None:
    # Original square geometry R=s, H=r.  A negative valuation proves that
    # the proposed quotient is a fractional ideal, not an integer index.
    assert shuffle_valuation(9, 3, 3, 9, 2) == -9
    assert shuffle_valuation(3, 3, 3, 3, 2) < 0

    # Some small cases are integral; this does not provide a chain-map owner.
    assert all(shuffle_valuation(2, 3, 3, 2, p) >= 0 for p in (2, 3, 5))


def check_budget() -> None:
    from fractions import Fraction

    r_exp = Fraction(6, 5)
    s_exp = Fraction(3, 5)
    residual = 2 * (r_exp + s_exp)
    allowance = Fraction(52, 15)
    ordinary_hasse_comparison = 2 * r_exp + s_exp
    assert residual == Fraction(18, 5) > allowance
    assert ordinary_hasse_comparison == 3 < allowance


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "HCIZ_UNIVERSAL_FACTORIAL_IDEAL:                    (F_n)",
        "FINITE_HASSE_TOP_EXTERIOR_IDEAL_PER_SIDE:          (F_s^(r^2))",
        "FINITE_TWO_SIDE_IDEAL_ALREADY_IN_HCIZ_NUMERATOR:   TRUE",
        "EXISTING_DELTA_SATURATED_EDGE_HAS_RANK_N_OWNER:    FALSE",
        "EXACT_F_N_SAME_OBJECT_CANCELLATION:                FALSE_FOR_EXISTING_OBJECTS",
        "NAIVE_CONFLUENT_SHUFFLE_QUOTIENT_INTEGER:           FALSE",
        "SIGNED_SHUFFLE_DIVISOR_CANDIDATE:                   WELL_DEFINED_BUT_UNATTACHED",
        "HCIZ_RESIDUAL_INVERSE_EXPONENT:                    18/5",
        "HCIZ_RESIDUAL_WITHIN_52_OVER_15:                   FALSE",
        "BI_CONFLUENT_HCIZ_OWNER_SPLIT:                     OPEN",
        "SCHANUEL_PROVED:                                   FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_hasse_determinants_and_smith()
    check_local_valuation_formula()
    check_owner_counterexamples()
    check_naive_shuffle_index_failure()
    check_budget()
    check_report_contract()
    print("BI_CONFLUENT_HCIZ_FACTORIAL_OWNER_SPLIT_AUDIT=PASS")
    print("FINITE_HASSE_IDEAL=ALREADY_HCIZ_NUMERATOR")
    print("EXISTING_SAME_OBJECT_F_N_CANCELLATION=FALSE")
    print("NAIVE_CONFLUENT_SHUFFLE_QUOTIENT_INTEGER=FALSE")
    print("SIGNED_SHUFFLE_DIVISOR=WELL_DEFINED_BUT_UNATTACHED")
    print("HCIZ_RESIDUAL_INVERSE_EXPONENT=18/5")
    print("BI_CONFLUENT_HCIZ_OWNER_SPLIT=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
