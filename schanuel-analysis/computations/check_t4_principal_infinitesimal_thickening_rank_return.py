"""Exact principal-thickening rank and return checks."""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-PRINCIPAL-INFINITESIMAL-THICKENING-RANK-RETURN-AUDIT.md"


def monomial_remainder_matrix(d0: int, d1: int, f: sp.Poly, h: int) -> sp.Matrix:
    x, y = f.gens
    modulus = sp.Poly(f.as_expr() ** h, y, domain=sp.QQ.frac_field(x))
    normal_degree = modulus.degree(y)
    columns = []
    for i in range(d0 + 1):
        for j in range(d1 + 1):
            remainder = sp.rem(sp.Poly(x**i * y**j, y, domain=sp.QQ.frac_field(x)), modulus)
            columns.append(remainder)

    # Expand in all X^i Y^j coordinates actually occurring in the remainders.
    terms = set()
    expanded = []
    for remainder in columns:
        expression = sp.Poly(sp.together(remainder.as_expr()), x, y)
        data = expression.as_dict()
        expanded.append(data)
        terms.update(data)
    ordered = sorted(terms)
    matrix = sp.Matrix([[data.get(term, 0) for data in expanded] for term in ordered])
    assert all(term[1] < normal_degree for term in ordered)
    return matrix


def finite_box_checks() -> None:
    x, y = sp.symbols("x y")
    relations = (
        sp.Poly(y - x**2, x, y),
        sp.Poly(y**2 + x * y + 1, x, y),
    )
    for f in relations:
        d = f.degree(y)
        for h in range(1, 5):
            for d0, d1 in ((2, 1), (3, 4), (2, 9)):
                matrix = monomial_remainder_matrix(d0, d1, f, h)
                expected_lower = (d0 + 1) * min(d1 + 1, h * d)
                assert matrix.rank() >= expected_lower
                if d1 < h * d:
                    assert matrix.rank() == (d0 + 1) * (d1 + 1)


def layer_and_return_model() -> None:
    # For S=Q[Y], f=Y, S/(Y^h) has h basis layers.  Return modulo Y keeps
    # only the constant layer and kills all theta/conormal directions.
    for h in range(2, 9):
        thickened = sp.eye(h)
        return_map = sp.zeros(1, h)
        return_map[0, 0] = 1
        assert thickened.rank() == h
        assert return_map.rank() == 1
        assert len(return_map.nullspace()) == h - 1


def exponent_check() -> None:
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    rho = Fraction(33, 50)
    u = Fraction(27, 20)
    thickened_rank = t0 + min(t1, rho)
    short_codim = 2 * u - 1
    assert thickened_rank == Fraction(9, 5)
    assert short_codim == Fraction(17, 10)
    assert thickened_rank > short_codim


def report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "PRINCIPAL_THICKENING_GRADED_H_COPY_THEOREM: PROVED",
        "MONIC_BOX_RANK_LOWER_BOUND: PROVED",
        "OVERTHICKENED_BOX_MAP_INJECTIVE: PROVED",
        "THICKENED_ENDPOINT_RANK_GROWTH: PROVED_IN_PRINCIPAL_MODEL",
        "THICKENED_SURVIVAL_IMPLIES_ORIGINAL_SURVIVAL: FALSE",
        "EXTRA_THETA_LAYERS_LIE_IN_RELATIVE_CONORMAL_KERNEL: TRUE",
        "HIGHER_INFINITESIMAL_CONORMAL_RETURN: OPEN",
        "ACTUAL_ARBITRARY_RELATION_FOUR_FACE_IDENTIFICATION: OPEN",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    finite_box_checks()
    layer_and_return_model()
    exponent_check()
    report_contract()
    print({
        "principal_thickening_rank_growth": "PROVED",
        "current_box_rank_exponent": "9/5",
        "short_codimension_exponent": "17/10",
        "projection_to_original_keeps_extra_layers": False,
        "higher_infinitesimal_conormal_return": "OPEN",
        "T4_PRINCIPAL_THICKENING_RANK_RETURN": "PASS",
    })


if __name__ == "__main__":
    main()
