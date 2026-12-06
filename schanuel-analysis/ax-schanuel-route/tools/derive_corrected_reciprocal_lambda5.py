"""Propagate the corrected degree-five fan by covariant Sylvester divisions."""

from __future__ import annotations

import sympy as sp

try:
    from .derive_reciprocal_ferrers_lambda5_prefix18 import (
        load_or_compute,
        load_polynomial,
        save_polynomial,
    )
    from .derive_reciprocal_ferrers_lambda5_prefix19 import sylvester_extension
    from .explore_reciprocal_ferrers_lambda3 import PAIRS, x, y
except ImportError:
    from derive_reciprocal_ferrers_lambda5_prefix18 import (
        load_or_compute,
        load_polynomial,
        save_polynomial,
    )
    from derive_reciprocal_ferrers_lambda5_prefix19 import sylvester_extension
    from explore_reciprocal_ferrers_lambda3 import PAIRS, x, y


def cached_prefix(size: int) -> sp.Poly:
    if size == 15:
        result = load_polynomial("corrected_prefix15", tuple(PAIRS[:15]))
    else:
        result = load_polynomial(f"corrected_prefix{size}", tuple(PAIRS[:size]))
    assert result is not None
    return result


def source(column: tuple[int, int]) -> sp.Poly:
    pairs = tuple(PAIRS[:15]) + (column,)
    return load_or_compute(
        f"corrected_degree5_source_{column[0]}_{column[1]}", pairs
    )


def main() -> None:
    base15 = tuple(PAIRS[:15])
    diagonal = tuple(PAIRS[15:21])
    for index, h in enumerate(diagonal):
        current_pairs = base15 + (h,)
        current = source(h)
        if index == 0:
            save_polynomial("corrected_prefix16", tuple(PAIRS[:16]), current)
        for previous_index in range(index):
            base_size = 15 + previous_index
            base_pairs = tuple(PAIRS[:base_size])
            g = diagonal[previous_index]
            a = cached_prefix(base_size)
            b = cached_prefix(base_size + 1)
            current = sylvester_extension(base_pairs, g, h, a, b, current)
            current_pairs = base_pairs + (g, h)
            name = (
                f"corrected_prefix{base_size + 2}"
                if previous_index == index - 1
                else f"corrected_alt_{h[0]}_{h[1]}_size{base_size + 2}"
            )
            output_pairs = (
                tuple(PAIRS[: base_size + 2])
                if previous_index == index - 1
                else current_pairs
            )
            save_polynomial(name, output_pairs, current)

        prefix_size = 16 + index
        determinant = cached_prefix(prefix_size)
        coefficient, factors = sp.factor_list(determinant.as_expr())
        print(f"corrected prefix{prefix_size} coefficient={coefficient}", flush=True)
        for factor, multiplicity in factors:
            polynomial = sp.Poly(factor, x, y)
            print(
                "factor",
                f"multiplicity={multiplicity}",
                f"degree={polynomial.total_degree()}",
                f"bidegree=({polynomial.degree(x)},{polynomial.degree(y)})",
                f"terms={len(polynomial.terms())}",
                flush=True,
            )


if __name__ == "__main__":
    main()
