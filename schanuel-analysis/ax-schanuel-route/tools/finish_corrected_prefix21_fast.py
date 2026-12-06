"""Finish corrected prefix 21 with exact FLINT Sylvester divisions."""

from __future__ import annotations

import time

import sympy as sp

try:
    from .derive_reciprocal_ferrers_lambda5_prefix18 import (
        load_polynomial,
        save_polynomial,
    )
    from .explore_reciprocal_ferrers_lambda3 import PAIRS, x, y
    from .fast_covariant_sylvester import sylvester_quotient
except ImportError:
    from derive_reciprocal_ferrers_lambda5_prefix18 import (
        load_polynomial,
        save_polynomial,
    )
    from explore_reciprocal_ferrers_lambda3 import PAIRS, x, y
    from fast_covariant_sylvester import sylvester_quotient


def required(name: str, pairs: tuple[tuple[int, int], ...]) -> sp.Poly:
    polynomial = load_polynomial(name, pairs)
    assert polynomial is not None
    return polynomial


def main() -> None:
    base15 = tuple(PAIRS[:15])
    diagonal = tuple(PAIRS[15:21])
    h = diagonal[-1]
    current_pairs = base15 + (h,)
    current = required("corrected_degree5_source_0_5", current_pairs)

    for previous_index, g in enumerate(diagonal[:-1]):
        base_size = 15 + previous_index
        base_pairs = tuple(PAIRS[:base_size])
        a = required(f"corrected_prefix{base_size}", base_pairs)
        b = required(f"corrected_prefix{base_size + 1}", tuple(PAIRS[: base_size + 1]))
        correction_x = h[0] - g[0]
        correction_y = g[1] - h[1]
        started = time.perf_counter()
        current = sylvester_quotient(
            a, b, current, correction_x, correction_y
        )
        current_pairs = base_pairs + (g, h)
        final = previous_index == len(diagonal) - 2
        name = (
            "corrected_prefix21"
            if final
            else f"corrected_alt_{h[0]}_{h[1]}_size{base_size + 2}"
        )
        output_pairs = tuple(PAIRS[:21]) if final else current_pairs
        save_polynomial(name, output_pairs, current)
        print(
            f"FLINT exact division {previous_index + 1}/5: "
            f"correction={correction_x}*x+{correction_y}*y "
            f"terms={len(current.terms())} seconds={time.perf_counter()-started:.3f}",
            flush=True,
        )

    coefficient, factor_list = sp.factor_list(current.as_expr())
    print(f"corrected prefix21 coefficient={coefficient}", flush=True)
    for factor, multiplicity in factor_list:
        polynomial = sp.Poly(factor, x, y)
        print(
            "factor",
            f"expression={factor if polynomial.total_degree() <= 2 else '<mixed>'}",
            f"multiplicity={multiplicity}",
            f"degree={polynomial.total_degree()}",
            f"bidegree=({polynomial.degree(x)},{polynomial.degree(y)})",
            f"terms={len(polynomial.terms())}",
            flush=True,
        )


if __name__ == "__main__":
    main()
