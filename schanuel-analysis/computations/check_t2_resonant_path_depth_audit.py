"""Exact resonant-path audit for nested harmonic terms in the T2 joint flag.

The checker identifies a genuine two-edge colour path inside the three
near-unipotent second-coordinate lines, then proves that the corresponding
joint-ray residue is nonresonant for z>0.  This is a local associated-graded
result, not an accumulated product theorem.
"""

from __future__ import annotations

import re
from pathlib import Path

import sympy as sp

from t2_grassmann_graph_state import kernel_basis
from t2_invariant_quotient_section import construct_section
from t2_kernel_invariant_flag import constant_flag_basis
from t2_local_graph_gauge import UPPER_COL_J
from t2_six_channel_amplitude_audit import laurent_coefficients
from t2_weighted_kernel_block import polynomial_kernel_solution


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T2-RESONANT-PATH-DEPTH-AUDIT.md"


def main() -> None:
    text = REPORT.read_text(encoding="utf-8")
    flat = re.sub(r"\s+", " ", text)
    for anchor in (
        "TWO-PASSAGE SUPPORT EXISTS; LEADING H^2 NOT ESTABLISHED",
        "7 -> 9 -> 5",
        "path product is `-3`",
        "local accumulated-remainder theorem remains open",
    ):
        assert anchor in flat

    e, z = sp.symbols("e z", positive=True)
    section_variable, _, _, section, _, _ = construct_section()
    section = section.subs(section_variable, e)
    kernel = kernel_basis()
    flag = constant_flag_basis()
    moving = sp.diag(sp.Matrix([[1, 0], [e, 1]]), sp.eye(6))
    frame = section.row_join(kernel * flag * moving)
    generator = (
        frame.inv(method="DM") * sp.diag(*UPPER_COL_J) * frame
    ).applyfunc(sp.cancel)

    # Full coordinates 5,7,9 are the second coordinate lines of the three
    # near-unipotent blocks C2,C1,C3 respectively.
    indices = (5, 7, 9)
    colour_residue = generator.extract(indices, indices)
    expected_colour = sp.Matrix([
        [-1, -9, 3],
        [0, 3, 0],
        [0, -1, 2],
    ])
    assert colour_residue == expected_colour
    assert generator[9, 7] == -1
    assert generator[5, 9] == 3
    assert generator[5, 9] * generator[9, 7] == -3

    # A stripped recurrence I+epsilon*G/k really contains the ordered
    # two-passage contribution -3 sum_{a<b}1/(ab).
    H, H2 = sp.symbols("H H2")
    ordered_pair_sum = (H**2 - H2) / 2
    isolated_two_path = sp.expand(-3 * ordered_pair_sum)
    assert isolated_two_path.coeff(H, 2) == sp.Rational(-3, 2)

    # Recover the exact mode first-order coefficients on the same invariant
    # second-coordinate lines.  They are (0,3,2).
    kernel_variable, _, _, numerator, denominator = polynomial_kernel_solution()
    numerator = numerator.subs(kernel_variable, e)
    denominator = denominator.subs(kernel_variable, e)
    flagged = (flag.inv() * numerator * flag / denominator).applyfunc(sp.cancel)
    regular_kernel = (
        moving.subs(e, e - 2).inv() * flagged * moving
    ).applyfunc(sp.cancel)
    t = sp.symbols("t")
    mode_residues = []
    expected_limits = (
        sp.Matrix([[1, 0], [1, 1]]),
        sp.Matrix([[1, 0], [-1, 1]]),
        sp.Matrix([[1, 0], [1, 1]]),
    )
    for block_index in range(3):
        block = regular_kernel[
            2 + 2 * block_index:4 + 2 * block_index,
            2 + 2 * block_index:4 + 2 * block_index,
        ]
        coefficients = laurent_coefficients(block, e, t, 2)
        assert coefficients[0] == expected_limits[block_index]
        # The second basis line is invariant under the leading Jordan block.
        assert coefficients[0][:, 1] == sp.Matrix([0, 1])
        mode_residues.append(coefficients[1][1, 1])
    assert tuple(mode_residues) == (0, 3, 2)

    # On j=e/z, the colour increment contributes z*G/e.  The restricted
    # joint residue is triangular and has distinct eigenvalues for z>0.
    joint_residue = sp.diag(*mode_residues) + z * colour_residue
    expected_joint = sp.Matrix([
        [-z, -9 * z, 3 * z],
        [0, 3 + 3 * z, 0],
        [0, -z, 2 + 2 * z],
    ])
    assert joint_residue == expected_joint
    lam = sp.symbols("lambda")
    characteristic = sp.factor(joint_residue.charpoly(lam).as_expr())
    expected_characteristic = sp.expand(
        (lam + z) * (lam - 3 - 3 * z) * (lam - 2 - 2 * z)
    )
    assert sp.expand(characteristic - expected_characteristic) == 0

    eigenvalues = (-z, 3 + 3 * z, 2 + 2 * z)
    gaps = tuple(sp.factor(eigenvalues[j] - eigenvalues[i])
                 for i in range(3) for j in range(i + 1, 3))
    assert gaps == (3 + 4 * z, 2 + 3 * z, -1 - z)
    assert all(gap != 0 for gap in gaps)
    # Positivity of z makes the first two gaps positive and the last negative.
    assert (gaps[0].subs(z, 1) > 0 and gaps[1].subs(z, 1) > 0
            and gaps[2].subs(z, 1) < 0)

    # The colour residue alone also has distinct eigenvalues.  Thus its Dyson
    # H^2 term is a basis-dependent expansion of powers, not a forced Jordan
    # logarithm.
    assert colour_residue.charpoly(lam).as_expr().factor() == (
        (lam + 1) * (lam - 3) * (lam - 2)
    )
    assert colour_residue.is_diagonalizable()

    print({
        "near_second_line_indices_C2_C1_C3": indices,
        "exact_colour_residue": colour_residue,
        "shortest_two_passage_path": (7, 9, 5),
        "path_coefficients": (-1, 3),
        "path_product": -3,
        "isolated_ordered_H2_coefficient": sp.Rational(-3, 2),
        "mode_inverse_e_diagonal_residues": tuple(mode_residues),
        "joint_ray_residue": joint_residue,
        "joint_ray_eigenvalue_gaps": gaps,
        "joint_ray_positive_z_resonance": False,
        "flag_support_forces_depth_one": False,
        "actual_leading_H_squared_proved": False,
        "accumulated_remainder_theorem_proved": False,
        "T2_RESONANT_PATH_DEPTH_AUDIT": "PASS",
    })


if __name__ == "__main__":
    main()
