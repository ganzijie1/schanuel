"""Low-memory checks for FINITE-CUTOFF-FREA-STRICT-REDUCTION.md."""

from fractions import Fraction
from functools import lru_cache
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "FINITE-CUTOFF-FREA-STRICT-REDUCTION.md"


def valuation(value: int, prime: int) -> int:
    order = 0
    while value % prime == 0:
        value //= prime
        order += 1
    return order


def check_unbounded_adjacent_defect() -> None:
    # M_n=[[1,0],[p,p^n]], B_n=[p,p^n].
    for prime in (2, 3, 5):
        for n in (2, 4, 9):
            determinant = prime**n
            boundary_divisor = prime
            assert valuation(determinant, prime) == n
            assert valuation(boundary_divisor, prime) == 1
            assert valuation(determinant, prime) - valuation(
                boundary_divisor, prime
            ) == n - 1


def polynomial_mul(left: list[int], right: list[int]) -> list[int]:
    result = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            result[i + j] += x * y
    return result


def polynomial_power(base: list[int], exponent: int) -> list[int]:
    result = [1]
    for _ in range(exponent):
        result = polynomial_mul(result, base)
    return result


def falling(level: int, jet: int) -> int:
    result = 1
    for value in range(level - jet + 1, level + 1):
        result *= value
    return result


def additive_pieces(n: int, node_count: int) -> list[list[list[int]]]:
    # Rows are coefficients of 1,V,...,V^(2n-1). Columns are
    # (node,jet,epsilon). The level piece is the coefficient of p_level.
    pieces = [
        [[0 for _ in range(2 * n * node_count)] for _ in range(2 * n)]
        for _ in range(n)
    ]
    for level in range(n):
        for node in range(node_count):
            phi = [-node, 1, node]  # V + node*(V^2-1)
            for jet in range(n):
                if jet > level:
                    continue
                response = polynomial_power(phi, level - jet)
                scale = falling(level, jet)
                for epsilon in range(2):
                    column = (node * n + jet) * 2 + epsilon
                    for degree, coefficient in enumerate(response):
                        pieces[level][degree + epsilon][column] = scale * coefficient
    return pieces


def root_coefficient(n: int, columns: tuple[int, ...], node_count: int) -> int:
    pieces = additive_pieces(n, node_count)
    target = (2,) * n

    @lru_cache(maxsize=None)
    def dp(row: int, used: int, exponents: tuple[int, ...]) -> int:
        if row == 2 * n:
            return int(used == (1 << (2 * n)) - 1 and exponents == target)
        total = 0
        for position, column in enumerate(columns):
            if used >> position & 1:
                continue
            sign = -1 if ((used >> (position + 1)).bit_count() & 1) else 1
            for level in range(n):
                coefficient = pieces[level][row][column]
                if coefficient == 0 or exponents[level] == 2:
                    continue
                following = list(exponents)
                following[level] += 1
                total += sign * coefficient * dp(
                    row + 1, used | (1 << position), tuple(following)
                )
        return total

    return dp(0, 0, (0,) * n)


def check_root_charts() -> None:
    n = 4
    # The old balanced fixed-three-node prefix chart.
    balanced = tuple(
        (node * n + jet) * 2 + epsilon
        for node, count in ((1, 2), (2, 2))
        for epsilon in range(2)
        for jet in range(count)
    )
    assert root_coefficient(n, balanced, 3) == 0

    # One epsilon pair of zero jets at each of four nodes.
    growing = tuple(
        (node * n) * 2 + epsilon for node in range(n) for epsilon in range(2)
    )
    assert root_coefficient(n, growing, n) == 144


def check_parameter_budget() -> None:
    # Current epsilon family has u=1+3 epsilon/8 and epsilon<8/29.
    for epsilon in (Fraction(1, 100), Fraction(1, 10), Fraction(1, 4)):
        assert epsilon < Fraction(8, 29)
        u = 1 + 3 * epsilon / 8
        assert u < 2  # A^2 log A is supercritical when A=N^(1+o(1)).


def check_scope() -> None:
    text = REPORT.read_text(encoding="utf-8")
    anchors = [
        "FIXED-THREE-NODE ALL-RANK STRICTNESS      FALSE",
        "ACTUAL ROY-BOX UNIFORM EXTERIOR PACKING   OPEN",
        "ACTUAL REES z-SATURATION                  OPEN",
        "CONTROLLED COFACTOR-CHART REALIZATION     OPEN",
        "FINITE-CUTOFF FREA                        OPEN",
        "SCHANUEL                                  NOT CLAIMED",
        "Rees-strict adjacent cancellation lemma gives the same-object",
    ]
    for anchor in anchors:
        assert anchor in text, anchor


if __name__ == "__main__":
    check_unbounded_adjacent_defect()
    check_root_charts()
    check_parameter_budget()
    check_scope()
    print("FINITE_CUTOFF_FREA_STRICT_REDUCTION=PASS")
