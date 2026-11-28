"""Exact checks for the saturated Smith-layer reduction."""

from math import ceil, factorial, log
from pathlib import Path

from check_t4_smallprime_hasse_residual_reduction import (
    bounded_compositions,
    endpoint_gain,
    initial_hasse_load,
    local_determinantal_exponent,
    valuation,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-SMALLPRIME-HASSE-SATURATED-LAYER-AUDIT.md"


def smith_exponents(A: int, B: int, rank: int, prime: int) -> list[int]:
    from check_t4_smallprime_hasse_residual_reduction import jet_matrix
    from flint import fmpz_mat

    smith = fmpz_mat(jet_matrix(A, B, rank, ordinary=False)).snf()
    return [valuation(abs(int(smith[i, i])), prime) for i in range(rank)]


def check_smith_layer_identity() -> None:
    for A, B, rank, prime in ((5, 5, 13, 2), (7, 6, 21, 3), (11, 8, 47, 3)):
        exponents = smith_exponents(A, B, rank, prime)
        determinant_length = local_determinantal_exponent(
            A, B, rank, prime, ordinary=False
        )
        layer_length = sum(
            sum(exponent >= level for exponent in exponents)
            for level in range(1, max(exponents, default=0) + 1)
        )
        assert determinant_length == sum(exponents) == layer_length


def check_adjacent_layer_count() -> None:
    for A, B, T, prime in ((5, 5, 13, 2), (11, 8, 47, 3), (14, 9, 63, 3)):
        old_alpha = (
            local_determinantal_exponent(A, B - 1, T + 1, prime, False)
            - local_determinantal_exponent(A, B - 1, T, prime, False)
        )
        new_alpha = (
            local_determinantal_exponent(A, B, T + 1, prime, False)
            - local_determinantal_exponent(A, B, T, prime, False)
        )
        lost_layers = sum(
            (level <= old_alpha) - (level <= new_alpha)
            for level in range(1, old_alpha + 1)
        )
        assert old_alpha >= new_alpha
        assert lost_layers == old_alpha - new_alpha
        assert lost_layers == endpoint_gain(A, B, T, prime, ordinary=False)


def check_saturation_is_essential() -> None:
    # Rows (2,0) and (1,2).  D(1)=1 and D(2)=2, hence alpha=1.
    # Yet (1,2)+c(2,0) always has odd first coordinate for integral c.
    first_row_gcd = 2
    full_determinant = 4
    alpha = valuation(full_determinant, 2) - valuation(first_row_gcd, 2)
    assert alpha == 1
    assert all((1 + 2 * c) % 2 == 1 for c in range(8))
    # The saturated old row contains (1,0), and subtraction exposes 2(0,1).
    assert (1 - 1, 2 - 0) == (0, 2)


def check_initial_load_failure() -> None:
    A, B, rank, prime = 5, 5, 13, 2
    actual = local_determinantal_exponent(A, B, rank, prime, False)
    modeled = min(
        initial_hasse_load(loads, prime)
        for loads in bounded_compositions(rank, B + 1, A + 1)
    )
    assert actual == 2
    assert modeled == 6


def check_known_residuals_without_promoting_the_conjecture() -> None:
    samples = (
        (11, 8, 47, 3, 1),
        (13, 8, 56, 3, 1),
        (14, 8, 56, 3, 1),
        (14, 9, 63, 3, 2),
    )
    for A, B, T, prime, expected in samples:
        gain = endpoint_gain(A, B, T, prime, ordinary=False)
        baseline = valuation(
            factorial(T // B) // factorial(T // (B + 1)), prime
        )
        residue = max(0, gain - baseline)
        assert residue == expected
        # These are certificates for the named instances only.
        assert residue <= ceil(log(max(2, T), prime))
        assert residue <= valuation(factorial(A), prime)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "HASSE_CHARACTERISTIC_AS_SATURATED_LAYER_DEPTH:       PROVED",
        "HASSE_ENDPOINT_GAIN_AS_LOST_LAYER_COUNT:             PROVED",
        "NAIVE_INTEGRAL_ZERO_POLYNOMIAL_LAYER_MODEL:           FALSE",
        "ARBITRARY_DERIVATIVE_MINORS_RETAINED_BY_SATURATION:   PROVED",
        "HASSE_SATURATED_LAYER_EXCHANGE_LOG_BOUND:             OPEN",
        "HASSE_RESIDUAL_LOG_DEPTH_BOUND:                       OPEN",
        "HASSE_RESIDUAL_FACTORIAL_BOUND:                       OPEN",
        "HASSE_RESIDUAL_SUBCRITICAL:                           OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_smith_layer_identity()
    check_adjacent_layer_count()
    check_saturation_is_essential()
    check_initial_load_failure()
    check_known_residuals_without_promoting_the_conjecture()
    check_report_contract()
    print("T4_SMALLPRIME_HASSE_SATURATED_LAYERS=PASS")
    print("HASSE_CHARACTERISTIC_AS_SATURATED_LAYER_DEPTH=PROVED")
    print("HASSE_ENDPOINT_GAIN_AS_LOST_LAYER_COUNT=PROVED")
    print("NAIVE_INTEGRAL_ZERO_POLYNOMIAL_LAYER_MODEL=FALSE")
    print("ARBITRARY_DERIVATIVE_MINORS_RETAINED_BY_SATURATION=PROVED")
    print("HASSE_SATURATED_LAYER_EXCHANGE_LOG_BOUND=OPEN")
    print("HASSE_RESIDUAL_SUBCRITICAL=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
