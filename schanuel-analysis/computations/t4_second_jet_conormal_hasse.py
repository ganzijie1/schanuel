"""Second Roy-jet prolongation of a two-generator Koszul resolution.

This is an exact finite prototype for

    I=(V-U**2, W-U*V),
    delta=d/dU+V*d/dV+W*d/dW.

It checks the order-two Hasse--Schmidt/Leibniz block differential, its
Koszul coherence, evaluation on I, and compatibility with one actual
coefficient-Toeplitz adjacent production packet.  It deliberately makes no
claim about arbitrary resolutions or arbitrary relation primes.
"""

from __future__ import annotations

from math import comb

import sympy as sp


U, V, W = sp.symbols("U V W")
F = V - U**2
G = W - U * V


def delta(poly: sp.Expr, order: int = 1) -> sp.Expr:
    result = sp.expand(poly)
    for _ in range(order):
        result = sp.expand(
            sp.diff(result, U) + V * sp.diff(result, V) + W * sp.diff(result, W)
        )
    return result


def jet_prolongation(derivatives: list[sp.Matrix]) -> sp.Matrix:
    """Ordinary-jet prolongation J_k(d), including binomial coefficients.

    If x_b denotes the b-th ordinary derivative of a source vector, row r is
    sum_{b<=r} binom(r,b) delta^(r-b)(d) x_b.
    """
    order = len(derivatives) - 1
    row_size, column_size = derivatives[0].shape
    result = sp.zeros((order + 1) * row_size, (order + 1) * column_size)
    for row_level in range(order + 1):
        for column_level in range(row_level + 1):
            derivative_order = row_level - column_level
            block = comb(row_level, column_level) * derivatives[derivative_order]
            r0 = row_level * row_size
            c0 = column_level * column_size
            result[r0 : r0 + row_size, c0 : c0 + column_size] = block
    return result.applyfunc(sp.expand)


def diagonal_part(base: sp.Matrix, order: int) -> sp.Matrix:
    return sp.diag(*([base] * (order + 1)))


def falling(value: int, degree: int) -> int:
    result = 1
    for offset in range(degree):
        result *= value - offset
    return result


def source_labels(q: int, modes: int, orders: int) -> list[tuple[int, int, int]]:
    return [
        (s, mode, order)
        for s in range(q + 1)
        for mode in range(modes)
        for order in range(orders)
    ]


def target_labels(q_max: int, ordinary_order: int, colours: int):
    return [
        (t, colour, jet)
        for t in range(q_max + ordinary_order + 1)
        for colour in range(colours + 1)
        for jet in range(ordinary_order + 1)
    ]


def phi_entry(row: tuple[int, int, int], column: tuple[int, int, int]) -> int:
    t, colour, ordinary_jet = row
    s, mode, euler_order = column
    shift = t - s
    if not (0 <= shift <= ordinary_jet):
        return 0
    if ordinary_jet - shift > euler_order:
        return 0
    return int(
        2 ** (mode * colour)
        * comb(ordinary_jet, shift)
        * mode**shift
        * falling(euler_order, ordinary_jet - shift)
        * colour ** (euler_order - ordinary_jet + shift)
    )


def production_matrix(rows, columns) -> sp.Matrix:
    return sp.Matrix([[phi_entry(row, column) for column in columns] for row in rows])


def spencer_successors(label: tuple[int, int, int]):
    s, mode, order = label
    if s > 0 and order > 0:
        return [((s - 1, mode, order - 1), -s * order)]
    return []


def forward_closure(seed, ambient):
    closure = set(seed)
    frontier = list(seed)
    while frontier:
        label = frontier.pop()
        for target, _ in spencer_successors(label):
            if target in ambient and target not in closure:
                closure.add(target)
                frontier.append(target)
    return closure


def one_norm(vector: sp.Matrix) -> int:
    return int(sum(abs(value) for value in vector))


def returned_polynomial(multiplier: int, relation: sp.Expr, order: int) -> sp.Expr:
    h = U**multiplier
    return sp.expand(
        sum(
            comb(order, a) * delta(h, order - a) * delta(relation, a)
            for a in range(1, order + 1)
        )
    )


def polynomial_one_norm(poly: sp.Expr) -> int:
    return int(sum(abs(coefficient) for coefficient in sp.Poly(poly, U, V, W).coeffs()))


