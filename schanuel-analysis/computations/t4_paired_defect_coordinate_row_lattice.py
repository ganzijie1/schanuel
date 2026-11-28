"""Coordinate row-lattice theorem for the paired translated defect packet.

This strengthens the abstract Smith calculation for the M=2,E=3,R=B=1
family.  In the native translated-relation coordinates, the row lattice of
the combined colour/jet readout is exactly

    direct_sum_s (2 Z e_(s,0) + Z e_(s,1)).

The certificate is the degree-two polynomial identity Q(z) J(z)=diag(2,1).
Its finite lower-Toeplitz truncations are valid for every q, including the
first and last two boundary cells.
"""

from __future__ import annotations

import sympy as sp

from t4_actual_production_schur_equations import smith_factors
from t4_translated_defect_four_face import (
    J0,
    J1,
    J2,
    J_SYMBOL,
    Z,
    interleaved_joint_readout,
)


Q_SYMBOL = sp.Matrix(
    [
        [
            -990 - 1112 * Z - Z**2,
            746 + 7 * Z**2,
            -977 - 758 * Z - 56 * Z**2,
            -752 - 543 * Z - 56 * Z**2,
        ],
        [
            701 + 788 * Z + Z**2,
            -528 - 5 * Z**2,
            693 + 538 * Z + 40 * Z**2,
            532 + 385 * Z + 40 * Z**2,
        ],
    ]
)

Q_COEFFICIENTS = tuple(
    Q_SYMBOL.applyfunc(lambda entry: sp.Poly(entry, Z).nth(degree))
    for degree in range(3)
)


def lower_toeplitz_q(q: int) -> sp.Matrix:
    """Finite convolution operator attached to Q(z)."""

    result = sp.zeros(2 * q, 4 * q)
    for row_cell in range(q):
        for readout_cell in range(q):
            displacement = row_cell - readout_cell
            if 0 <= displacement < len(Q_COEFFICIENTS):
                result[
                    2 * row_cell : 2 * row_cell + 2,
                    4 * readout_cell : 4 * readout_cell + 4,
                ] = Q_COEFFICIENTS[displacement]
    return result


def coordinate_lattice_basis(q: int) -> sp.Matrix:
    """Rows generate direct_sum_s (2 Z e_(s,0) + Z e_(s,1))."""

    return sp.diag(*([2, 1] * q))


def main(q_max: int = 10) -> None:
    diagonal = sp.diag(2, 1)

    # This single polynomial identity proves all finite-q generator
    # identities: lower triangular Toeplitz multiplication is truncated
    # polynomial convolution, with no contribution from negative cells.
    assert (Q_SYMBOL * J_SYMBOL).applyfunc(sp.expand) == diagonal

    # Conversely, every coefficient in the first column of every J_k is
    # even.  Hence every row of every finite readout belongs to the claimed
    # coordinate lattice.
    for block in (J0, J1, J2):
        assert all(int(entry) % 2 == 0 for entry in block[:, 0])

    records = {}
    for q in range(1, q_max + 1):
        joint = interleaved_joint_readout(q)
        target = coordinate_lattice_basis(q)
        certificate = lower_toeplitz_q(q)

        # Explicit inclusion target lattice <= row lattice.
        assert certificate * joint == target

        # Explicit reverse inclusion: dividing native even coordinates by
        # two is integral.  This is stronger than comparing Smith factors.
        coordinate_membership = joint * target.inv()
        assert all(entry.q == 1 for entry in coordinate_membership)

        if q <= 7:
            assert smith_factors(joint) == (1,) * q + (2,) * q
        records[q] = {
            "shape": joint.shape,
            "explicit_generator_identity": True,
            "reverse_coordinate_membership": True,
        }

    row_norm = max(
        sum(
            abs(Q_COEFFICIENTS[degree][row, column])
            for degree in range(3)
            for column in range(4)
        )
        for row in range(2)
    )
    column_norm = max(
        sum(
            abs(Q_COEFFICIENTS[degree][row, column])
            for degree in range(3)
            for row in range(2)
        )
        for column in range(4)
    )
    assert row_norm == 5998
    assert column_norm == 3593

    print(
        {
            "family": "M=2,E=3,R=B=1, all q>=1",
            "polynomial_identity": "Q(z)J(z)=diag(2,1)",
            "degree_Q": 2,
            "finite_certificate_bandwidth": 2,
            "coordinate_row_lattice":
                "direct_sum_s (2 Z e_(s,0) + Z e_(s,1))",
            "coordinate_quotient": "(Z/2Z)^q",
            "smith_factors": "1^q,2^q",
            "largest_smith_factor": 2,
            "certificate_row_l1_bound": row_norm,
            "certificate_column_l1_bound": column_norm,
            "boundary_correction_required": False,
            "complete_four_face_complex_claimed": False,
            "regression": records,
            "T4_PAIRED_DEFECT_COORDINATE_ROW_LATTICE": "PASS",
        }
    )


if __name__ == "__main__":
    main()
