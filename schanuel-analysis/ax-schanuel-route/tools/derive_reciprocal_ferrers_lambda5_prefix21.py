"""Derive the final Lambda_5 prefix-21 Wronskian by four covariant steps."""

from __future__ import annotations

import time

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


def cached(name: str, pairs: tuple[tuple[int, int], ...]) -> sp.Poly:
    result = load_polynomial(name, pairs)
    assert result is not None
    return result


def derive_and_save(
    name: str,
    output_pairs: tuple[tuple[int, int], ...],
    base_pairs: tuple[tuple[int, int], ...],
    g: tuple[int, int],
    h: tuple[int, int],
    a: sp.Poly,
    b: sp.Poly,
    c: sp.Poly,
) -> sp.Poly:
    started = time.perf_counter()
    result = sylvester_extension(base_pairs, g, h, a, b, c)
    save_polynomial(name, output_pairs, result)
    print(f"{name} derived in {time.perf_counter() - started:.1f}s", flush=True)
    return result


def main() -> None:
    prefixes = {size: tuple(PAIRS[:size]) for size in range(16, 22)}
    h = (2, 3)
    alternate_pairs = {
        size: prefixes[size - 1] + (h,) for size in range(17, 21)
    }

    p16 = load_or_compute("lambda5_prefix16", prefixes[16])
    p17 = load_or_compute("lambda5_prefix17", prefixes[17])
    a17 = load_or_compute("lambda5_alternate17_2_3", alternate_pairs[17])

    a18 = derive_and_save(
        "lambda5_alternate18_2_3",
        alternate_pairs[18],
        prefixes[16],
        (5, 0),
        h,
        p16,
        p17,
        a17,
    )
    p18 = cached("lambda5_prefix18_sylvester", prefixes[18])
    a19 = derive_and_save(
        "lambda5_alternate19_2_3",
        alternate_pairs[19],
        prefixes[17],
        (1, 4),
        h,
        p17,
        p18,
        a18,
    )
    p19 = cached("lambda5_prefix19_sylvester", prefixes[19])
    a20 = derive_and_save(
        "lambda5_alternate20_2_3",
        alternate_pairs[20],
        prefixes[18],
        (0, 5),
        h,
        p18,
        p19,
        a19,
    )
    p20 = cached("lambda5_prefix20_sylvester", prefixes[20])
    p21 = derive_and_save(
        "lambda5_prefix21_sylvester",
        prefixes[21],
        prefixes[19],
        (3, 2),
        h,
        p19,
        p20,
        a20,
    )

    coefficient, factors = sp.factor_list(p21.as_expr())
    print(f"prefix21 coefficient={coefficient}", flush=True)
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
