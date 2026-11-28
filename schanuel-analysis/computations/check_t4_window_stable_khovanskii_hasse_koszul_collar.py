#!/usr/bin/env python3
"""Finite relative Hasse-Koszul collar and absolute-left production lift."""

from __future__ import annotations

from itertools import combinations
from math import factorial
from pathlib import Path
import sys

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from check_t4_coefficient_fibre_afin_literal_chain_lift import actual_afin
from check_t4_coefficient_fibre_afin_literal_chain_lift import total_chain_map
from crc_wmtt_four_face_totalization import four_face_completion
from t4_actual_labelled_multigenerator_four_face import (
    production_conormal_complex,
    signed_total_differential,
)
from t4_production_conormal_window_embedding import (
    production_matrix,
    source_labels,
    target_labels,
)


ROOT = HERE.parent
REPORT = ROOT / "T4-WINDOW-STABLE-KHOVANSKII-HASSE-KOSZUL-COLLAR-AUDIT.md"


# An integral section of the four target coordinates at coefficient cell t
# through the six production columns with the same multiplier degree t.
R_CELL = sp.Matrix(
    [
        [1, 0, 0, 0],
        [2, 2, -2, 1],
        [-3, -2, 3, -1],
        [0, 0, 0, 0],
        [-2, -1, 2, -1],
        [2, 1, -2, 1],
    ]
)


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    )


def absolute_left_lift(q: int, matrix: sp.MatrixBase):
    """Put a 2r matrix on fixed labels (t,0,jet), 0<=t<r."""
    matrix = sp.Matrix(matrix)
    assert matrix.rows == matrix.cols and matrix.rows % 2 == 0
    rank = matrix.rows // 2
    assert q >= rank
    rows = target_labels(q, ordinary_order=1, colours=1)
    columns = source_labels(q, modes=2, orders=3)
    phi = production_matrix(rows, columns)
    row_index = {label: i for i, label in enumerate(rows)}
    column_index = {label: i for i, label in enumerate(columns)}
    labels = [(t, 0, 0) for t in range(rank)] + [
        (t, 0, 1) for t in range(rank)
    ]
    selected = [row_index[label] for label in labels]

    j0 = sp.eye(len(rows))
    for i, target in enumerate(selected):
        for j, source in enumerate(selected):
            j0[target, source] = matrix[i, j]

    section = sp.zeros(phi.cols, 2 * rank)
    for output, (t, colour, jet) in enumerate(labels):
        local_column = 2 * colour + jet
        for local_row, (mode, order) in enumerate(
            (mode, order) for mode in range(2) for order in range(3)
        ):
            section[column_index[(t, mode, order)], output] = R_CELL[
                local_row, local_column
            ]
    inclusion = sp.eye(len(rows))[:, selected]
    assert phi * section == inclusion
    readout = phi[selected, :]
    assert readout * section == sp.eye(2 * rank)

    source_map = sp.eye(phi.cols) + section * (matrix - sp.eye(2 * rank)) * readout
    assert phi * source_map == j0 * phi
    assert source_map * section == section * matrix
    return rows, columns, phi, selected, j0, section, readout, source_map


def check_absolute_left_module() -> dict:
    afin = actual_afin()
    records = {}
    maps = {}
    for q in range(1, 6):
        data = absolute_left_lift(q, afin)
        _, columns, _, _, j0, _, _, source_map = data
        assert source_map.det() == afin.det()
        assert smith_factors(source_map) == (1,) * (len(columns) - 2) + smith_factors(
            afin
        )
        records[q] = {
            "source_size": len(columns),
            "determinant": int(source_map.det()),
            "max_entry": max(abs(int(value)) for value in source_map),
        }
        maps[q] = (j0, source_map)

    # Absolute labels and the cell section are unchanged by right enlargement.
    for q in range(1, 5):
        j0, source_map = maps[q]
        j1, source_map_next = maps[q + 1]
        assert j1[: j0.rows, : j0.cols] == j0
        assert source_map_next[: source_map.rows, : source_map.cols] == source_map

    return {
        "cell_section": R_CELL,
        "window_records": records,
        "production_chain_identity": True,
        "adjacent_window_natural": True,
        "once_paid_smith_owner": True,
    }


