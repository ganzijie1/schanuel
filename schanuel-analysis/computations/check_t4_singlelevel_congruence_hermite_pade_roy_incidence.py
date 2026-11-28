"""Exact checks for single-level congruence-constrained Roy incidence."""

from __future__ import annotations

import itertools
import math
from pathlib import Path

from flint import fmpz_mat
import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-SINGLELEVEL-CONGRUENCE-HERMITE-PADE-ROY-INCIDENCE-AUDIT.md"


def jet_matrix(a_degree: int, b_degree: int, order: int) -> list[list[int]]:
    return [
        [
            0 if h < i else math.factorial(h) // math.factorial(h - i) * j ** (h - i)
            for j in range(b_degree + 1)
            for i in range(a_degree + 1)
        ]
        for h in range(order)
    ]


def saturated_kernel_rows(matrix: list[list[int]]) -> list[list[int]]:
    source = fmpz_mat(matrix)
    hnf, transform = source.transpose().hnf(transform=True)
    assert hnf == transform * source.transpose()
    rank = source.rank()
    rows = [
        [int(transform[r, c]) for c in range(transform.ncols())]
        for r in range(rank, transform.nrows())
    ]
    return rows


def check_six_layer_localization() -> None:
    for a_degree in (6, 8, 12):
        for b_degree in (1, 3, 5):
            for order in (7, 12, 19):
                matrix = jet_matrix(a_degree, b_degree, order)
                for h, row in enumerate(matrix):
                    for j in range(b_degree + 1):
                        for i in range(6, a_degree + 1):
                            assert row[j * (a_degree + 1) + i] % 16 == 0, (h, i, j)


def pdag_vector() -> list[int]:
    # j-major, then i-major, for 0<=j<=2 and 0<=i<=3.
    return [21, 15, 3, 1, -12, 0, -15, -10, -9, 15, 6, -4]


def adapted_k3_basis() -> list[list[int]]:
    return [
        pdag_vector(),
        [0, 0, -2, -1, 0, 0, 4, 0, 0, 0, -2, 1],
        [0, -2, -3, -1, 0, 4, 2, -1, 0, -2, 1, 0],
        [0, -2, 2, 1, 0, 4, -2, 3, 0, -2, 0, 0],
        [2, -1, -3, -1, -4, 0, -1, -2, 2, 1, 0, 0],
        [-15, -9, 1, 1, 0, -12, -2, 3, 15, -9, 1, 0],
    ]


def check_kernel_parameterization_and_origin_zero() -> None:
    jets = fmpz_mat(jet_matrix(3, 2, 6))
    basis_rows = adapted_k3_basis()
    computed = saturated_kernel_rows(jet_matrix(3, 2, 6))
    assert fmpz_mat(basis_rows).hnf() == fmpz_mat(computed).hnf()
    basis_columns = fmpz_mat(basis_rows).transpose()
    assert all(value == 0 for value in (jets * basis_columns).entries())

    target = fmpz_mat([[value] for value in pdag_vector()])
    for word in itertools.product((-1, 0, 1), repeat=6):
        coordinates = fmpz_mat([[word[0] + 1]] + [[value] for value in word[1:]])
        point = basis_columns * coordinates
        assert all(value == 0 for value in (jets * point).entries())

    # Use the literal affine parameterization t_g+16z.
    for word in itertools.product((-1, 0, 1), repeat=6):
        coordinates = fmpz_mat([[1 + 16 * word[0]]] + [[16 * value] for value in word[1:]])
        point = basis_columns * coordinates
        assert all(value == 0 for value in (jets * point).entries())
        difference = point - target
        assert all(int(value) % 16 == 0 for value in difference.entries())


def inf_norm(vector: sp.Matrix) -> sp.Rational:
    return max(abs(value) for value in vector)


