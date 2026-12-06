"""Derive the Lambda_5 prefix-20 Wronskian by three covariant steps."""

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


def main() -> None:
    prefix16 = tuple(PAIRS[:16])
    prefix17 = tuple(PAIRS[:17])
    prefix18 = tuple(PAIRS[:18])
    prefix19 = tuple(PAIRS[:19])
    prefix20 = tuple(PAIRS[:20])
    alternate17_pairs = prefix16 + ((3, 2),)
    alternate18_pairs = prefix17 + ((3, 2),)
    alternate19_pairs = prefix18 + ((3, 2),)

    a16 = load_or_compute("lambda5_prefix16", prefix16)
    b17 = load_or_compute("lambda5_prefix17", prefix17)
    c17 = load_or_compute("lambda5_alternate17_3_2", alternate17_pairs)

    started = time.perf_counter()
    alternate18 = sylvester_extension(
        prefix16, (5, 0), (3, 2), a16, b17, c17
    )
    save_polynomial("lambda5_alternate18_3_2", alternate18_pairs, alternate18)
    print(f"alternate 18 derived in {time.perf_counter() - started:.1f}s", flush=True)

    b18 = cached("lambda5_prefix18_sylvester", prefix18)
    started = time.perf_counter()
    alternate19 = sylvester_extension(
        prefix17, (1, 4), (3, 2), b17, b18, alternate18
    )
    save_polynomial("lambda5_alternate19_3_2", alternate19_pairs, alternate19)
    print(f"alternate 19 derived in {time.perf_counter() - started:.1f}s", flush=True)

    b19 = cached("lambda5_prefix19_sylvester", prefix19)
    started = time.perf_counter()
    prefix20_polynomial = sylvester_extension(
        prefix18, (0, 5), (3, 2), b18, b19, alternate19
    )
    save_polynomial("lambda5_prefix20_sylvester", prefix20, prefix20_polynomial)
    print(f"prefix 20 derived in {time.perf_counter() - started:.1f}s", flush=True)

    coefficient, factors = sp.factor_list(prefix20_polynomial.as_expr())
    print(f"prefix20 coefficient={coefficient}", flush=True)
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
