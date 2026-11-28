"""Trimmed 3n-state linearization and boundary-PBH checks for A=2 Z1.

The construction is symbolic in n.  Bounded controllability/observability
ranks are regression evidence, not an all-n proof.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import sympy as sp
from flint import fmpq, fmpq_mat


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "A2-Z1-TRIMMED-BOUNDARY-PBH.md"
sys.path.insert(0, str(Path(__file__).resolve().parent))

from check_a2_z1_block_casoratian_boundary_weyl import direct_orbit_matrix


def coefficient_matrix(matrix: sp.Matrix, variable: sp.Symbol, degree: int) -> sp.Matrix:
    return matrix.applyfunc(lambda entry: sp.expand(entry).coeff(variable, degree))


def trimmed_realization(n: int):
    lam = sp.symbols("lambda")
    direct, _ = direct_orbit_matrix(n, lam)
    W = direct[: 3 * n, :]
    M = W.T

    # Group polynomial rows by degrees 0, 1, 2.
    permutation = [3 * j + degree for degree in range(3) for j in range(n)]
    M = M[permutation, :]
    coefficients = [coefficient_matrix(M, lam, degree) for degree in range(3)]

    R0 = coefficients[0][:n, :]
    B0 = coefficients[0][n : 2 * n, :]
    B1 = coefficients[1][n : 2 * n, :]
    C0 = coefficients[0][2 * n :, :]
    C1 = coefficients[1][2 * n :, :]
    C2 = coefficients[2][2 * n :, :]
    leading = sp.Matrix.vstack(R0, B1, C2)
    leading_inverse = leading.inv()

    embed0 = sp.zeros(3 * n, n)
    embed0[:n, :] = sp.eye(n)
    embed12 = sp.zeros(3 * n, 2 * n)
    embed12[n:, :] = sp.eye(2 * n)

    D1 = B0 * leading_inverse * embed12
    D20 = C0 * leading_inverse * embed12
    D21 = C1 * leading_inverse * embed12

    K0 = sp.zeros(3 * n)
    K1 = sp.zeros(3 * n)
    K0[:n, : 2 * n] = D1
    K1[:n, :n] = sp.eye(n)
    K0[n : 2 * n, 2 * n :] = -sp.eye(n)
    K1[n : 2 * n, n : 2 * n] = sp.eye(n)
    K0[2 * n :, : 2 * n] = D20
    K1[2 * n :, : 2 * n] = D21
    K1[2 * n :, 2 * n :] = sp.eye(n)

    # The appended (m=n,k=0) orbit row is the replacement input column of M.
    boundary = direct[3 * n, :].T[permutation, :]
    boundary0 = boundary[:n, :]
    boundary1 = boundary[n : 2 * n, :]
    boundary2 = boundary[2 * n :, :]
    lifted = sp.Matrix.vstack(
        boundary1 - B0 * leading_inverse * embed0 * boundary0,
        sp.zeros(n, 1),
        boundary2 - (C0 + lam * C1) * leading_inverse * embed0 * boundary0,
    )

    # Divide lifted(lambda) by K0+lambda*K1.  Since K1 is invertible, the
    # remainder is a constant boundary input b.
    lifted_coefficients = [
        coefficient_matrix(lifted, lam, degree) for degree in range(3)
    ]
    K1_inverse = K1.inv()
    quotient1 = K1_inverse * lifted_coefficients[2]
    lifted_coefficients[1] -= K0 * quotient1
    lifted_coefficients[2] -= K1 * quotient1
    quotient0 = K1_inverse * lifted_coefficients[1]
    lifted_coefficients[0] -= K0 * quotient0
    lifted_coefficients[1] -= K1 * quotient0
    assert lifted_coefficients[1] == sp.zeros(3 * n, 1)
    assert lifted_coefficients[2] == sp.zeros(3 * n, 1)

    state = -K1_inverse * K0
    input_vector = K1_inverse * lifted_coefficients[0]
    select_last = sp.zeros(1, 3 * n)
    select_last[0, -1] = 1
    output_vector = (select_last * leading_inverse * embed12).row_join(
        sp.zeros(1, n)
    )
    quotient = quotient0 + lam * quotient1
    feedthrough = (
        select_last * leading_inverse * embed0 * boundary0
        + output_vector * quotient
    )[0]
    return {
        "lambda": lam,
        "M": M,
        "leading": leading,
        "K0": K0,
        "K1": K1,
        "A": state,
        "b": input_vector,
        "c": output_vector,
        "feedthrough": sp.expand(feedthrough),
        "direct": direct,
        "W": W,
    }


def krylov_ranks(A: sp.Matrix, b: sp.Matrix, c: sp.Matrix) -> tuple[int, int]:
    def convert(matrix: sp.Matrix) -> fmpq_mat:
        return fmpq_mat(
            [
                [
                    fmpq(int(sp.numer(entry)), int(sp.denom(entry)))
                    for entry in matrix.row(row)
                ]
                for row in range(matrix.rows)
            ]
        )

    dimension = A.rows
    exact_A = convert(A)
    control_columns = []
    vector = convert(b)
    for _ in range(dimension):
        control_columns.append(vector)
        vector = exact_A * vector
    controllability = fmpq_mat(
        [
            [control_columns[column][row, 0] for column in range(dimension)]
            for row in range(dimension)
        ]
    )

    observe_rows = []
    covector = convert(c)
    for _ in range(dimension):
        observe_rows.append(covector)
        covector = covector * exact_A
    observability = fmpq_mat(
        [
            [observe_rows[row][0, column] for column in range(dimension)]
            for row in range(dimension)
        ]
    )
    return controllability.rank(), observability.rank()


def check_transfer_regression(data: dict) -> None:
    """Check the exact transfer construction at regular rational fibers."""

    lam = data["lambda"]
    W = data["W"]
    direct = data["direct"]
    dimension = W.rows
    selector = sp.zeros(dimension, 1)
    selector[-1, 0] = 1
    ratios = []
    for value in (1, 2):
        W_value = W.subs(lam, value)
        boundary_value = direct[dimension, :].subs(lam, value)
        direct_transfer = (boundary_value * W_value.inv() * selector)[0]
        realized_transfer = data["feedthrough"].subs(lam, value) + (
            data["c"]
            * (value * sp.eye(dimension) - data["A"]).inv()
            * data["b"]
        )[0]
        assert sp.cancel(direct_transfer - realized_transfer) == 0
        pencil_value = data["K0"] + value * data["K1"]
        ratios.append(sp.cancel(data["M"].subs(lam, value).det() / pencil_value.det()))
    assert ratios[0] == ratios[1] != 0


def check_report_guards() -> None:
    text = " ".join(REPORT.read_text(encoding="utf-8").split())
    required = [
        "does not prove the two PBH ranks for every `n`",
        "two-chart condition remains sufficient rather than necessary",
        "trimmed `3n`-state pencil",
        "all-n controllability OPEN",
        "true Fitting gcd Delta_n OPEN",
        "Schanuel NOT CLAIMED",
    ]
    for phrase in required:
        assert phrase in text, phrase


def main(max_n: int) -> None:
    check_report_guards()
    records = []
    for n in range(3, max_n + 1):
        data = trimmed_realization(n)
        dimension = 3 * n
        assert data["K1"].det() == 1
        control_rank, observe_rank = krylov_ranks(data["A"], data["b"], data["c"])
        assert control_rank == dimension
        assert observe_rank == dimension
        records.append((n, dimension, control_rank, observe_rank))
        if n == 3:
            check_transfer_regression(data)

    print("conditional_trimmed_construction_identity", True)
    print("bounded_PBH_records", records)
    print("all_n_controllability_proved", False)
    print("all_n_observability_proved", False)
    print("all_n_two_chart_gcd_proved", False)
    print("true_fitting_gcd_proved", False)
    print("SCHANUEL", False)
    print("PASS")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-n", type=int, default=12)
    args = parser.parse_args()
    main(args.max_n)
