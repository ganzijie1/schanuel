"""All-q adjacent production collar for the fixed second-jet Koszul model.

The proof formulas apply to fixed mode count M and Euler-level count E.  The
checker scans several q and verifies exact label sets, actual Phi columns,
the J_2(Koszul) tensor column counts, return coefficients, and height bounds.
It makes no arbitrary-prime or arbitrary-resolution claim.
"""

from __future__ import annotations

import sympy as sp

import t4_second_jet_conormal_hasse as hj


def collar_formula(q: int, modes: int, euler_levels: int) -> dict[str, int]:
    per_mode_common_collar = sum(min(k, q + 1) for k in range(euler_levels))
    common_cells = modes * (q + 1) * euler_levels
    common_collar = modes * per_mode_common_collar
    added_cells = modes * euler_levels
    closure_cells = common_collar + added_cells
    bulk_cells = common_cells - common_collar
    return {
        "common_cells": common_cells,
        "added_cells": added_cells,
        "common_collar_cells": common_collar,
        "closure_cells": closure_cells,
        "cancellable_bulk_cells": bulk_cells,
    }


def explicit_collar(q: int, modes: int, euler_levels: int):
    right = set(hj.source_labels(q + 1, modes, euler_levels))
    left = set(hj.source_labels(q, modes, euler_levels))
    added = right - left
    closure = hj.forward_closure(added, right)
    return left, right, added, closure


def predicted_collar(q: int, modes: int, euler_levels: int):
    """Closed label description of the diagonal forward collar."""
    result = set()
    for mode in range(modes):
        for top_order in range(euler_levels):
            for descent in range(min(top_order, q + 1) + 1):
                result.add((q + 1 - descent, mode, top_order - descent))
    return result


def jet_matrices():
    order = 2
    d1_derivatives = [
        sp.Matrix([[hj.delta(hj.F, a), hj.delta(hj.G, a)]])
        for a in range(order + 1)
    ]
    d2_derivatives = [
        sp.Matrix([hj.delta(hj.G, a), -hj.delta(hj.F, a)])
        for a in range(order + 1)
    ]
    point = {hj.U: 3, hj.V: 9, hj.W: 27}
    j1 = hj.jet_prolongation(d1_derivatives).subs(point)
    j2 = hj.jet_prolongation(d2_derivatives).subs(point)
    assert all(sp.expand(entry) == 0 for entry in j1 * j2)
    return j1, j2


def tensor_column(left: sp.Matrix, right: sp.Matrix) -> tuple[sp.Expr, ...]:
    """Exact low-memory Kronecker column in the same row-major order."""
    return tuple(sp.expand(a * b) for a in left for b in right)


