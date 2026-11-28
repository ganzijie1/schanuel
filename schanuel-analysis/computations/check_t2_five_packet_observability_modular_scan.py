"""Low-memory modular audit of the T2 five-packet observability determinant.

The default verifies the frozen residue certificates and their finite Ore
rank consequences.  ``--deep`` recomputes every residue one B at a time and
clears the rational transfer caches between values.
"""

from __future__ import annotations

import argparse
import gc
import re
from pathlib import Path

import sympy as sp
from sympy.polys.domains import GF
from sympy.polys.matrices import DomainMatrix

from check_t2_b_plus_two_augmented_transfer import (
    augmented_connection,
    regular_step,
    top_graph,
    top_matrix,
)
from check_t2_central_five_packet_observability import pulled_packets


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T2-FIVE-PACKET-OBSERVABILITY-MODULAR-CASORATIAN-AUDIT.md"
PRIMES = (1000003, 1000033)

OBSERVABILITY_RESIDUES = {
    1000003: (819433, 20128, 109203, 275602, 597113, 362441, 736602,
              846661, 453582, 396708, 117690, 991846, 349297, 664105),
    1000033: (731712, 578652, 42694, 536862, 650719, 623429, 389658,
              826699, 483568, 941394, 822414, 854869, 680779, 106381),
}

CONNECTION_RESIDUES = {
    1000003: (434772, 349694, 474432, 942476, 784784, 73456,
              489012, 597539, 74119, 282641, 535348, 247012),
    1000033: (519140, 434871, 435026, 506793, 437881, 819883,
              569290, 835757, 227142, 543589, 773368, 619598),
}


def rational_matrix_mod(matrix: sp.Matrix, prime: int) -> sp.Matrix:
    def reduce(value: sp.Rational) -> int:
        numerator, denominator = value.as_numer_denom()
        return (int(numerator) % prime) * pow(int(denominator) % prime,
                                              -1, prime) % prime
    return matrix.applyfunc(reduce)


def determinant_mod(matrix: sp.Matrix, prime: int) -> int:
    reduced = rational_matrix_mod(matrix, prime)
    return int(reduced.det(method="domain-ge")) % prime


def ore_matrix(values: list[int], parameters: list[int], order: int,
               degree: int, prime: int) -> DomainMatrix:
    rows = [
        [
            values[start + shift] * pow(parameters[start], power, prime)
            % prime
            for shift in range(order + 1)
            for power in range(degree + 1)
        ]
        for start in range(len(values) - order)
    ]
    return DomainMatrix.from_list(rows, GF(prime))


def assert_full_column_rank(values: list[int], parameters: list[int],
                            boxes: tuple[tuple[int, int], ...],
                            prime: int) -> None:
    for order, degree in boxes:
        matrix = ore_matrix(values, parameters, order, degree, prime)
        assert matrix.shape[0] >= matrix.shape[1]
        assert matrix.rank() == matrix.shape[1]


def clear_transfer_caches() -> None:
    top_matrix.cache_clear()
    top_graph.cache_clear()
    regular_step.cache_clear()
    gc.collect()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--deep", action="store_true")
    args = parser.parse_args()

    text = REPORT.read_text(encoding="utf-8")
    flat = re.sub(r"\s+", " ", text)
    for anchor in (
        "FINITE NONZERO THROUGH B=18; ALL-B OBSERVABILITY: OPEN",
        "not a proof by interpolation",
        "UniformFivePacketObservability",
        "no first zero occurs in the certified window",
    ):
        assert anchor in flat

    assert all(value for values in OBSERVABILITY_RESIDUES.values()
               for value in values)
    assert all(value for values in CONNECTION_RESIDUES.values()
               for value in values)

    if args.deep:
        observed = {prime: [] for prime in PRIMES}
        connections = {prime: [] for prime in PRIMES}
        for B in range(5, 19):
            observability, _ = pulled_packets(B, 5)
            for prime in PRIMES:
                observed[prime].append(determinant_mod(observability, prime))
            if B <= 16:
                connection = augmented_connection(B)
                for prime in PRIMES:
                    connections[prime].append(determinant_mod(connection, prime))
            del observability
            if B <= 16:
                del connection
            clear_transfer_caches()
        assert {p: tuple(v) for p, v in observed.items()} == OBSERVABILITY_RESIDUES
        assert {p: tuple(v) for p, v in connections.items()} == CONNECTION_RESIDUES

    # Separate odd and even subsequences each contain seven observations.
    # These are exact finite nonexistence certificates for the displayed
    # homogeneous Ore boxes, not a non-holonomicity claim.
    observability_boxes = ((1, 0), (1, 1), (1, 2),
                           (2, 0), (3, 0))
    transition_boxes = ((1, 0), (1, 1), (2, 0))
    for prime in PRIMES:
        q = list(OBSERVABILITY_RESIDUES[prime])
        c = list(CONNECTION_RESIDUES[prime])
        transition = [
            q[index + 2] * c[index] * pow(q[index], -1, prime) % prime
            for index in range(12)
        ]
        for offset in (0, 1):
            q_branch = q[offset::2]
            q_parameters = [(5 + offset + 2 * k) // 2
                            for k in range(len(q_branch))]
            assert_full_column_rank(q_branch, q_parameters,
                                    observability_boxes, prime)

            t_branch = transition[offset::2]
            t_parameters = [(5 + offset + 2 * k) // 2
                            for k in range(len(t_branch))]
            assert_full_column_rank(t_branch, t_parameters,
                                    transition_boxes, prime)

    print({
        "certified_B_window": (5, 18),
        "samples_per_parity": 7,
        "primes": PRIMES,
        "all_observability_residues_nonzero": True,
        "observability_Ore_boxes_full_column_rank": 20,
        "zero_curvature_ratio_Ore_boxes_full_column_rank": 12,
        "deep_residues_recomputed": args.deep,
        "all_B_observability_proved": False,
        "T2_FIVE_PACKET_MODULAR_CASORATIAN_AUDIT": "PASS",
    })


if __name__ == "__main__":
    main()
