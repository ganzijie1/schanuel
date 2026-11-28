"""Exact checks for the fixed-node primitive-certificate no-go theorem."""

from __future__ import annotations

from math import comb
from pathlib import Path

import sympy as sp

from tropical_plucker_scan import (
    primitive_plucker_profile,
    prolongation_matrix_from_rows,
)
from two_flow_curve_quotient import quotient_data


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "FIXED-NODE-DERIVATIVE-PRIMITIVE-CERTIFICATE-NOGO.md"
T, Z, W = sp.symbols("T Z W")


def derivation(poly: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(poly, Z) + W * sp.diff(poly, W))


def veronese_pencil(additive_degree: int) -> sp.Matrix:
    values = list(range(additive_degree + 1))
    vandermonde = sp.Matrix(
        [[value**power for value in values] for power in range(additive_degree + 1)]
    )
    rational = (
        vandermonde
        * sp.diag(*[T - value for value in values])
        * vandermonde.inv()
    ).T
    denominator = sp.ilcm(*(sp.denom(entry) for entry in rational))
    return sp.expand(denominator * rational)


def columns_as_polynomials(matrix: sp.Matrix) -> list[sp.Expr]:
    return [
        sp.expand(sum(matrix[degree, k] * Z**degree for degree in range(matrix.rows)))
        for k in range(matrix.cols)
    ]


def reconstruct_source(jets: list[sp.Expr], node: int) -> tuple[sp.Expr, int]:
    count = len(jets)
    spectral = sp.Matrix(
        [[(j**k) * (node**j) for j in range(count)] for k in range(count)]
    )
    radial = []
    for k in range(count):
        radial.append(
            sp.expand(
                sum(
                    (-1) ** a * comb(k, a) * sp.diff(jets[k - a], Z, a)
                    for a in range(k + 1)
                )
            )
        )
    components = spectral.inv() * sp.Matrix(radial)
    denominator = sp.ilcm(
        *(sp.denom(coefficient) for item in components for coefficient in sp.Poly(item, Z, T).coeffs())
    )
    source = sp.expand(
        sum(denominator * components[j] * W**j for j in range(count))
    )
    return source, int(denominator)


def derivative_jets(source: sp.Expr, node: int, count: int) -> list[sp.Expr]:
    result = []
    current = source
    for _ in range(count):
        result.append(sp.expand(current.subs(W, node)))
        current = derivation(current)
    return result


def gcd_over_qt(polynomials: list[sp.Expr]) -> sp.Poly:
    domain = sp.QQ.frac_field(T)
    common = sp.Poly(polynomials[0], Z, domain=domain)
    for item in polynomials[1:]:
        common = sp.gcd(common, sp.Poly(item, Z, domain=domain))
    return common.monic()


def check_short_family() -> None:
    node = 2
    for additive_degree in (3, 5, 8):
        height = 7
        q0 = Z**additive_degree
        q1 = 1 - height * Z
        geometric = sum(height**i * Z**i for i in range(additive_degree))
        assert sp.expand(height**additive_degree * q0 + geometric * q1) == 1
        assert max(abs(int(value)) for value in sp.Poly(geometric, Z).all_coeffs()) == height ** (
            additive_degree - 1
        )
        source = sp.expand(
            node * (q0 - q1 + sp.diff(q0, Z))
            + (q1 - sp.diff(q0, Z)) * W
        )
        jets = derivative_jets(source, node, 2)
        assert sp.expand(jets[0] - node * q0) == 0
        assert sp.expand(jets[1] - node * q1) == 0


def check_veronese_family(additive_degree: int, node: int = 2) -> None:
    coefficient_matrix = veronese_pencil(additive_degree)
    jets = columns_as_polynomials(coefficient_matrix)
    assert gcd_over_qt(jets).degree() == 0

    for value in range(additive_degree + 1):
        specialized = [sp.Poly(item.subs(T, value), Z) for item in jets]
        common = specialized[0]
        for item in specialized[1:]:
            common = sp.gcd(common, item)
        assert common.degree() == 1
        assert common.eval(value) == 0

    large_value = additive_degree + 7
    specialized_large = [sp.Poly(item.subs(T, large_value), Z) for item in jets]
    common_large = specialized_large[0]
    for item in specialized_large[1:]:
        common_large = sp.gcd(common_large, item)
    assert common_large.degree() == 0

    source, denominator = reconstruct_source(jets, node)
    actual = derivative_jets(source, node, additive_degree + 1)
    for expected, observed in zip(jets, actual):
        assert sp.expand(observed - denominator * expected) == 0
    source_poly = sp.Poly(source, Z, W, T)
    assert source_poly.degree(Z) <= additive_degree
    assert source_poly.degree(W) <= additive_degree
    assert source_poly.degree(T) == 1

    full = prolongation_matrix_from_rows(coefficient_matrix)
    nonconstant_profile = primitive_plucker_profile(full[1:, :], T)
    full_profile = primitive_plucker_profile(full, T)
    assert nonconstant_profile == {
        "max_degree": additive_degree + 1,
        "gcd_degree": 0,
        "parameter_order": 0,
        "primitive_degree": additive_degree + 1,
    }
    assert full_profile == {
        "max_degree": additive_degree + 2,
        "gcd_degree": additive_degree + 1,
        "parameter_order": 1,
        "primitive_degree": 1,
    }
    defect = nonconstant_profile["primitive_degree"] - full_profile["primitive_degree"]
    assert defect == additive_degree

    slopes = []
    for value in (1009, 10007):
        specialized_full = prolongation_matrix_from_rows(coefficient_matrix.subs(T, value))
        data = quotient_data(specialized_full, 0)
        assert data is not None
        slopes.append(data["log_covolume"] / float(sp.log(value)))
    assert abs(slopes[-1] - additive_degree) < 1e-3
    print(
        f"A={additive_degree} K={additive_degree + 1} denominator={denominator} "
        f"profiles={nonconstant_profile}/{full_profile} defect={defect} "
        f"specialized_slope={slopes[-1]:.8f}"
    )


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "FIXED_NODE_ADDITIVE_PRIMITIVE_CERTIFICATE_BOUND:  REFUTED",
        "COUNTEREXAMPLE_IS_GENUINE_CONSECUTIVE_D_JETS:    PROVED",
        "GENERIC_AND_LARGE_SPECIALIZED_DERIVATIVE_GCD:    ONE",
        "CERTIFICATE_SLOPE_OVER_INPUT_SLOPE:              A",
        "PURE_ADDITIVE_B0_THRESHOLD_K_GE_A_PLUS_1:        PROVED",
        "FULL_D_K_GE_A_PLUS_1_RESCUE:                     FALSE",
        "GROWING_ORBIT_SAME_SOURCE_ROUTE:                  NOT_REFUTED",
        "SCHANUEL_PROVED:                                  FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    check_short_family()
    for additive_degree in (1, 2, 3):
        check_veronese_family(additive_degree)
    check_report_contract()
    print("FIXED_NODE_DERIVATIVE_PRIMITIVE_CERTIFICATE_NOGO_CHECK=PASS")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
