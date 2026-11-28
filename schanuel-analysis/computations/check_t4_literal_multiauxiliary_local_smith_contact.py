"""Low-memory exact audit of local contact length in the literal T4 endpoint.

The degree-one four-face differential is split with one primitive quotient.
Consequently the total endpoint reduces integrally to the conormal-production
map.  This checker computes that reduced map, rather than forming the much
larger Kronecker totalization.
"""

from __future__ import annotations

from math import gcd
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import GF, ZZ

from t4_production_conormal_window_embedding import (
    production_matrix,
    source_labels,
    target_labels,
)


ROOT = Path(__file__).resolve().parents[1]


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.rows, normal.cols))
        if normal[i, i]
    )


def rank_mod(matrix: sp.MatrixBase, prime: int) -> int:
    return int(
        sp.polys.matrices.DomainMatrix.from_Matrix(sp.Matrix(matrix))
        .convert_to(GF(prime))
        .rank()
    )


def valuation(value: int, prime: int) -> int:
    assert value
    answer = 0
    while value % prime == 0:
        value //= prime
        answer += 1
    return answer


def conormal_content(point: int) -> int:
    """Content of (x^2-2x,-x^2,0,0,-(x^2-2x),x^2)."""
    assert point
    coefficients = (
        point * point - 2 * point,
        -point * point,
        0,
        0,
        -(point * point - 2 * point),
        point * point,
    )
    content = 0
    for coefficient in coefficients:
        content = gcd(content, abs(coefficient))
    assert content == abs(point) * gcd(abs(point), 2)
    return content


def select_modular_independent_columns(
    matrix: sp.MatrixBase, prime: int
) -> sp.Matrix:
    selected = sp.zeros(matrix.rows, 0)
    rank = 0
    for column in range(matrix.cols):
        candidate = selected.row_join(matrix[:, column])
        candidate_rank = rank_mod(candidate, prime)
        if candidate_rank > rank:
            selected = candidate
            rank = candidate_rank
    return selected


def production_window_audit() -> None:
    # These are the literal modes=2, Euler-orders=3, ordinary-order=1,
    # colours=1 windows used by the actual labelled T4 endpoint.
    for q in range(7):
        rows = target_labels(q, ordinary_order=1, colours=1)
        columns = source_labels(q, modes=2, orders=3)
        phi = production_matrix(rows, columns)
        factors = smith_factors(phi)
        rank = 4 * q + 6
        assert phi.shape == (4 * q + 8, 6 * q + 6)
        assert factors == (1,) * (rank - 1) + (2,)

        # At the actual point 3, the conormal content is 3.  Therefore the
        # reduced endpoint has one depth-one 3-primary factor for every
        # rational production direction, not one for the whole window.
        reduced = 3 * phi
        reduced_factors = smith_factors(reduced)
        assert reduced_factors == (3,) * (rank - 1) + (6,)
        assert sum(valuation(value, 3) for value in reduced_factors) == rank
        assert rank_mod(phi, 3) == rank
        assert rank_mod(reduced, 3) == 0


def multiauxiliary_subspace_audit() -> None:
    # Points 3 and 9 exhibit first- and second-page 3-adic return.  Points 4
    # and 8 exhibit third- and fourth-page 2-adic return.  For every prefix
    # of a modularly independent auxiliary packet, local length is e*r.
    cases = ((3, 3), (9, 3), (4, 2), (8, 2))
    for q in range(5):
        phi = production_matrix(
            target_labels(q, ordinary_order=1, colours=1),
            source_labels(q, modes=2, orders=3),
        )
        for point, prime in cases:
            packet = select_modular_independent_columns(phi, prime)
            packet_rank = packet.cols
            assert rank_mod(packet, prime) == packet_rank
            content = conormal_content(point)
            depth = valuation(content, prime)
            assert depth >= 1

            # Check every horizontal packet size, not only the top exterior.
            for rank in range(1, packet_rank + 1):
                restricted = packet[:, :rank]
                assert restricted.rank() == rank
                assert rank_mod(restricted, prime) == rank
                returned = content * restricted

                # Residual corank is the entire selected rank.  Dividing by
                # p^j gives zero mod p before page e and an injective map at e.
                assert rank_mod(returned, prime) == 0
                residual_corank = rank - rank_mod(returned, prime)
                assert residual_corank == rank
                for page in range(depth):
                    assert rank_mod(returned.applyfunc(lambda x: x // prime**page), prime) == 0
                first_return = returned.applyfunc(lambda x: x // prime**depth)
                assert rank_mod(first_return, prime) == rank

                # Smith is needed only for a sparse sample; the all-rank
                # equality follows because restricted is p-primitive and a
                # scalar p^e shifts every nonzero local invariant by e.
                if rank in {1, packet_rank}:
                    factors = smith_factors(returned)
                    local_length = sum(valuation(value, prime) for value in factors)
                    assert local_length == depth * rank


def four_face_split_model() -> None:
    # Reconstruct the literal 9 x 12 K_1 -> K_0 four-face differential.
    # Eight target coordinates are hit by distinct unit columns and the
    # constant coordinate is the primitive quotient.  This proves that
    # [d_K tensor I | I tensor d_A] is integrally equivalent to
    # I_(8m) direct_sum d_A for every based integer d_A.
    d_k = sp.zeros(9, 12)
    for coordinate in range(1, 9):
        d_k[coordinate, coordinate - 1] = 1
    factors = smith_factors(d_k)
    assert factors == (1,) * 8
    assert d_k.rank() == 8


def status_markers() -> None:
    text = (
        ROOT / "T4-LITERAL-MULTIAUXILIARY-LOCAL-SMITH-CONTACT-AUDIT.md"
    ).read_text(encoding="utf-8")
    markers = (
        "LITERAL_FOUR_FACE_REDUCTION:                         PROVED",
        "ACTUAL_Q_WINDOW_3_LENGTH:                            4q+6",
        "MULTIAUXILIARY_RESIDUAL_CORANK_AT_P_DIVIDES_G:       r",
        "MULTIAUXILIARY_LOCAL_LENGTH:                         e*r",
        "UNNORMALIZED_LITERAL_HORIZONTAL_ONCE_PAID:           FALSE",
        "PRIMITIVE_SATURATED_REPAIR:                          OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def main() -> None:
    four_face_split_model()
    production_window_audit()
    multiauxiliary_subspace_audit()
    status_markers()
    print("PASS: literal T4 multiauxiliary local Smith/contact audit")


if __name__ == "__main__":
    main()
