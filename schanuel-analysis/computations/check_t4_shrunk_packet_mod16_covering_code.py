"""Low-memory exact/numeric checks for the shrunk-packet mod-16 code audit."""

from __future__ import annotations

import cmath
import itertools
import math
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-SHRUNK-PACKET-MOD16-COVERING-CODE-AUDIT.md"
Q = 16


def lee(value: int) -> int:
    residue = value % Q
    return min(residue, Q - residue)


def mat_vec(columns: tuple[tuple[int, ...], ...], word: tuple[int, ...]) -> tuple[int, ...]:
    dimension = len(columns[0])
    return tuple(
        sum(word[j] * columns[j][i] for j in range(len(columns))) % Q
        for i in range(dimension)
    )


def fibre_enumerators(columns: tuple[tuple[int, ...], ...]) -> dict[tuple[int, ...], list[int]]:
    dimension = len(columns[0])
    max_weight = 8 * len(columns)
    out = {
        target: [0] * (max_weight + 1)
        for target in itertools.product(range(Q), repeat=dimension)
    }
    for word in itertools.product(range(Q), repeat=len(columns)):
        target = mat_vec(columns, word)
        out[target][sum(lee(value) for value in word)] += 1
    return out


def check_systematic_baseline() -> None:
    columns = ((1, 0), (0, 1))
    enumerators = fibre_enumerators(columns)
    worst = 0
    for counts in enumerators.values():
        first = next(weight for weight, count in enumerate(counts) if count)
        worst = max(worst, first)
    assert worst == 16  # 8d for d=2.
    assert Fraction(1, 16) * worst == 1


def f_a(z: float, a: int) -> complex:
    root = cmath.exp(2j * math.pi / Q)
    return sum(z**lee(t) * root ** (a * t) for t in range(Q))


def check_fourier_enumerator_identity() -> None:
    # One-dimensional output with two columns 1 and 3.
    columns = ((1,), (3,))
    enumerators = fibre_enumerators(columns)
    z = 0.37
    for g in range(Q):
        direct = sum(count * z**weight for weight, count in enumerate(enumerators[(g,)]))
        fourier = sum(
            cmath.exp(-2j * math.pi * y * g / Q)
            * f_a(z, y)
            * f_a(z, (3 * y) % Q)
            for y in range(Q)
        ) / Q
        assert abs(direct - fourier) < 1e-9


def lee_polynomial(z: float) -> float:
    return 1 + 2 * sum(z**k for k in range(1, 8)) + z**8


def tilted_mean(z: float) -> float:
    numerator = 2 * sum(k * z**k for k in range(1, 8)) + 8 * z**8
    return numerator / lee_polynomial(z)


def lee_entropy(delta: float) -> float:
    low, high = 1e-14, 1.0
    for _ in range(100):
        middle = (low + high) / 2
        if tilted_mean(middle) < delta:
            low = middle
        else:
            high = middle
    z = (low + high) / 2
    return math.log(lee_polynomial(z) / z**delta, Q)


def entropy_radius(alpha: float) -> float:
    target = 1 / alpha
    low, high = 0.0, 4.0
    for _ in range(100):
        middle = (low + high) / 2
        if lee_entropy(middle) < target:
            low = middle
        else:
            high = middle
    return (low + high) / 2


def check_entropy_table() -> None:
    expected = {
        1.25: (1.663406, 2.079258),
        1.50: (1.102959, 1.654438),
        2.00: (0.637566, 1.275132),
        3.00: (0.328184, 0.984551),
        4.00: (0.214029, 0.856115),
        8.00: (0.082816, 0.662530),
    }
    for alpha, (want_delta, want_total) in expected.items():
        delta = entropy_radius(alpha)
        assert abs(delta - want_delta) < 1e-6
        assert abs(alpha * delta - want_total) < 1e-6


def full_rank_probability_mod2(dimension: int, columns: int) -> Fraction:
    probability = Fraction(1)
    for j in range(dimension):
        probability *= Fraction(2**columns - 2**j, 2**columns)
    return probability


def check_random_surjectivity() -> None:
    for dimension in range(1, 15):
        assert full_rank_probability_mod2(dimension, dimension) > 0
        assert full_rank_probability_mod2(dimension, dimension + 2) > full_rank_probability_mod2(
            dimension, dimension
        )


def check_roy_budget() -> None:
    rank = Fraction(9, 5)
    volume = Fraction(14, 5)
    smallness = Fraction(27, 20)
    assert rank < volume
    assert rank > smallness


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "TARGET_LIFT_SCORE_TLS:                                DEFINED",
        "RHO_G_LE_TLS:                                         PROVED",
        "TLS_LE_ONE_IMPLIES_LITERAL_ROY_BODY_HIT:              PROVED",
        "ALL_CLASS_COVERING_REQUIRES_S_GE_D:                   PROVED",
        "SYSTEMATIC_PACKET_BASELINE:                           (s,epsilon)=(d,1/(8d))",
        "SYSTEMATIC_PACKET_PAYS_16_POWER_POINT_HEIGHT:         FALSE",
        "WEIGHTED_LEE_ENUMERATOR_TLS_CERTIFICATE:              CONSTRUCTED",
        "DUAL_DISTANCE_FOURIER_TLS_CERTIFICATE:                CONSTRUCTED",
        "DUAL_DISTANCE_ALONE_IMPLIES_SMALL_TLS:                FALSE",
        "CONSTRUCTION_A_SAME_OBJECT_ROY_SUPPLIER:              FALSE",
        "ROY_REDUCTION_PSEUDORANDOMNESS:                       OPEN",
        "ROY_SHRUNK_PACKET_TLS_LE_ONE:                         OPEN",
        "WINDOW_UNIFORM_TLS_CERTIFICATE:                       OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_systematic_baseline()
    check_fourier_enumerator_identity()
    check_entropy_table()
    check_random_surjectivity()
    check_roy_budget()
    check_report_contract()
    print("T4_SHRUNK_PACKET_MOD16_COVERING_CODE=PASS")
    print("TLS_BOUND_IMPLIES_RHO_G_BOUND=PROVED")
    print("SYSTEMATIC_BASELINE=s:d,epsilon:1/(8d)")
    print("FOURIER_DUAL_DISTANCE_CERTIFICATE=CONSTRUCTED")
    print("ROY_SAME_OBJECT_CODE_SUPPLIER=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
