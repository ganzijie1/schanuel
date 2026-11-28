"""Exact certificate for the complete adjacent-face Smith theorem.

The all-q proof is the fixed-stencil backward induction documented in
T4-PAIRED-DEFECT-ONCE-PAID-SMITH-THEOREM.md.  The finite loop below is a
regression of those formulas, not sample-based inference.
"""

from __future__ import annotations

import sympy as sp

from t4_actual_defect_translation_family import shifted_relation
from t4_actual_production_schur_equations import adjacent_blocks, smith_factors
from t4_paired_defect_coordinate_row_lattice import (
    coordinate_lattice_basis,
    lower_toeplitz_q,
)
from t4_production_conormal_window_embedding import source_labels
from t4_translated_defect_four_face import interleaved_joint_readout


COLOUR_STENCILS = {
    0: {0: (-2, -5), 1: (4, 8)},
    1: {0: (4, -2), 1: (-2, 0), 2: (0, 8)},
}

JET_STENCILS = {
    0: {0: (2, 2), 1: (-4, -2), 2: (2, -1)},
    1: {0: (4, 2), 1: (-4, -4), 2: (-2, 2)},
}

TERMINAL_BLOCK = sp.Matrix([[2, -1], [-2, 2]])


def relation_matrix(q: int) -> sp.Matrix:
    if q == 0:
        return sp.zeros(6, 0)
    return sp.Matrix.hstack(
        *(shifted_relation(q, shift, kind)
          for shift in range(q) for kind in range(2))
    )


def expected_readout(
    q: int, labels: list[tuple[int, int, int]], direction: str
) -> sp.Matrix:
    result = sp.zeros(len(labels), 2 * q)
    for row, label in enumerate(labels):
        t, middle, last = label
        if direction == "B":
            assert middle == 2
            stencils = COLOUR_STENCILS[last]
        else:
            # Expanding the ordinary-jet cutoff also adds structural top-t
            # rows of the old jet orders; they vanish on the old source.
            if last != 2:
                continue
            stencils = JET_STENCILS[middle]
        for shift in range(q):
            block = stencils.get(t - shift)
            if block is not None:
                result[row, 2 * shift] = block[0]
                result[row, 2 * shift + 1] = block[1]
    return result


def selected_jet_rows(
    q: int, labels: list[tuple[int, int, int]], readout: sp.Matrix
) -> sp.Matrix:
    index = {label: row for row, label in enumerate(labels)}
    return sp.Matrix.vstack(
        *(readout[index[(shift + 2, colour, 2)], :]
          for shift in range(q) for colour in range(2))
    ) if q else sp.zeros(0, 0)


def backward_reduce(q: int, selected: sp.Matrix) -> sp.Matrix:
    """Implement the descending integral elimination from the proof."""

    reduced = sp.Matrix(selected)
    inverse = TERMINAL_BLOCK.inv()
    for shift in range(q - 1, -1, -1):
        for row_kind in range(2):
            row = 2 * shift + row_kind
            for later in range(q - 1, shift, -1):
                block = reduced[row, 2 * later:2 * later + 2]
                coefficients = block * inverse
                assert all(value.q == 1 for value in coefficients)
                reduced[row, :] -= (
                    coefficients[0] * reduced[2 * later, :]
                    + coefficients[1] * reduced[2 * later + 1, :]
                )
    return reduced


def audit(q_max: int = 12) -> dict:
    assert TERMINAL_BLOCK.det() == 2
    records = []
    for q in range(q_max + 1):
        labels = source_labels(q, 2, 3)
        coordinate_index = {label: i for i, label in enumerate(labels)}
        kernel = relation_matrix(q)

        if q:
            unit_rows = [
                coordinate_index[(shift, mode, 2)]
                for shift in range(q) for mode in (1, 0)
            ]
            unit_minor = kernel[unit_rows, :]
            assert unit_minor.det() == 1
        else:
            unit_minor = sp.zeros(0, 0)

        readouts = {}
        for direction in ("B", "R"):
            _, tail, _, _, old, face, _, _ = adjacent_blocks(
                q, 2, 3, 1, 1, direction
            )
            assert old * kernel == sp.zeros(old.rows, 2 * q)
            assert old.rank() == old.cols - 2 * q
            actual = face * kernel
            expected = expected_readout(q, tail, direction)
            assert actual == expected
            assert all(
                actual[row, column] % 2 == 0
                for row in range(actual.rows)
                for column in range(0, actual.cols, 2)
            )
            readouts[direction] = (tail, actual)

        jet_tail, jet = readouts["R"]
        colour = readouts["B"][1]

        if q:
            colour_index = {
                label: row for row, label in enumerate(readouts["B"][0])
            }
            jet_index = {label: row for row, label in enumerate(jet_tail)}
            joint_rows = []
            for cell in range(q):
                joint_rows.extend([
                    colour[colour_index[(cell, 2, 0)], :],
                    colour[colour_index[(cell, 2, 1)], :],
                    jet[jet_index[(cell, 0, 2)], :],
                    jet[jet_index[(cell, 1, 2)], :],
                ])
            actual_joint = sp.Matrix.vstack(*joint_rows)
            abstract_joint = interleaved_joint_readout(q)
            assert actual_joint == abstract_joint
            assert lower_toeplitz_q(q) * actual_joint == coordinate_lattice_basis(q)

        selected = selected_jet_rows(q, jet_tail, jet)
        reduced = backward_reduce(q, selected)
        expected_diagonal = sp.diag(*([TERMINAL_BLOCK] * q)) if q else sp.zeros(0, 0)
        assert reduced == expected_diagonal

        expected_smith = (1,) * q + (2,) * q
        assert smith_factors(jet) == expected_smith
        assert smith_factors(colour.col_join(jet)) == expected_smith
        # Additional regression only; the theorem does not use this equality.
        assert smith_factors(colour) == expected_smith

        records.append({
            "q": q,
            "kernel_unit_minor": int(unit_minor.det()) if q else 1,
            "smith": expected_smith,
        })

    result = {
        "family": "M=2,E=3,R=B=1",
        "all_q_theorem": True,
        "integral_kernel_basis": True,
        "jet_and_paired_smith": "1^q,2^q",
        "torsion_exponent": 2,
        "torsion_order": "2^q",
        "regression_q_range": [0, q_max],
        "finite_owner_globally_closed": False,
        "adjacent_bulk_closed": False,
        "gate_i_closed": False,
    }
    print(result)
    print("T4_PAIRED_DEFECT_ONCE_PAID_SMITH=PASS")
    return result


if __name__ == "__main__":
    audit()