def check_conormal_four_face_chain_map() -> dict:
    q = 1
    afin = actual_afin()
    rows, columns, _, _, j0, _, _, source_map = absolute_left_lift(q, afin)
    actual_columns, actual_phi, (d1, d2, d3) = production_conormal_complex(
        q, rows
    )
    assert actual_columns == columns
    jmaps = {
        0: j0,
        1: sp.kronecker_product(source_map, sp.eye(6)),
        2: sp.kronecker_product(source_map, sp.eye(4)),
        3: source_map,
    }
    adiff = {1: d1, 2: d2, 3: d3}
    assert d1 * jmaps[1] == jmaps[0] * d1
    assert d2 * jmaps[2] == jmaps[1] * d2
    assert d3 * jmaps[3] == jmaps[2] * d3

    dk1, dk2, *_ = four_face_completion()
    kdiff = {1: sp.SparseMatrix(dk1), 2: sp.SparseMatrix(dk2)}
    kdims = [dk1.rows, dk1.cols, dk2.cols]
    adims = [d1.rows, d1.cols, d2.cols, d3.cols]
    total_d = {
        degree: signed_total_differential(
            kdiff, adiff, kdims, adims, degree
        )
        for degree in range(1, len(kdims) + len(adims) - 1)
    }
    total_j = {
        degree: total_chain_map(kdims, adims, jmaps, degree)
        for degree in range(len(kdims) + len(adims) - 1)
    }
    for degree in total_d:
        assert total_d[degree] * total_j[degree] == total_j[degree - 1] * total_d[
            degree
        ]
    return {
        "conormal_degrees": (0, 1, 2, 3),
        "signed_total_degrees": tuple(total_j),
        "all_chain_identities": True,
    }


def weak_compositions(total: int, slots: int):
    if slots == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for tail in weak_compositions(total - first, slots - 1):
            yield (first,) + tail


def relative_koszul(variables: int, low: int, high: int):
    """Koszul(H; (H)^(low+1)/(H)^(high+1))."""
    assert 0 <= low < high
    bases = {
        degree: [
            (alpha, wedge)
            for total in range(low + 1, high + 1)
            for alpha in weak_compositions(total, variables)
            for wedge in combinations(range(variables), degree)
        ]
        for degree in range(variables + 1)
    }
    differentials = {}
    for degree in range(1, variables + 1):
        row_index = {label: i for i, label in enumerate(bases[degree - 1])}
        matrix = sp.zeros(len(bases[degree - 1]), len(bases[degree]))
        for column, (alpha, wedge) in enumerate(bases[degree]):
            for position, variable in enumerate(wedge):
                target_alpha = list(alpha)
                target_alpha[variable] += 1
                target_alpha = tuple(target_alpha)
                if sum(target_alpha) <= high:
                    target_wedge = wedge[:position] + wedge[position + 1 :]
                    matrix[
                        row_index[(target_alpha, target_wedge)], column
                    ] = (-1) ** position
        differentials[degree] = matrix
    for degree in range(2, variables + 1):
        assert differentials[degree - 1] * differentials[degree] == sp.zeros(
            len(bases[degree - 2]), len(bases[degree])
        )
    return bases, differentials


def homology_dimensions(bases, differentials):
    top = max(bases)
    result = []
    for degree in range(top + 1):
        outgoing = differentials.get(degree, sp.zeros(0, len(bases[degree])))
        incoming = differentials.get(
            degree + 1, sp.zeros(len(bases[degree]), 0)
        )
        result.append(
            len(bases[degree]) - outgoing.rank() - incoming.rank()
        )
    return tuple(result)


def quotient_map(variables: int, low: int, high: int, degree: int):
    """Natural chain quotient from high+1 to high."""
    big_bases, _ = relative_koszul(variables, low, high + 1)
    small_bases, _ = relative_koszul(variables, low, high)
    small_index = {label: i for i, label in enumerate(small_bases[degree])}
    matrix = sp.zeros(len(small_bases[degree]), len(big_bases[degree]))
    for column, label in enumerate(big_bases[degree]):
        if label in small_index:
            matrix[small_index[label], column] = 1
    return matrix