def main() -> None:
    order = 2
    d1_derivatives = [
        sp.Matrix([[delta(F, a), delta(G, a)]]) for a in range(order + 1)
    ]
    d2_derivatives = [
        sp.Matrix([delta(G, a), -delta(F, a)]) for a in range(order + 1)
    ]
    j1 = jet_prolongation(d1_derivatives)
    j2 = jet_prolongation(d2_derivatives)

    # Every (row-level,column-level) block of J_2(d1)J_2(d2) is the
    # corresponding differentiated Koszul identity.
    assert j1.shape == (3, 6)
    assert j2.shape == (6, 3)
    assert all(sp.expand(entry) == 0 for entry in j1 * j2)

    static1 = diagonal_part(d1_derivatives[0], order)
    static2 = diagonal_part(d2_derivatives[0], order)
    returned1 = (j1 - static1).applyfunc(sp.expand)
    returned2 = (j2 - static2).applyfunc(sp.expand)
    assert j1 == static1 + returned1
    assert j2 == static2 + returned2
    assert returned1 != sp.zeros(*returned1.shape)
    assert returned2 != sp.zeros(*returned2.shape)

    # The six scalar block identities include the genuinely second-order
    # coherence d*d'' + 2*d'*d' + d''*d = 0.
    block_identities = 0
    for r in range(order + 1):
        for b in range(r + 1):
            block = sp.zeros(1, 1)
            for middle in range(b, r + 1):
                left = comb(r, middle) * d1_derivatives[r - middle]
                right = comb(middle, b) * d2_derivatives[middle - b]
                block += left * right
            assert all(sp.expand(entry) == 0 for entry in block)
            block_identities += 1
    second_coherence = (
        d1_derivatives[0] * d2_derivatives[2]
        + 2 * d1_derivatives[1] * d2_derivatives[1]
        + d1_derivatives[2] * d2_derivatives[0]
    )
    assert all(sp.expand(entry) == 0 for entry in second_coherence)

    # On the relation point, the diagonal/static Koszul blocks vanish but
    # the returned conormal jet blocks remain.  Square-zero survives on the
    # very same evaluated matrices.
    point = {U: 3, V: 9, W: 27}
    j1_eval = j1.subs(point)
    j2_eval = j2.subs(point)
    static1_eval = static1.subs(point)
    static2_eval = static2.subs(point)
    assert static1_eval == sp.zeros(*static1_eval.shape)
    assert static2_eval == sp.zeros(*static2_eval.shape)
    assert j1_eval == returned1.subs(point)
    assert j2_eval == returned2.subs(point)
    assert all(sp.expand(entry) == 0 for entry in j1_eval * j2_eval)
    # The level-zero row/last source jet remain zero after imposing I; the
    # two genuinely returned jet levels have rank two in each direction.
    assert j1_eval.rank() == 2
    assert j2_eval.rank() == 2

    # Actual coefficient-Toeplitz production packet, not a renamed toy box.
    q_left, q_right = 1, 2
    modes, euler_orders = 2, 3
    ordinary_order, colours = 1, 1
    rows = target_labels(q_right, ordinary_order, colours)
    left_columns = source_labels(q_left, modes, euler_orders)
    right_columns = source_labels(q_right, modes, euler_orders)
    phi_left = production_matrix(rows, left_columns)
    phi_right = production_matrix(rows, right_columns)
    right_index = {label: index for index, label in enumerate(right_columns)}
    for index, label in enumerate(left_columns):
        assert phi_left[:, index] == phi_right[:, right_index[label]]

    endpoint_left = sp.kronecker_product(phi_left, j1_eval)
    endpoint_right = sp.kronecker_product(phi_right, j1_eval)
    coherence_left = sp.kronecker_product(sp.eye(len(left_columns)), j2_eval)
    coherence_right = sp.kronecker_product(sp.eye(len(right_columns)), j2_eval)
    assert all(sp.expand(entry) == 0 for entry in endpoint_left * coherence_left)
    assert all(sp.expand(entry) == 0 for entry in endpoint_right * coherence_right)

    # Every common production label carries all six identical J_2(d1)
    # columns and all three identical higher-coherence columns.
    common_endpoint_columns = 0
    common_coherence_columns = 0
    source_embedding = sp.zeros(len(right_columns) * j1_eval.cols, len(left_columns) * j1_eval.cols)
    for left_index, label in enumerate(left_columns):
        right_column_index = right_index[label]
        source_embedding[
            right_column_index * j1_eval.cols : (right_column_index + 1) * j1_eval.cols,
            left_index * j1_eval.cols : (left_index + 1) * j1_eval.cols,
        ] = sp.eye(j1_eval.cols)
    embedded_coherence_left = source_embedding * coherence_left
    for left_index, label in enumerate(left_columns):
        right_column_index = right_index[label]
        for relation_column in range(j1_eval.cols):
            lcol = left_index * j1_eval.cols + relation_column
            rcol = right_column_index * j1_eval.cols + relation_column
            assert endpoint_left[:, lcol] == endpoint_right[:, rcol]
            common_endpoint_columns += 1
        for relation_column in range(j2_eval.cols):
            lcol = left_index * j2_eval.cols + relation_column
            rcol = right_column_index * j2_eval.cols + relation_column
            assert embedded_coherence_left[:, lcol] == coherence_right[:, rcol]
            common_coherence_columns += 1

    left_set, right_set = set(left_columns), set(right_columns)
    added = right_set - left_set
    collar = forward_closure(added, right_set)
    surviving_common = left_set - collar
    assert len(collar) == 12
    assert len(surviving_common) == 6
    assert common_endpoint_columns == 72
    assert common_coherence_columns == 36
    cancellable_endpoint_columns = len(surviving_common) * j1_eval.cols
    cancellable_coherence_columns = len(surviving_common) * j2_eval.cols
    assert cancellable_endpoint_columns == 36
    assert cancellable_coherence_columns == 18

    # Exact tensor-product norm bookkeeping on the evaluated endpoint.
    maximum_endpoint_norm = 0
    for pcol in range(phi_right.cols):
        for rcol in range(j1_eval.cols):
            column = pcol * j1_eval.cols + rcol
            expected = one_norm(phi_right[:, pcol]) * one_norm(j1_eval[:, rcol])
            actual = one_norm(endpoint_right[:, column])
            assert actual == expected
            maximum_endpoint_norm = max(maximum_endpoint_norm, actual)

    # For h=U^m and jet levels r<=2, returned-column heights are polynomial
    # in m.  The displayed bounds follow directly from Leibniz and are
    # checked exactly over a representative integer range, including m<r.
    height_samples = {}
    for multiplier in range(13):
        f1 = returned_polynomial(multiplier, F, 1)
        g1 = returned_polynomial(multiplier, G, 1)
        f2 = returned_polynomial(multiplier, F, 2)
        g2 = returned_polynomial(multiplier, G, 2)
        norms = tuple(map(polynomial_one_norm, (f1, g1, f2, g2)))
        assert norms[0] <= 3
        assert norms[1] <= 3
        assert norms[2] <= 6 * multiplier + 3
        assert norms[3] <= 6 * multiplier + 4
        if multiplier in (0, 1, 2, 12):
            height_samples[multiplier] = norms

    print(
        {
            "prime": "(V-U^2,W-UV)",
            "roy_derivation": "d/dU+V*d/dV+W*d/dW",
            "jet_order": order,
            "jet_complex_shapes": {"J2_d1": j1.shape, "J2_d2": j2.shape},
            "hasse_block_identities": block_identities,
            "second_order_coherence": "d*d2+2*d1*d1+d2*d=0",
            "ambient_square_zero": True,
            "evaluated_square_zero": True,
            "evaluated_ranks": (j1_eval.rank(), j2_eval.rank()),
            "production_shapes": (phi_left.shape, phi_right.shape),
            "decorated_endpoint_shapes": (endpoint_left.shape, endpoint_right.shape),
            "common_endpoint_columns": common_endpoint_columns,
            "common_higher_coherence_columns": common_coherence_columns,
            "forward_collar_cells": len(collar),
            "surviving_common_cells": len(surviving_common),
            "cancellable_endpoint_columns": cancellable_endpoint_columns,
            "cancellable_higher_coherence_columns": cancellable_coherence_columns,
            "maximum_evaluated_endpoint_l1_norm": maximum_endpoint_norm,
            "returned_height_bounds_r_le_2": {
                "F_r1": 3,
                "G_r1": 3,
                "F_r2": "6*m+3",
                "G_r2": "6*m+4",
            },
            "returned_height_samples_F1_G1_F2_G2": height_samples,
            "actual_phi_labels_used": True,
            "arbitrary_resolution_claimed": False,
            "arbitrary_prime_claimed": False,
            "all_cutoffs_claimed": False,
            "gate_g_closed": False,
            "SECOND_JET_CONORMAL_HASSE": "PASS",
        }
    )


if __name__ == "__main__":
    main()
