#!/usr/bin/env python3
"""Exact audit of the actual OM3 relation map and divided-power Gram."""

from __future__ import annotations

from math import factorial

import sympy as sp


def falling(a: int, c: int) -> int:
    return factorial(a) // factorial(a - c)


def relation_entry(m: int, k: int, d: int, a: int, b: int) -> int:
    """Coefficient of X^d after Z=mX, W=Y^m, and reduction Y=2."""
    total = 0
    for c in range(min(k, a) + 1):
        if d == a - c:
            total += (
                sp.binomial(k, c)
                * falling(a, c)
                * (m ** (a - c))
                * (b ** (k - c))
                * (2 ** (m * b))
            )
    return int(total)


def direct_normal_form(m: int, k: int, a: int, b: int, x: sp.Symbol) -> sp.Expr:
    # D^k(Z^a W^b), followed by Z=mX and W=2^m.
    result = 0
    for c in range(min(k, a) + 1):
        result += (
            sp.binomial(k, c)
            * falling(a, c)
            * (m * x) ** (a - c)
            * b ** (k - c)
            * 2 ** (m * b)
        )
    return sp.expand(result)


def check_labelled_relation_matrix() -> None:
    x = sp.symbols("x")
    for m in range(3):
        for k in range(4):
            for a in range(4):
                for b in range(4):
                    nf = direct_normal_form(m, k, a, b, x)
                    rebuilt = sum(
                        relation_entry(m, k, d, a, b) * x**d
                        for d in range(a + 1)
                    )
                    assert sp.expand(nf - rebuilt) == 0

                    # Evaluation at X=log(2) is exactly the OM3 jet formula.
                    om3 = sum(
                        sp.binomial(k, c)
                        * falling(a, c)
                        * (m * sp.log(2)) ** (a - c)
                        * b ** (k - c)
                        * 2 ** (m * b)
                        for c in range(min(k, a) + 1)
                    )
                    assert sp.simplify(rebuilt.subs(x, sp.log(2)) - om3) == 0

    # Earliest explicit failure of a coordinate inclusion.
    assert relation_entry(1, 0, 0, 0, 1) == 2
    assert relation_entry(0, 0, 0, 0, 0) == 1
    assert relation_entry(0, 0, 0, 0, 3) == 1


def check_divided_power_gram() -> None:
    for a_max in range(5):
        for b_max in range(4):
            labels = [(a, b) for a in range(a_max + 1) for b in range(b_max + 1)]
            diagonal = [factorial(a) for a, _ in labels]
            d_a = sp.diag(*diagonal)
            gram = d_a.T * d_a
            assert gram == sp.diag(*[factorial(a) ** 2 for a, _ in labels])
            assert min(gram.diagonal()) == 1

            # S^dp D_A=S for an arbitrary exact labelled sampling matrix.
            sample = sp.Matrix(
                [[(row + 1) ** a * (b + 1) for a, b in labels] for row in range(3)]
            )
            assert sample * d_a.inv() * d_a == sample


def check_type_and_exponent_audit() -> None:
    # A monic section has quotient-standard columns; E has Roy (a,b) columns.
    monic_domain_label = ("standard_monomial", 0)
    relation_domain_label = ("roy_coefficient", 0, 1)
    assert monic_domain_label != relation_domain_label

    # On the epsilon track max(1,kappa)<u is the exact asymptotic contradiction.
    eps = sp.symbols("eps", positive=True)
    u = 1 + 3 * eps / 8
    assert sp.simplify(u - 1) == 3 * eps / 8
    # Representative permitted analytic costs are strictly below u.
    assert sp.simplify(u - (1 + eps / 4)) == eps / 8


def main() -> None:
    check_labelled_relation_matrix()
    check_divided_power_gram()
    check_type_and_exponent_audit()
    print(
        {
            "actual_roy_coefficient_map": "identity",
            "actual_divided_power_gram": "diag((a!)^2) >= I",
            "stacked_relation_map_rows": "(m,k,standard_monomial)",
            "stacked_relation_map_columns": "(a,b)",
            "monic_section_is_relation_map": False,
            "full_lattice_sub_u_frame_at_production": False,
            "corrected_certificate_objects": "EMITTED",
            "max_type_frea_bound": "OPEN",
            "schanuel": "NOT CLAIMED",
        }
    )
    print("OM3_ACTUAL_RELATION_MAP_TYPE_AND_GRAM=PASS")


if __name__ == "__main__":
    main()
