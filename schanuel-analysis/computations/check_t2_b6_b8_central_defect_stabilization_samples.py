#!/usr/bin/env python3
"""Exact low-memory B=6,7,8 central-defect stabilization samples."""

from __future__ import annotations

from functools import reduce
from itertools import combinations
from math import gcd
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from check_t2_actual_postframe_gamma2_transverse_gram import actual_integral_frame, wedge
from check_t2_fixed_b5_second_plucker_direction import compound2, primitive, wedge4
from t2_actual_central_transversality_open_point import compound_two, contraction_two
from t2_boundary_signed_cone import boundary_data
from t2_defect_quotient_minor import missing_coordinate_constraints, recovery_map
from t2_grassmann_graph_state import kernel_basis
from t2_invariant_quotient_section import construct_section
from t2_kernel_invariant_flag import constant_flag_basis
from t2_local_graph_gauge import UPPER_COL_J, diagonal_powers


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T2-B6-B8-CENTRAL-DEFECT-STABILIZATION-SAMPLES.md"
PAIRS = tuple(combinations(range(10), 2))
SHEAR = sp.Matrix([[1, -1], [0, 1]])
NODE = sp.Matrix([[1, 3], [1, 6]])


def denominator(vector: sp.MatrixBase) -> int:
    return int(reduce(sp.ilcm, (sp.denom(value) for value in vector), 1))


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    )


def joint_minor_gcd(matrix: sp.MatrixBase) -> int:
    result = 0
    for i, j in combinations(range(matrix.rows), 2):
        result = gcd(
            result,
            abs(int(matrix[i, 0] * matrix[j, 1] - matrix[j, 0] * matrix[i, 1])),
        )
    return result


def primitive_bottom_row(B: int) -> sp.Matrix:
    covectors = boundary_data(B)["bottom_covectors"]
    rational = sp.Matrix(
        [[
            covectors[0, i] * covectors[1, j]
            - covectors[0, j] * covectors[1, i]
            for i, j in PAIRS
        ]]
    )
    return primitive(rational)[0].T.T


def sample_base(B: int) -> dict[str, object]:
    data = boundary_data(B)
    constraints, outgoing = missing_coordinate_constraints(B)
    kernel = sp.Matrix.hstack(*constraints.nullspace())
    vector_recovery = sp.eye(10)
    steps = 0
    if B % 2 == 0:
        vector_recovery = recovery_map(B, data["defect_color"]) * sp.eye(10)[:8, :]
        steps = 1
    defect = compound2(vector_recovery) * compound_two(outgoing) * contraction_two(constraints)

    frame, _ = actual_integral_frame(B)
    p_raw = wedge(frame[:, 0], frame[:, 1])
    p_prim, _, p_content = primitive(p_raw)

    pivots = list(constraints.rref()[1])
    small_inverse = constraints[:, pivots].inv()
    right_inverse = sp.zeros(10, 2)
    for local, ambient in enumerate(pivots):
        right_inverse[ambient, :] = small_inverse[local, :]

    tau0 = wedge4(data["pre_defect"])
    tau_image = defect * tau0
    witness = next(i for i in range(p_raw.rows) if p_raw[i])
    scale = sp.cancel(p_raw[witness] / tau_image[witness])
    assert defect * (scale * tau0) == p_raw
    tau_prim = scale * tau0 / p_content
    assert defect * tau_prim == p_prim

    return {
        "B": B,
        "data": data,
        "defect": defect,
        "kernel": kernel,
        "right_inverse": right_inverse,
        "p_prim": p_prim,
        "tau_prim": tau_prim,
        "steps": steps,
        "beta": primitive_bottom_row(B),
    }