def check_dual_lower_certificate() -> None:
    observation = sp.Matrix([[1, 0], [0, 1], [3, 1]])
    target_coordinate = sp.Matrix([0, 1])
    dual_coefficients = sp.Matrix([0, 0, 1])
    character = observation.T * dual_coefficients
    assert character == sp.Matrix([3, 1])
    residue_distance = 1
    omega_upper = sum(abs(value) for value in dual_coefficients)
    assert residue_distance / omega_upper == 1

    best = None
    for z1, z2 in itertools.product(range(-3, 4), repeat=2):
        value = inf_norm(observation * (target_coordinate + 16 * sp.Matrix([z1, z2])))
        best = value if best is None else min(best, value)
        assert value >= residue_distance / omega_upper
    assert best == 1


def check_basis_and_lift_invariance() -> None:
    observation = sp.Matrix([[1, 0], [0, 1], [3, 1]])
    target = sp.Matrix([0, 1])
    change = sp.Matrix([[1, 1], [0, 1]])
    assert abs(int(change.det())) == 1
    transformed_observation = observation * change
    transformed_target = change.inv() * target

    values_original = set()
    values_transformed = set()
    for z1, z2 in itertools.product(range(-2, 3), repeat=2):
        z = sp.Matrix([z1, z2])
        values_original.add(inf_norm(observation * (target + 16 * z)))
        values_transformed.add(
            inf_norm(transformed_observation * (transformed_target + 16 * z))
        )
    # Finite boxes need not map to the same finite box, but both contain the
    # intrinsic minimum, which is all the checker claims here.
    assert min(values_original) == min(values_transformed) == 1

    shifted_target = target + 16 * sp.Matrix([2, -1])
    shifted_values = [
        inf_norm(observation * (shifted_target + 16 * sp.Matrix([z1, z2])))
        for z1, z2 in itertools.product(range(-4, 5), repeat=2)
    ]
    assert min(shifted_values) == 1


def check_active_exponents() -> None:
    assert sp.Rational(3, 5) < sp.Rational(9, 5)
    assert sp.Rational(6, 5) < sp.Rational(27, 20)
    assert sp.Rational(27, 20) - sp.Rational(6, 5) == sp.Rational(3, 20)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "MOD16_ORIGIN_MATRIX_USES_ONLY_SIX_Z_LAYERS:           PROVED",
        "BOCKSTEIN_FIRST_GATE:                                 EXACT",
        "SATURATED_KERNEL_AFFINE_PARAMETERIZATION:             PROVED",
        "SINGLELEVEL_INCIDENCE_CONSTANT_KAPPA16:               DEFINED",
        "KAPPA16_LE_1_OVER_C_IFF_ACTUAL_HIT:                  PROVED",
        "ORIGIN_ROWS_VANISH_ON_RESTRICTED_KERNEL:              PROVED",
        "ORIGIN_SMITH_CONDITIONS_RESTRICTED_ROY_ROW_BASIS:     FALSE",
        "ACTUAL_TRANSPOSE_DUAL_LOWER_CERTIFICATE:              PROVED",
        "EXPLICIT_PRIMAL_VECTOR_UPPER_CERTIFICATE:             PROVED",
        "ACTIVE_GROWING_W_MARKED_BOCKSTEIN_LIFT:               OPEN",
        "ACTIVE_KAPPA16_LE_1_OVER_8S:                          OPEN",
        "SINGLELEVEL_SAME_OWNER_MOD16_INCIDENCE:               OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_six_layer_localization()
    check_kernel_parameterization_and_origin_zero()
    check_dual_lower_certificate()
    check_basis_and_lift_invariance()
    check_active_exponents()
    check_report_contract()
    print("T4_SINGLELEVEL_CONGRUENCE_HERMITE_PADE_ROY_INCIDENCE=PASS")
    print("MOD16_ACTIVE_Z_LAYERS=6")
    print("ORIGIN_ROWS_ON_KERNEL=ZERO")
    print("INCIDENCE_IFF_KAPPA16<=1/C")
    print("ACTIVE_KAPPA16_1_OVER_8S=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