def check_relative_collar() -> dict:
    records = {}
    for variables in (1, 2, 3):
        for low in range(3):
            for rank in (1, 2):
                high = low + 2 * rank
                bases, differentials = relative_koszul(variables, low, high)
                homology = homology_dimensions(bases, differentials)
                assert homology[0] > 0 and homology[-1] > 0
                # Lowest monomials survive H_0; top monomials times the full
                # exterior generator survive top homology.
                assert homology[0] >= len(
                    list(weak_compositions(low + 1, variables))
                )
                assert homology[-1] == len(
                    list(weak_compositions(high, variables))
                )
                records[(variables, low, rank)] = homology

    # Minimal obstruction: I=(h,h^2), d=multiply by h.  The top h^2 e is a
    # nonzero H_1 class.  Enlarging to h^3 makes h^2 e non-cyclic and creates
    # the new top class h^3 e; the inverse-system homology map is zero on top.
    small_bases, small_d = relative_koszul(1, 0, 2)
    big_bases, big_d = relative_koszul(1, 0, 3)
    assert homology_dimensions(small_bases, small_d) == (1, 1)
    assert homology_dimensions(big_bases, big_d) == (1, 1)
    h2e_small = small_bases[1].index(((2,), (0,)))
    h2e_big = big_bases[1].index(((2,), (0,)))
    assert small_d[1][:, h2e_small] == sp.zeros(len(small_bases[0]), 1)
    assert big_d[1][:, h2e_big] != sp.zeros(len(big_bases[0]), 1)
    q1 = quotient_map(1, 0, 2, 1)
    h3e_big = big_bases[1].index(((3,), (0,)))
    assert q1[:, h3e_big] == sp.zeros(len(small_bases[1]), 1)

    return {
        "homology_records": records,
        "minimal_relative_homology": (1, 1),
        "old_top_class_stops_being_cycle_after_enlargement": True,
        "new_top_homology_maps_to_zero": True,
        "finite_relative_collar_acyclic": False,
    }


def check_spencer_obstruction() -> dict:
    """The smallest actual A_fin cannot preserve the bare Spencer image."""
    q = 1
    afin = actual_afin()
    rows, columns, phi, _, j0, _, _, source_map = absolute_left_lift(q, afin)
    row_index = {label: i for i, label in enumerate(rows)}
    column_index = {label: i for i, label in enumerate(columns)}

    # Image of the displayed Spencer return consists rationally of labels
    # s<=q-1 and k<=1.  Test the required preimage for source (0,0,0).
    spencer_image = [
        i
        for i, (s, mode, order) in enumerate(columns)
        if s <= q - 1 and order <= 1
    ]
    restricted = phi[:, spencer_image]
    rhs = j0 * phi[:, column_index[(0, 0, 0)]]
    witness = sp.zeros(1, len(rows))
    for label, value in {
        (0, 0, 0): 1,
        (0, 1, 0): -1,
        (0, 1, 1): 1,
        (1, 0, 1): 1,
    }.items():
        witness[0, row_index[label]] = value
    assert witness * restricted == sp.zeros(1, restricted.cols)
    obstruction = int((witness * rhs)[0])
    assert obstruction == -63799

    # The explicit production lift displays the missing top Euler direction.
    output = column_index[(0, 0, 2)]
    source = column_index[(0, 0, 0)]
    assert int(source_map[output, source]) == 191397
    return {
        "parameters": {"rank": 1, "q": 1},
        "rational_obstruction": obstruction,
        "forced_k2_coefficient_in_explicit_lift": 191397,
        "bare_spencer_chain_lift_exists": False,
    }


def report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "ABSOLUTE-LEFT PRODUCTION LIFT:                       CONSTRUCTED",
        "ADJACENT-WINDOW NATURALITY:                         PROVED",
        "ONCE-PAID A_fin SMITH OWNER:                        PROVED",
        "FINITE RELATIVE KOSZUL COLLAR ACYCLIC:              FALSE",
        "BARE SPENCER EXTENSION:                             FALSE AT r=1,q=1",
        "SCHANUEL PROVED:                                    FALSE",
    ):
        assert marker in text


def main() -> None:
    module = check_absolute_left_module()
    tensor_chain = check_conormal_four_face_chain_map()
    collar = check_relative_collar()
    spencer = check_spencer_obstruction()
    report_contract()
    print(
        {
            "absolute_left_module": module,
            "conormal_four_face_chain": tensor_chain,
            "relative_collar": collar,
            "spencer": spencer,
        }
    )
    print("WINDOW_STABLE_KHOVANSKII_HASSE_KOSZUL_COLLAR=PASS")


if __name__ == "__main__":
    main()