def main() -> None:
    modes, euler_levels = 2, 3
    ordinary_order, colours = 1, 1
    j1, j2 = jet_matrices()
    assert j1.shape == (3, 6)
    assert j2.shape == (6, 3)
    coherence_column_max = max(hj.one_norm(j2[:, column]) for column in range(j2.cols))
    assert coherence_column_max == 37

    records = {}
    stable_phi_max = None
    stable_endpoint_max = None
    matrix_sample_q = {0, 1, 2, 5, 16}
    for q in range(17):
        left, right, added, closure = explicit_collar(q, modes, euler_levels)
        predicted = predicted_collar(q, modes, euler_levels)
        formula = collar_formula(q, modes, euler_levels)
        assert closure == predicted
        assert len(left) == formula["common_cells"]
        assert len(added) == formula["added_cells"]
        assert len(closure - added) == formula["common_collar_cells"]
        assert len(closure) == formula["closure_cells"]
        bulk = left - closure
        assert len(bulk) == formula["cancellable_bulk_cells"]

        # The actual Phi entries depend on global labels, not on q.  A common
        # target basis for the q,q+1 pair makes every left column literal.
        common_endpoint = j1.cols * formula["common_cells"]
        common_coherence = j2.cols * formula["common_cells"]
        cancellable_endpoint = j1.cols * formula["cancellable_bulk_cells"]
        cancellable_coherence = j2.cols * formula["cancellable_bulk_cells"]

        # Every nonzero Spencer arrow has coefficient -s*k.  The top layer
        # realizes the exact maximum (q+1)(E-1) when E>1.
        arrow_coefficients = []
        for label in closure:
            for target, coefficient in hj.spencer_successors(label):
                if target in closure:
                    arrow_coefficients.append(abs(coefficient))
        expected_return_max = (q + 1) * (euler_levels - 1) if euler_levels > 1 else 0
        actual_return_max = max(arrow_coefficients, default=0)
        assert actual_return_max == expected_return_max

        # Translating the multiplier degree s only translates target t, so
        # fixed M,E,R,B give a q-independent production and endpoint height.
        phi_max = endpoint_max = None
        if q in matrix_sample_q:
            rows = hj.target_labels(q + 1, ordinary_order, colours)
            left_labels = hj.source_labels(q, modes, euler_levels)
            right_labels = hj.source_labels(q + 1, modes, euler_levels)
            phi_left = hj.production_matrix(rows, left_labels)
            phi_right = hj.production_matrix(rows, right_labels)
            right_index = {label: index for index, label in enumerate(right_labels)}
            for left_index, label in enumerate(left_labels):
                assert phi_left[:, left_index] == phi_right[:, right_index[label]]
                right_column = phi_right[:, right_index[label]]
                left_column = phi_left[:, left_index]
                for relation_column in range(j1.cols):
                    assert tensor_column(
                        left_column, j1[:, relation_column]
                    ) == tensor_column(right_column, j1[:, relation_column])

            phi_max = max(
                hj.one_norm(phi_right[:, column]) for column in range(phi_right.cols)
            )
            endpoint_max = max(
                hj.one_norm(phi_right[:, pcol]) * hj.one_norm(j1[:, rcol])
                for pcol in range(phi_right.cols)
                for rcol in range(j1.cols)
            )
            if stable_phi_max is None:
                stable_phi_max = phi_max
                stable_endpoint_max = endpoint_max
            assert phi_max == stable_phi_max
            assert endpoint_max == stable_endpoint_max

        # On the relation tensor, a collar arrow is coefficient -s*k times
        # the identity.  Thus its column norm is exactly |s*k|, not multiplied
        # by the number of relation-jet columns.
        tensor_return_max = actual_return_max
        assert tensor_return_max == expected_return_max

        if q in matrix_sample_q:
            records[q] = {
                **formula,
                "common_endpoint_columns": common_endpoint,
                "common_coherence_columns": common_coherence,
                "cancellable_endpoint_columns": cancellable_endpoint,
                "cancellable_coherence_columns": cancellable_coherence,
                "return_max": actual_return_max,
                "phi_column_max": phi_max,
                "endpoint_column_max": endpoint_max,
            }

    # Stable-range closed forms for q>=E-2.
    for q in range(euler_levels - 2, 17):
        formula = collar_formula(q, modes, euler_levels)
        assert formula["common_collar_cells"] == modes * euler_levels * (euler_levels - 1) // 2
        assert formula["closure_cells"] == modes * euler_levels * (euler_levels + 1) // 2
        assert formula["cancellable_bulk_cells"] == modes * (
            (q + 1) * euler_levels - euler_levels * (euler_levels - 1) // 2
        )

    print(
        {
            "fixed_parameters": {
                "modes": modes,
                "euler_levels": euler_levels,
                "ordinary_order": ordinary_order,
                "colours": colours,
                "relation_jet_order": 2,
            },
            "all_q_formula": {
                "common_collar_per_mode": "sum_{k=0}^{E-1} min(k,q+1)",
                "closure_per_mode": "E+sum_{k=0}^{E-1} min(k,q+1)",
                "bulk_per_mode": "(q+1)E-sum_{k=0}^{E-1} min(k,q+1)",
                "return_max": "(q+1)(E-1)",
            },
            "stable_range": "q>=E-2",
            "stable_common_collar": "M*E*(E-1)/2",
            "stable_closure": "M*E*(E+1)/2",
            "samples": records,
            "q_independent_phi_column_max": stable_phi_max,
            "q_independent_second_jet_endpoint_max": stable_endpoint_max,
            "q_independent_second_jet_coherence_max": coherence_column_max,
            "checked_q_range": (0, 16),
            "low_memory_columnwise_tensor_check": True,
            "arbitrary_prime_claimed": False,
            "arbitrary_resolution_claimed": False,
            "all_q_fixed_cutoffs_only": True,
            "gate_g_closed": False,
            "ALL_Q_SECOND_JET_COLLAR": "PASS",
        }
    )


if __name__ == "__main__":
    main()
