from itertools import product
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from t4_production_conormal_window_embedding import (
    production_matrix,
    source_labels,
    target_labels,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "COMMONROY-Q2-SATURATED-QUOTIENT-LOWERING-ESCAPE.md"


def nonzero_smith_factors(matrix):
    diagonal = smith_normal_form(matrix, domain=ZZ)
    return [abs(int(diagonal[i, i])) for i in range(min(diagonal.shape)) if diagonal[i, i]]


def primitive_columns(matrix):
    columns = []
    for vector in matrix.nullspace():
        denominator = sp.ilcm(*[sp.denom(value) for value in vector])
        integral = (denominator * vector).applyfunc(int)
        content = sp.igcd(*[abs(int(value)) for value in integral if value])
        columns.append(integral.applyfunc(lambda value: int(value) // content))
    return columns


def saturated_kernel_basis(phi):
    columns = primitive_columns(phi)
    kernel = sp.Matrix.hstack(*columns)
    assert nonzero_smith_factors(kernel) == [1, 1, 1, 2]

    # Find the unique residual mod-two saturation direction and replace one
    # participating generator by its half-combination.
    for coefficients in product((0, 1), repeat=kernel.cols):
        if not any(coefficients):
            continue
        combined = kernel * sp.Matrix(coefficients)
        if all(int(value) % 2 == 0 for value in combined):
            pivot = coefficients.index(1)
            columns[pivot] = combined / 2
            break
    saturated = sp.Matrix.hstack(*columns)
    assert nonzero_smith_factors(saturated) == [1, 1, 1, 1]
    assert phi * saturated == sp.zeros(phi.rows, saturated.cols)
    return saturated


def main():
    labels = source_labels(2, 2, 3)
    phi = production_matrix(target_labels(2, 1, 1), labels)
    assert phi.shape == (16, 18) and phi.rank() == 14
    assert nonzero_smith_factors(phi) == [1] * 13 + [2]
    assert [row for row in range(phi.rows) if all(phi[row, col] == 0 for col in range(phi.cols))] == [12, 14]

    kernel = saturated_kernel_basis(phi)
    label_index = {label: position for position, label in enumerate(labels)}
    lowering_two_modes = sp.zeros(len(labels))
    for column, (s, mode, k) in enumerate(labels):
        if s and k:
            lowering_two_modes[label_index[(s - 1, mode, k - 1)], column] = -s * k
    escape = phi * lowering_two_modes * kernel

    assert escape.rank() == 4
    assert nonzero_smith_factors(escape) == [1, 2, 2, 2]
    assert escape != sp.zeros(16, 4)

    body = REPORT.read_text(encoding="utf-8")
    for token in (
        "STATIC SATURATION INDEX 2; LOWERING ESCAPE RANK 4 OF SMITH TYPE 1,2,2,2",
        "naked saturated quotient carries lowering                 FALSE",
        "minimum auxiliary typed-column dimension              AT LEAST 4",
        "lowering escape Smith factors                           (1,2,2,2)",
        "owner-retaining stabilized frame                           OPEN",
        "G1 / CRC-1 / GATE I / SCHANUEL                             OPEN",
    ):
        assert token in body, token

    print({
        "production_rank": phi.rank(),
        "image_saturation_index": 2,
        "relation_kernel_rank": kernel.cols,
        "relation_kernel_saturated": True,
        "lowering_escape_rank": escape.rank(),
        "lowering_escape_smith": nonzero_smith_factors(escape),
        "minimum_auxiliary_typed_columns": 4,
        "stabilized_frame_proved": False,
        "SCHANUEL_PROVED": False,
        "COMMONROY_Q2_SATURATED_QUOTIENT_LOWERING_ESCAPE": "PASS",
    })


if __name__ == "__main__":
    main()
