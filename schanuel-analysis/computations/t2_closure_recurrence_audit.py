"""Recurrence certificates for the primitive Q-initial closure pairing.

The cached data are residues of the exact integer returned as
``primitive_plucker_pairing`` by ``t2_q_initial_state_transfer.audit``.
They were computed for 4 <= B <= 22.  The default audit is intentionally
small: it proves finite-interval nonexistence of specified recurrences by a
full-column-rank certificate over finite fields.  It does *not* claim that
the infinite sequence is non-holonomic.

Use ``--recompute`` to regenerate the residues from the exact rational
finite-state transfer.  That mode is substantially slower.
"""

from __future__ import annotations

import argparse
import contextlib
import io


B_VALUES = tuple(range(4, 23))

# Three independent reductions of the exact characteristic-zero integers.
# One prime already proves each exclusion; agreement of all three is a
# reproducibility check against accidental arithmetic or transcription error.
CACHED_RESIDUES = {
    1000003: (
        133640, 557395, 204933, 439060, 580741, 246575, 987526,
        418306, 192945, 657348, 935201, 218991, 971890, 691313,
        401365, 95982, 511735, 921709, 742638,
    ),
    1000033: (
        5444, 645862, 315224, 472413, 247348, 812603, 896123,
        280431, 201079, 138565, 104540, 888150, 950433, 649402,
        138264, 209099, 869555, 279894, 730432,
    ),
    1000037: (
        282058, 371185, 88769, 543780, 868444, 370819, 143790,
        733646, 179730, 746116, 914103, 60175, 298448, 186834,
        114755, 547172, 656555, 655135, 512966,
    ),
}


def rank_mod(matrix: list[list[int]], prime: int) -> int:
    """Return rank over F_prime using deterministic Gauss elimination."""
    if not matrix:
        return 0
    work = [[entry % prime for entry in row] for row in matrix]
    row_count = len(work)
    column_count = len(work[0])
    rank = 0
    for column in range(column_count):
        pivot = next(
            (row for row in range(rank, row_count) if work[row][column]),
            None,
        )
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        inverse = pow(work[rank][column], -1, prime)
        work[rank] = [(inverse * value) % prime for value in work[rank]]
        for row in range(row_count):
            if row == rank or not work[row][column]:
                continue
            multiple = work[row][column]
            work[row] = [
                (left - multiple * right) % prime
                for left, right in zip(work[row], work[rank])
            ]
        rank += 1
        if rank == column_count:
            break
    return rank


def recurrence_matrix(
    b_values: tuple[int, ...],
    residues_by_b: dict[int, int],
    order: int,
    degree: int,
    prime: int,
) -> list[list[int]]:
    """Evaluation matrix for sum_k P_k(B) a_(B+k*step) = 0.

    ``b_values`` is consecutive in the chosen subsequence, so this handles
    both step one and parity-separated step two without a separate formula.
    The coefficient columns are ordered by k and then by powers 0..degree.
    """
    rows = []
    for index in range(len(b_values) - order):
        base = b_values[index]
        row = []
        for offset in range(order + 1):
            term = residues_by_b[b_values[index + offset]]
            row.extend(
                term * pow(base, power, prime) % prime
                for power in range(degree + 1)
            )
        rows.append(row)
    return rows


# These are the largest degree tested for each order.  Lower degrees are
# submatrices, hence are excluded by the same full-rank certificate.
FRONTIERS = {
    "all": ((1, 8), (2, 4), (3, 3), (4, 2), (5, 1), (6, 0)),
    "even": ((1, 3), (2, 1), (3, 0)),
    "odd": ((1, 3), (2, 1), (3, 0)),
}


def subsequence(name: str) -> tuple[int, ...]:
    if name == "all":
        return B_VALUES
    parity = 0 if name == "even" else 1
    return tuple(value for value in B_VALUES if value % 2 == parity)


def audit_cached() -> None:
    for prime, residues in CACHED_RESIDUES.items():
        assert len(residues) == len(B_VALUES)
        residue_map = dict(zip(B_VALUES, residues))
        print(f"prime={prime}")
        for name, frontier in FRONTIERS.items():
            values = subsequence(name)
            for order, degree in frontier:
                matrix = recurrence_matrix(
                    values, residue_map, order, degree, prime
                )
                columns = (order + 1) * (degree + 1)
                rank = rank_mod(matrix, prime)
                assert rank == columns
                print(
                    f"  {name:4s} order={order} degree<={degree}: "
                    f"rank={rank}/{columns}, equations={len(matrix)}"
                )


def recompute(start: int, stop: int) -> None:
    from t2_q_initial_state_transfer import audit

    if start < B_VALUES[0] or stop > B_VALUES[-1] or start > stop:
        raise ValueError("recompute range must lie in 4..22")
    for b_value in range(start, stop + 1):
        # The underlying audit prints a large integer; suppress it here and
        # report only independently useful modular fingerprints.
        with contextlib.redirect_stdout(io.StringIO()):
            result = audit(b_value)
        pairing = result["primitive_plucker_pairing"]
        fingerprints = {
            prime: pairing % prime for prime in CACHED_RESIDUES
        }
        expected = {
            prime: residues[B_VALUES.index(b_value)]
            for prime, residues in CACHED_RESIDUES.items()
        }
        assert fingerprints == expected
        print(
            f"B={b_value}: sign={'+' if pairing > 0 else '-'}, "
            f"digits={len(str(abs(pairing)))}, residues={fingerprints}"
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--recompute",
        nargs=2,
        type=int,
        metavar=("START", "STOP"),
        help="slowly regenerate cached residues from the exact transfer",
    )
    arguments = parser.parse_args()
    if arguments.recompute:
        recompute(*arguments.recompute)
    else:
        audit_cached()
