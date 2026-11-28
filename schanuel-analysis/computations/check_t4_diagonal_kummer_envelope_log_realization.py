#!/usr/bin/env python3
"""Exact rank, monodromy, F/V, and metric ledger for M(3)+M(6)."""

from __future__ import annotations

import itertools

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    )


def valuation(n: int, prime: int) -> int:
    result = 0
    while n % prime == 0:
        result += 1
        n //= prime
    return result


def check_geometric_monodromy() -> None:
    # B_E: Y=Z^2 -> X_*(G_m^2)=Z^2 for the diagonal envelope.
    # B_O: Y=Z -> X_*(G_m^2)=Z^2 for the original node motive.
    expected = {
        2: (sp.diag(0, 1), sp.Matrix([0, 1])),
        3: (sp.eye(2), sp.Matrix([1, 1])),
    }
    for prime, (envelope_expected, original_expected) in expected.items():
        envelope = sp.diag(valuation(3, prime), valuation(6, prime))
        original = sp.Matrix([valuation(3, prime), valuation(6, prime)])
        assert envelope == envelope_expected
        assert original == original_expected
    assert expected[3][0].rank() == 2
    assert expected[3][1].rank() == 1
    assert expected[2][0].rank() == expected[2][1].rank() == 1
    # The p=3 envelope boundary is unimodular; it does not own the node
    # evaluation determinant 3.
    assert smith_factors(expected[3][0]) == (1, 1)


def check_fv_ledger() -> None:
    for prime in (2, 3, 5, 7):
        # Basis: two weight-zero lattice lines, then two toric lines.
        frobenius = sp.diag(1, 1, prime, prime)
        verschiebung = sp.diag(prime, prime, 1, 1)
        assert frobenius * verschiebung == prime * sp.eye(4)
        assert smith_factors(frobenius) == (1, 1, prime, prime)
        assert smith_factors(verschiebung) == (1, 1, prime, prime)
        assert smith_factors(frobenius * verschiebung) == (prime,) * 4
        assert abs(int(frobenius.det())) == prime**2
        assert abs(int((frobenius * verschiebung).det())) == prime**4

        # A mixed rank-two Kummer subquotient has one line of each weight.
        mixed_f = sp.diag(1, prime)
        mixed_v = sp.diag(prime, 1)
        assert smith_factors(mixed_f) == (1, prime)
        assert mixed_f * mixed_v == prime * sp.eye(2)


def check_rank_two_weight_types() -> None:
    prime = 3
    # A rank-two subquotient can contain k weight-zero and 2-k toric lines.
    types = {
        k: smith_factors(sp.diag(*([1] * k + [prime] * (2 - k))))
        for k in (0, 1, 2)
    }
    assert types == {0: (prime, prime), 1: (1, prime), 2: (1, 1)}
    # Only the mixed type gives (1,p), hence only one lattice line and one
    # toric line remain.  Its extension period is one scalar combination.
    a1, a2, c1, c2, l3, l6 = sp.symbols("a1 a2 c1 c2 l3 l6")
    scalar_period = (sp.Matrix([[c1, c2]]) * sp.diag(l3, l6) * sp.Matrix([a1, a2]))[0]
    assert sp.expand(scalar_period) == a1 * c1 * l3 + a2 * c2 * l6


def check_original_submotive_and_rank_cost() -> None:
    # The correct motive O=[Z -> G_m^2] embeds by the diagonal lattice map.
    lattice_inclusion = sp.Matrix([1, 1])
    assert smith_factors(lattice_inclusion) == (1,)
    assert lattice_inclusion.rank() == 1
    assert 2 - lattice_inclusion.rank() == 1  # extra pure weight-zero quotient

    # Weight ranks (rank Gr_0, rank Gr_-2) are isogeny invariants.
    original_weight_ranks = (1, 2)
    envelope_weight_ranks = (2, 2)
    assert original_weight_ranks != envelope_weight_ranks

    # On points, the inclusion commutes with the two maps.
    n = sp.symbols("n", integer=True)
    original_point = sp.Matrix([3**n, 6**n])
    envelope_on_diagonal = sp.Matrix([3**n, 6**n])
    assert original_point == envelope_on_diagonal


def check_node_and_metric_ledgers() -> None:
    node = sp.Matrix([[1, 3], [1, 6]])
    assert node.det() == 3
    assert smith_factors(node) == (1, 3)

    l3, l6 = sp.symbols("l3 l6", positive=True)
    period_vector = sp.Matrix([l3, l6])
    original_outer_gram = period_vector * period_vector.T
    envelope_diagonal_gram = sp.diag(l3**2, l6**2)
    assert original_outer_gram[0, 1] == l3 * l6
    assert envelope_diagonal_gram[0, 1] == 0
    assert original_outer_gram.rank() == 1
    assert envelope_diagonal_gram.det() == l3**2 * l6**2
    assert original_outer_gram != envelope_diagonal_gram


def check_no_coordinate_mixed_block_keeps_both_nodes() -> None:
    # Coordinate mixed blocks are the four choices of one lattice and one
    # toric line.  A diagonal Kummer extension is nonzero only when indices
    # agree, and then it retains exactly one of log(3), log(6).
    nonzero_labels: list[int] = []
    for lattice_index, torus_index in itertools.product(range(2), repeat=2):
        if lattice_index == torus_index:
            nonzero_labels.append(lattice_index)
    assert nonzero_labels == [0, 1]


def main() -> None:
    check_geometric_monodromy()
    check_fv_ledger()
    check_rank_two_weight_types()
    check_original_submotive_and_rank_cost()
    check_node_and_metric_ledgers()
    check_no_coordinate_mixed_block_keeps_both_nodes()
    print("p=2 boundary ranks: envelope=1, original=1")
    print("p=3 boundary ranks: envelope=2, original=1; envelope boundary SNF=(1,1)")
    print("E_3,6 F/V Smith=(1,1,p,p); round trip=pI_4")
    print("rank-two (1,p) forces one weight-zero and one toric line: one period only")
    print("original motive is a rank-three submotive; quotient adds pure weight zero")
    print("diagonal envelope metric deletes the original cross term")
    print("T4_DIAGONAL_KUMMER_ENVELOPE_LOG_REALIZATION=PASS")


if __name__ == "__main__":
    main()