def optimal_return(beta_row: sp.Matrix, target: sp.Matrix) -> tuple[int, sp.Matrix] | None:
    first = beta_row * target
    u, v = int(first[0, 0]), int(first[0, 1])
    content = gcd(abs(u), abs(v))
    x, y, divisor = map(int, sp.gcdex(u, v))
    if divisor < 0:
        x, y, divisor = -x, -y, -divisor
    assert divisor == content

    # All Bezout second rows are obtained by adding multiples of first/content.
    # Choose one whose sheared second coordinate is divisible by 3.
    for t in range(3):
        second = sp.Matrix([[
            -y + t * (u // content),
            x + t * (v // content),
        ]])
        returned = sp.Matrix.vstack(first, second)
        sheared = returned * SHEAR
        if all(int(sheared[row, 1]) % 3 == 0 for row in range(2)):
            assert returned.det() == content
            assert smith_factors(returned) == (1, content)
            return content, returned
    return None


def candidate(base: dict[str, object], i: int, j: int) -> dict[str, object] | None:
    defect = base["defect"]
    kernel = base["kernel"]
    right_inverse = base["right_inverse"]
    p_prim = base["p_prim"]
    tau_prim = base["tau_prim"]
    assert all(isinstance(x, sp.MatrixBase) for x in (
        defect, kernel, right_inverse, p_prim, tau_prim
    ))

    sigma_raw = wedge4(right_inverse.row_join(kernel[:, [i, j]]))
    q_raw = defect * sigma_raw
    if q_raw == sp.zeros(45, 1):
        return None
    q_prim, q_den, q_content = primitive(q_raw)
    target = sp.Matrix.hstack(p_prim, q_prim)
    if target.rank() != 2 or joint_minor_gcd(target) != 1:
        return None

    sigma_q = sp.Rational(q_den, q_content) * sigma_raw
    sigma_tilde = sigma_q - tau_prim
    assert defect * sigma_tilde == q_prim - p_prim
    returned = optimal_return(base["beta"], target)
    if returned is None:
        return None
    content, return_matrix = returned
    comparison = return_matrix * SHEAR * NODE.inv()
    assert all(sp.denom(value) == 1 for value in comparison)
    assert smith_factors(comparison) == (1, content // 3)
    return {
        "pair": (i, j),
        "target": target,
        "q_scale": sp.Rational(q_den, q_content),
        "sigma_den": denominator(sigma_q),
        "tau_den": denominator(tau_prim),
        "sheared_den": denominator(sigma_tilde),
        "return_content": content,
        "return_matrix": return_matrix,
        "comparison": comparison,
    }


def actual_weighted_gram(base: dict[str, object], target: sp.Matrix) -> sp.Matrix:
    data = base["data"]
    final_color = data["recovered_color"] or data["defect_color"]
    variable, _, _, section, _, _ = construct_section()
    target_frame = section.subs(variable, 4).row_join(
        kernel_basis() * constant_flag_basis()
    )
    coordinate_map = target_frame.inv(method="DM") * diagonal_powers(
        sp.Integer(final_color), UPPER_COL_J
    )
    columns = compound2(coordinate_map) * (target * SHEAR)
    gram = (columns.T * columns).applyfunc(sp.cancel)
    assert gram[0, 0] > 0 and gram.det() > 0
    return gram


def audit_sample(B: int) -> dict[str, object]:
    base = sample_base(B)
    valid = []
    for i, j in combinations(range(8), 2):
        item = candidate(base, i, j)
        if item is not None:
            valid.append(item)
    assert valid
    valid.sort(key=lambda x: (
        x["return_content"], x["sheared_den"], x["sigma_den"], x["pair"]
    ))
    selected = valid[0]
    gram = actual_weighted_gram(base, selected["target"])
    selected.update({
        "steps": base["steps"],
        "gram_num_bits": int(sp.numer(gram.det())).bit_length(),
        "gram_den_bits": int(sp.denom(gram.det())).bit_length(),
        "valid_count": len(valid),
    })
    return selected


def reused_pair_minor_gcd(B: int) -> int:
    base = sample_base(B)
    sigma = wedge4(base["right_inverse"].row_join(base["kernel"][:, [0, 1]]))
    q_prim = primitive(base["defect"] * sigma)[0]
    return joint_minor_gcd(sp.Matrix.hstack(base["p_prim"], q_prim))


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "B6_COMPLETE_CENTRAL_DEFECT: PASS",
        "B6_SECOND_DIRECTION_PAIR: (0,7)",
        "B6_LITERAL_BOTTOM_RETURN_SMITH: (1,54)",
        "B7_SECOND_DIRECTION_PAIR: (2,3)",
        "B7_LITERAL_BOTTOM_RETURN_SMITH: (1,96)",
        "B8_SECOND_DIRECTION_PAIR: (1,7)",
        "B8_SHEARED_SOURCE_DENOMINATOR: 197",
        "B8_LITERAL_BOTTOM_RETURN_SMITH: (1,96)",
        "FIXED_PAIR_0_1_UNIFORM_PRIMITIVITY: FALSE",
        "FIRST_NAIVE_STABILIZATION_FAILURE: B6_FIXED_PAIR_MINOR_GCD_2",
        "SAMPLE_UNIFORM_RATIONAL_OR_POLYNOMIAL_PATTERN: NOT_ESTABLISHED",
        "ALL_B_STABILIZATION: NOT_PROVED",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    results = {B: audit_sample(B) for B in (6, 7, 8)}
    expected = {
        6: ((0, 7), 1, 1, 1, 54, 18, 602, 28),
        7: ((2, 3), 0, 1, 1, 96, 32, 622, 31),
        8: ((1, 7), 1, 197, 197, 96, 32, 840, 31),
    }
    for B, values in expected.items():
        result = results[B]
        observed = (
            result["pair"], result["steps"], result["sigma_den"],
            result["sheared_den"], result["return_content"],
            abs(int(result["comparison"].det())), result["gram_num_bits"],
            result["gram_den_bits"],
        )
        assert observed == values, (B, observed)
        print(f"B={B}: pair={result['pair']}, steps={result['steps']}, "
              f"source_den={result['sheared_den']}, return={result['return_content']}")

    assert {B: reused_pair_minor_gcd(B) for B in (6, 7, 8)} == {
        6: 2, 7: 1, 8: 13
    }
    check_report_contract()
    print("fixed pair (0,1) joint minor gcds: B6=2, B7=1, B8=13")
    print("all selected actual weighted Grams: positive definite")
    print("uniform all-B pattern: not established")
    print("T2_B6_B8_CENTRAL_DEFECT_STABILIZATION_SAMPLES: PASS")


if __name__ == "__main__":
    main()
