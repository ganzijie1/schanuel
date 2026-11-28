"""Low-memory joint-growth height ledger for the actual Phi_q columns.

The script checks the universal l1 bound on small exact parameter boxes and
then audits the Roy exponents.  It keeps maximum column height, cardinality,
and raw Hadamard determinant charges as separate quantities.
"""

from __future__ import annotations

from fractions import Fraction
from math import comb, factorial

import sympy as sp


def falling(value: int, degree: int) -> int:
    if degree < 0 or degree > value:
        return 0
    return factorial(value) // factorial(value - degree)


def exact_phi_column_norm(mode: int, euler: int, R: int, B: int) -> int:
    total = 0
    for colour in range(B + 1):
        for ordinary in range(R + 1):
            for shift in range(ordinary + 1):
                derivative = ordinary - shift
                if derivative > euler:
                    continue
                entry = (
                    2 ** (mode * colour)
                    * comb(ordinary, shift)
                    * mode**shift
                    * falling(euler, derivative)
                    * colour ** (euler - derivative)
                )
                total += abs(entry)
    return total


def phi_bound(M: int, E: int, R: int, B: int) -> int:
    degree_base = max(1, M + E - 2)
    return (
        (R + 1)
        * (B + 1) ** E
        * 2 ** ((M - 1) * B)
        * degree_base**R
    )


def exact_phi_max(M: int, E: int, R: int, B: int) -> int:
    return max(
        exact_phi_column_norm(mode, euler, R, B)
        for mode in range(M)
        for euler in range(E)
    )


def main() -> None:
    checked_boxes = 0
    sharpest_ratio = Fraction(0, 1)
    representative = {}
    for M in range(1, 4):
        for E in range(1, 5):
            for R in range(0, 4):
                for B in range(0, 4):
                    actual = exact_phi_max(M, E, R, B)
                    bound = phi_bound(M, E, R, B)
                    assert actual <= bound
                    checked_boxes += 1
                    ratio = Fraction(actual, bound)
                    sharpest_ratio = max(sharpest_ratio, ratio)
                    if (M, E, R, B) in ((1, 1, 0, 0), (2, 3, 1, 1), (3, 4, 3, 3)):
                        representative[(M, E, R, B)] = (actual, bound)

    # A weighted second-order Roy derivation on the fixed Koszul generators.
    U, V, W, mode = sp.symbols("U V W m", nonnegative=True, integer=True)
    F = V - U**2
    G = W - U * V

    def delta_m(poly):
        return sp.expand(
            sp.diff(poly, U)
            + mode * V * sp.diff(poly, V)
            + mode * W * sp.diff(poly, W)
        )

    derivatives = {
        "dF": delta_m(F),
        "d2F": delta_m(delta_m(F)),
        "dG": delta_m(G),
        "d2G": delta_m(delta_m(G)),
    }
    assert derivatives == {
        "dF": mode * V - 2 * U,
        "d2F": mode**2 * V - 2,
        "dG": -U * V * mode - V + W * mode,
        "d2G": -U * V * mode**2 - 2 * V * mode + W * mode**2,
    }

    # Coefficient l1 norms of every J_2 block are O((m+1)^2); the factor two
    # in the lower-middle Hasse block is included explicitly.
    for m_value in range(17):
        coefficient_norms = []
        for expression in derivatives.values():
            polynomial = sp.Poly(expression.subs(mode, m_value), U, V, W)
            coefficient_norms.append(sum(abs(c) for c in polynomial.coeffs()))
        assert max(coefficient_norms) <= 4 * (m_value + 1) ** 2
        assert 2 * max(coefficient_norms[0], coefficient_norms[2]) <= 8 * (
            m_value + 1
        ) ** 2

    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    s0 = Fraction(32, 25)
    s1 = Fraction(33, 50)
    u = Fraction(27, 20)

    # q,R=N^t0, B=N^t1, E=N^s0, M=N^s1.
    column_exponents = {
        "binary_mode_colour": s1 + t1,
        "euler_colour_power": s0,
        "ordinary_degree_power": t0,
        "second_conormal": Fraction(0, 1),  # only O(log N) in log height
        "collar_return": Fraction(0, 1),  # log((q+1)(E-1))=O(log N)
    }
    column_exponent = max(column_exponents.values())
    assert column_exponent == s0
    assert u - column_exponent == Fraction(7, 100)

    count_exponents = {
        "source_columns": t0 + s1 + s0,
        "target_rows": 2 * t0 + t1,
        # Canonically t0<s0, hence q<E.  The exact min-sum gives
        # |collar|=Theta(M*E*q), while the surviving bulk is Theta(M*q^2).
        "collar_cells": s1 + s0 + t0,
        "cancellable_bulk_cells": s1 + 2 * t0,
    }
    raw_phi_rank_exponent = min(
        count_exponents["source_columns"], count_exponents["target_rows"]
    )
    raw_hadamard_exponent = raw_phi_rank_exponent + column_exponent
    raw_collar_determinant_exponent = count_exponents["collar_cells"]
    assert raw_phi_rank_exponent == Fraction(3, 1)
    assert raw_hadamard_exponent == Fraction(107, 25)
    assert raw_hadamard_exponent > u
    assert t0 < s0
    assert raw_collar_determinant_exponent == Fraction(157, 50)
    assert raw_collar_determinant_exponent > u

    print(
        {
            "phi_l1_theorem": "(R+1)(B+1)^E 2^((M-1)B) max(1,M+E-2)^R",
            "checked_parameter_boxes": checked_boxes,
            "sharpest_actual_over_bound": str(sharpest_ratio),
            "representative_actual_bound": representative,
            "second_hasse_coefficient_bound": "8(M+1)^2",
            "roy_scaling": {
                "q,R": str(t0),
                "B": str(t1),
                "E": str(s0),
                "M": str(s1),
                "u": str(u),
            },
            "log_max_column_component_exponents": {
                key: str(value) for key, value in column_exponents.items()
            },
            "log_max_column_exponent": str(column_exponent),
            "column_margin_u_minus_g": str(u - column_exponent),
            "count_exponents": {
                key: str(value) for key, value in count_exponents.items()
            },
            "raw_hadamard_exponent": str(raw_hadamard_exponent),
            "raw_collar_determinant_exponent": str(
                raw_collar_determinant_exponent
            ),
            "crc6_per_column_smallness_subcritical": True,
            "raw_gram_or_determinant_subcritical": False,
            "hilbert_rank_multiplier_used_in_crc6": False,
            "primitive_quotient_or_bulk_cancellation_still_required": True,
            "JOINT_GROWTH_HEIGHT_LEDGER": "PASS",
        }
    )


if __name__ == "__main__":
    main()
