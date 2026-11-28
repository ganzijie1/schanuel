"""Search for counterexamples to the saturated-layer exchange log bound.

This is an exploratory scanner, not a proof checker.  It computes adjacent
Hasse characteristic exponents by sequentially saturating the row space over
Z_p.  Small instances are first checked against exact integer Smith forms.
"""

from __future__ import annotations

import argparse
from math import comb
from time import perf_counter

from check_t4_smallprime_hasse_residual_reduction import (
    characteristic_exponent,
    valuation,
)


def primes_through(limit: int) -> list[int]:
    result = []
    for candidate in range(2, limit + 1):
        if all(candidate % prime for prime in result if prime * prime <= candidate):
            result.append(candidate)
    return result


def ceil_log(value: int, prime: int) -> int:
    exponent = 0
    power = 1
    while power < max(2, value):
        exponent += 1
        power *= prime
    return exponent


def factorial_quotient_valuation(r: int, s: int, prime: int) -> int:
    result = 0
    power = prime
    while power <= r:
        result += r // power - s // power
        power *= prime
    return result


def _hasse_row(
    degree: int, derivative_count: int, node_count: int, modulus: int
) -> list[int]:
    return [
        0
        if derivative > degree
        else comb(degree, derivative)
        * pow(node, degree - derivative, modulus)
        % modulus
        for node in range(node_count)
        for derivative in range(derivative_count)
    ]


def saturated_characteristic_exponents(
    A: int,
    endpoint: int,
    max_degree: int,
    prime: int,
    initial_precision: int | None = None,
) -> list[int]:
    """Return alpha_E(n), 0 <= n <= max_degree, by DVR row saturation.

    At each step the old saturated row space has a unit-pivot echelon basis.
    Reducing the next Hasse row against it leaves a residual whose coordinate
    content is p**alpha.  Dividing by that content adjoins the primitive row.

    Finite p-adic precision drops by alpha at every division.  If it becomes
    insufficient, the whole calculation is restarted at twice the precision.
    Every returned valuation is therefore below the rigorously retained
    precision, rather than inferred from a zero residue.
    """

    derivative_count = min(A + 1, max_degree + 1)
    node_count = endpoint + 1
    precision = initial_precision or max(32, 4 * (max_degree + 1))

    while True:
        remaining_precision = precision
        modulus = prime**remaining_precision
        basis: list[list[int]] = []
        pivots: list[int] = []
        exponents: list[int] = []
        sufficient = True

        for degree in range(max_degree + 1):
            row = _hasse_row(degree, derivative_count, node_count, modulus)
            for basis_row, pivot in zip(basis, pivots):
                coefficient = row[pivot]
                if coefficient:
                    row = [
                        (entry - coefficient * old_entry) % modulus
                        for entry, old_entry in zip(row, basis_row)
                    ]

            alpha = min(
                (valuation(entry, prime) for entry in row if entry),
                default=remaining_precision,
            )
            if alpha >= remaining_precision:
                sufficient = False
                break
            exponents.append(alpha)

            remaining_precision -= alpha
            if remaining_precision <= 0:
                sufficient = False
                break
            new_modulus = prime**remaining_precision
            prime_power = prime**alpha
            row = [(entry // prime_power) % new_modulus for entry in row]
            pivot = next(index for index, entry in enumerate(row) if entry % prime)
            inverse = pow(row[pivot], -1, new_modulus)
            row = [(entry * inverse) % new_modulus for entry in row]
            basis = [
                [entry % new_modulus for entry in basis_row]
                for basis_row in basis
            ]
            basis.append(row)
            pivots.append(pivot)
            modulus = new_modulus

        if sufficient:
            return exponents
        precision *= 2


def validate_against_smith() -> None:
    samples = (
        (2, 3, 5, 2),
        (3, 4, 8, 3),
        (5, 5, 13, 2),
        (7, 6, 21, 3),
        (11, 8, 47, 3),
    )
    for A, endpoint, degree, prime in samples:
        local = saturated_characteristic_exponents(A, endpoint, degree, prime)[degree]
        smith = characteristic_exponent(A, endpoint, degree, prime, ordinary=False)
        assert local == smith, (A, endpoint, degree, prime, local, smith)


def scan(max_A: int, max_B: int) -> None:
    tested = 0
    families = 0
    best: tuple[int, int, int, int, int, int, int, int] | None = None
    started = perf_counter()

    for A in range(1, max_A + 1):
        q = A + 1
        for B in range(2, max_B + 1):
            max_degree = q * B // 2
            if max_degree < 2:
                continue
            for prime in primes_through(B):
                families += 1
                old = saturated_characteristic_exponents(
                    A, B - 1, max_degree, prime
                )
                new = saturated_characteristic_exponents(A, B, max_degree, prime)
                for T in range(2, max_degree + 1):
                    # This is exactly q >= 2 ceil(T/B), without floating point.
                    if q < 2 * ((T + B - 1) // B):
                        continue
                    gain = old[T] - new[T]
                    assert gain >= 0, (A, B, T, prime, old[T], new[T])
                    baseline = factorial_quotient_valuation(T // B, T // (B + 1), prime)
                    logarithmic = ceil_log(T, prime)
                    margin = baseline + logarithmic - gain
                    tested += 1
                    record = (margin, A, B, T, prime, old[T], new[T], baseline)
                    if best is None or record < best:
                        best = record
                    if margin < 0:
                        print(
                            "COUNTEREXAMPLE",
                            f"A={A}",
                            f"B={B}",
                            f"T={T}",
                            f"p={prime}",
                            f"alpha_minus={old[T]}",
                            f"alpha_plus={new[T]}",
                            f"baseline={baseline}",
                            f"ceil_log={logarithmic}",
                            f"defect={-margin}",
                            flush=True,
                        )
                        return

        print(
            f"PROGRESS A={A}/{max_A} families={families} instances={tested} "
            f"best={best} seconds={perf_counter() - started:.2f}",
            flush=True,
        )

    print("NO_COUNTEREXAMPLE_FOUND")
    print(f"RANGE A<=${max_A} B<=${max_B}".replace("$", ""))
    print(f"FAMILIES={families}")
    print(f"INSTANCES={tested}")
    print(f"BEST_MARGIN_RECORD={best}")
    print(f"SECONDS={perf_counter() - started:.2f}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-A", type=int, default=14)
    parser.add_argument("--max-B", type=int, default=10)
    args = parser.parse_args()
    validate_against_smith()
    print("DVR_SATURATION_SMITH_CROSSCHECK=PASS", flush=True)
    scan(args.max_A, args.max_B)


if __name__ == "__main__":
    main()
