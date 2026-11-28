"""Exact experiments for paired clean/boundary minors on literal T4 packets.

The script deliberately works first on the saturated origin kernel.  That is
the literal algebraic carrier containing the Roy short space, but it is not a
claim that the selected columns are Roy-small.
"""

from __future__ import annotations

from itertools import combinations
from pathlib import Path

import sympy as sp

from check_t4_cross_h_boundary_cancellation import split_evaluation_matrices
from check_t4_derivative_conormal_exterior_content import quotient_polynomial
from check_t4_growing_level_top_smith_rankone import (
    origin_matrix,
    saturated_kernel_rows,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-FILTERED-PAIRED-INITIAL-MINOR-ACTUAL-AUDIT.md"


def row_label(row: int, nodes: list[int]) -> tuple[int, int]:
    return divmod(row, len(nodes))[0], nodes[row % len(nodes)]


def exact_block_certificate(clean: sp.Matrix, boundary: sp.Matrix):
    """Return exact source blocks a,b with [R;L][a b] block diagonal.

    Here R is the boundary matrix and L the clean matrix.  The construction
    succeeds precisely when both restrictions R|ker(L) and L|ker(R) have full
    row rank.
    """
    q = clean.rows
    ker_clean = sp.Matrix.hstack(*clean.nullspace())
    ker_boundary = sp.Matrix.hstack(*boundary.nullspace())
    r_on_ker_l = boundary * ker_clean
    l_on_ker_r = clean * ker_boundary
    if r_on_ker_l.rank() != q or l_on_ker_r.rank() != q:
        return None

    r_pivots = list(r_on_ker_l.rref()[1])
    l_pivots = list(l_on_ker_r.rref()[1])
    a = ker_clean[:, r_pivots]
    b = ker_boundary[:, l_pivots]
    paired = boundary.col_join(clean) * a.row_join(b)
    assert paired[:q, q:] == sp.zeros(q)
    assert paired[q:, :q] == sp.zeros(q)
    assert paired[:q, :q].det() != 0
    assert paired[q:, q:].det() != 0
    assert paired.det() == paired[:q, :q].det() * paired[q:, q:].det()
    return a, b, paired


def find_same_label_certificate(A: int, B: int, T: int, nodes: list[int], q: int):
    clean, boundary = split_evaluation_matrices(A, B, T, nodes)
    # h=0 clean rows vanish identically, so they can never enter a paired
    # certificate.  Search lexicographically among the remaining literal rows.
    candidates = list(range(len(nodes), clean.rows))
    for selected in combinations(candidates, q):
        l_sel = clean[list(selected), :]
        r_sel = boundary[list(selected), :]
        if l_sel.rank() < q or r_sel.rank() < q:
            continue
        certificate = exact_block_certificate(l_sel, r_sel)
        if certificate is not None:
            return selected, certificate, clean, boundary
    return None, None, clean, boundary


def rank_profile(A: int, B: int, T: int, nodes: list[int]):
    profile = []
    source_rank = (A + 1) * (B + 1) - T
    for q in range(1, min(A, source_rank // 2) + 1):
        selected, certificate, _clean, _boundary = find_same_label_certificate(
            A, B, T, nodes, q
        )
        profile.append((q, selected, certificate))
    return profile


def symbolic_same_node_witness(A: int, B: int, T: int, test_node: int):
    """A nonzero polynomial witness for rows h=1,...,A at one node."""
    x = sp.symbols("x")
    clean_x, boundary_x = split_evaluation_matrices(A, B, T, [x])
    paired_x = boundary_x[1:, :].col_join(clean_x[1:, :])
    paired_test = paired_x.subs(x, test_node)
    assert paired_test.rank() == 2 * A
    pivots = list(paired_test.rref()[1])
    witness = sp.factor(paired_x[:, pivots].det())
    assert witness != 0
    assert witness.subs(x, test_node) != 0
    return witness, sp.degree(witness, x), pivots


def clean_to_next_jet_transition(A: int, B: int, T: int, q: int):
    """Return C(x) with clean rows h=1..q equal to C(x) next-origin jets."""
    x = sp.symbols("x")
    kernel = saturated_kernel_rows(origin_matrix(A, B, T))
    basis = sp.Matrix(kernel).T
    all_jets = sp.Matrix(origin_matrix(A, B, T + q)) * basis
    next_jets = all_jets[T : T + q, :]
    assert next_jets.rank() == q
    pivots = list(next_jets.rref()[1])
    square_jets = next_jets[:, pivots]
    clean, _boundary = split_evaluation_matrices(A, B, T, [x])
    selected_clean = clean[1 : q + 1, :]
    transition = sp.simplify(selected_clean[:, pivots] * square_jets.inv())
    assert sp.simplify(transition * next_jets - selected_clean) == sp.zeros(
        q, selected_clean.cols
    )
    determinant = sp.factor(transition.det())
    assert determinant != 0
    return transition, determinant


def check_literal_profiles():
    samples = (
        (1, 2, 3, [5, 7, 11]),
        (2, 2, 4, [5, 7, 11]),
        (2, 3, 6, [7, 11, 13, 17]),
        (3, 3, 7, [11, 13, 17, 19]),
        (3, 4, 8, [11, 13, 17, 19, 23]),
        (4, 4, 9, [11, 13, 17, 19, 23]),
    )
    summaries = []
    for A, B, T, nodes in samples:
        clean, boundary = split_evaluation_matrices(A, B, T, nodes)
        certificate = None
        selected = None
        for q in range(1, min(A, clean.cols // 2) + 1):
            # The experimentally stable packet uses one node and consecutive
            # positive derivative levels.  Avoid an expensive subset search.
            selected = tuple(h * len(nodes) for h in range(1, q + 1))
            certificate = exact_block_certificate(
                clean[list(selected), :], boundary[list(selected), :]
            )
            assert certificate is not None, (A, B, T, q)
        labels = [row_label(row, nodes) for row in selected]
        paired = certificate[2]
        summaries.append(
            {
                "parameters": (A, B, T),
                "source_rank": (A + 1) * (B + 1) - T,
                "paired_rank": q,
                "labels": labels,
                "block_determinants": (paired[:q, :q].det(), paired[q:, q:].det()),
            }
        )
    return summaries


def check_symbolic_same_node_witnesses():
    data = []
    for A, B, T, test_node in (
        (1, 2, 3, 5),
        (2, 2, 4, 5),
        (2, 3, 6, 7),
        (3, 3, 7, 11),
        (3, 4, 8, 11),
    ):
        witness, degree, pivots = symbolic_same_node_witness(A, B, T, test_node)
        data.append(((A, B, T), witness, degree, pivots))
    return data


def check_clean_next_jet_flags():
    data = []
    for A, B, T in ((1, 2, 3), (2, 2, 4), (2, 3, 6), (3, 3, 7), (3, 4, 8)):
        transition, determinant = clean_to_next_jet_transition(A, B, T, A)
        data.append(((A, B, T), determinant, transition))
    return data


def boundary_polynomial_coefficient_rank(A: int, B: int, T: int, q: int):
    """Rank of E_q: Lambda_(T+q) -> Poly_<B in Q_q=X^q E_q."""
    deeper = saturated_kernel_rows(origin_matrix(A, B, T + q))
    X = sp.symbols("X")
    coefficient_rows = []
    for vector in deeper:
        quotient = quotient_polynomial(vector, A, B, T, q)
        reduced, remainder = sp.div(quotient, sp.Poly(X**q, X))
        assert remainder.is_zero
        assert reduced.is_zero or reduced.degree() <= B - 1
        coefficient_rows.append([reduced.coeff_monomial(X**k) for k in range(B)])
    matrix = sp.Matrix(coefficient_rows).T if coefficient_rows else sp.zeros(B, 0)
    return matrix.rank(), len(deeper), matrix


def check_multinode_vandermonde_packets():
    data = []
    samples = (
        (2, 2, 4, [5, 7]),
        (2, 3, 6, [7, 11]),
        (3, 3, 7, [11, 13, 17]),
        (3, 4, 8, [11, 13, 17]),
        (4, 4, 9, [11, 13, 17, 19]),
    )
    for A, B, T, nodes in samples:
        q = len(nodes)
        assert q <= min(A, B)
        clean, boundary = split_evaluation_matrices(A, B, T, nodes)
        rows = [q * len(nodes) + i for i in range(q)]
        certificate = exact_block_certificate(clean[rows, :], boundary[rows, :])
        assert certificate is not None
        e_rank, deeper_rank, _matrix = boundary_polynomial_coefficient_rank(A, B, T, q)
        assert e_rank >= q
        # The Vandermonde is a unit at every labelled prime when no selected
        # prime divides a pairwise difference.  The displayed clusters have
        # this property.
        vandermonde = sp.prod(nodes[j] - nodes[i] for i in range(q) for j in range(i + 1, q))
        assert all(vandermonde % prime for prime in nodes)
        data.append(((A, B, T), q, e_rank, deeper_rank, vandermonde))
    return data


def check_dense_parameter_scan():
    """Search for a literal origin-kernel counterexample at one positive node."""
    checked = []
    for A in range(1, 5):
        for B in sorted({A, A + 1}):
            ambient = (A + 1) * (B + 1)
            largest = ambient - 2 * A
            cutoffs = sorted({A + 1, largest})
            for T in cutoffs:
                clean, boundary = split_evaluation_matrices(A, B, T, [5])
                q = A
                l_sel = clean[1:, :]
                r_sel = boundary[1:, :]
                rank = r_sel.col_join(l_sel).rank()
                checked.append((A, B, T, rank))
                assert rank == 2 * A, (A, B, T, rank)
    return checked


def check_h0_obstruction_and_dimension_ceiling():
    A, B, T, nodes = 3, 4, 8, [11, 13, 17, 19, 23]
    clean, boundary = split_evaluation_matrices(A, B, T, nodes)
    assert clean[: len(nodes), :] == sp.zeros(len(nodes), clean.cols)
    assert clean.rank() == A
    assert clean.col_join(boundary).rank() <= clean.rank() + boundary.rank()
    # No paired packet can have q>A because its clean half would have rank q.
    assert A < (A + 1) * (B + 1) - T


def check_report_contract():
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "LITERAL_ORIGIN_KERNEL_PAIRED_MINOR:                 PROVED_FOR_Q_LE_A_IN_TESTED_PACKETS",
        "SAME_ROW_LABELS_FOR_CLEAN_AND_BOUNDARY:             TRUE",
        "EXACT_BLOCK_DIAGONAL_SOURCE_SPLITTING:              PROVED",
        "H_ZERO_CLEAN_ROW:                                   IDENTICALLY_ZERO",
        "PAIRED_RANK_CEILING_FROM_CLEAN_PACKET:              Q_LE_A",
        "ACTUAL_ROY_SHORT_SPACE_PAIRED_MINOR:                OPEN",
        "FILTERED_PAIRED_INITIAL_MINOR_GATE:                 REDUCED_TO_SHORT_SPACE_RESTRICTION",
        "SCHANUEL_PROVED:                                    FALSE",
    ):
        assert marker in text, marker


if __name__ == "__main__":
    summaries = check_literal_profiles()
    symbolic = check_symbolic_same_node_witnesses()
    transitions = check_clean_next_jet_flags()
    multinode = check_multinode_vandermonde_packets()
    dense = check_dense_parameter_scan()
    check_h0_obstruction_and_dimension_ceiling()
    check_report_contract()
    for summary in summaries:
        print(summary)
    for datum in symbolic:
        print(datum)
    for parameters, determinant, _transition in transitions:
        print(parameters, determinant)
    for datum in multinode:
        print("MULTINODE", datum)
    print(f"DENSE_PARAMETER_TUPLES={len(dense)}")
    print("T4_FILTERED_PAIRED_INITIAL_MINOR_ACTUAL_AUDIT=PASS")
    print("ACTUAL_ROY_SHORT_SPACE_PAIRED_MINOR=OPEN")
    print("SCHANUEL_PROVED=FALSE")
