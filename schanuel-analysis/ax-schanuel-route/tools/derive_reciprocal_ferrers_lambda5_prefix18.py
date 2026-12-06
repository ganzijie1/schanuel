"""Derive the Lambda_5 prefix-18 Wronskian by the Sylvester identity.

Let F be the certified 16-column prefix, g=(5,0), and h=(1,4).  For the
unnormalized Euler Wronskians and delta=x*d/dx-y*d/dy,

    W(F) W(F,g,h) = W(W(F,g), W(F,h)).

The determinants stored here have their positive exponential column gauges
removed.  If lambda_B and lambda_C are the sums of the column exponent
weights, the normalized identity is therefore

    A*D = B*delta(C)-C*delta(B)+(lambda_C-lambda_B)*B*C.

The three expensive source minors are cached as sparse integer coefficient
tables with SHA-256 checksums.  Cache files are generated data; every load
checks the column list and coefficient hash before use.
"""

from __future__ import annotations

import gzip
import hashlib
import json
from pathlib import Path
import time

import sympy as sp

try:
    from .explore_reciprocal_ferrers_lambda3 import (
        PAIRS,
        log_wronskian_for_pairs,
        x,
        y,
    )
except ImportError:
    from explore_reciprocal_ferrers_lambda3 import (
        PAIRS,
        log_wronskian_for_pairs,
        x,
        y,
    )


CACHE_DIRECTORY = (
    Path(__file__).resolve().parent
    / "cache"
    / "reciprocal_wronskians_corrected_kernel"
)


def canonical_terms(polynomial: sp.Poly) -> list[list[int | str]]:
    return [
        [int(i), int(j), str(coefficient)]
        for (i, j), coefficient in sorted(polynomial.as_dict().items())
    ]


def terms_hash(terms: list[list[int | str]]) -> str:
    payload = json.dumps(terms, separators=(",", ":"), ensure_ascii=True).encode()
    return hashlib.sha256(payload).hexdigest()


def cache_path(name: str) -> Path:
    return CACHE_DIRECTORY / f"{name}.json.gz"


def save_polynomial(
    name: str, pairs: tuple[tuple[int, int], ...], polynomial: sp.Poly
) -> None:
    CACHE_DIRECTORY.mkdir(parents=True, exist_ok=True)
    terms = canonical_terms(polynomial)
    data = {
        "variables": ["x", "y"],
        "pairs": [list(pair) for pair in pairs],
        "terms": terms,
        "sha256": terms_hash(terms),
    }
    with gzip.open(cache_path(name), "wt", encoding="ascii") as handle:
        json.dump(data, handle, separators=(",", ":"), ensure_ascii=True)


def load_polynomial(name: str, pairs: tuple[tuple[int, int], ...]) -> sp.Poly | None:
    path = cache_path(name)
    if not path.exists():
        return None
    with gzip.open(path, "rt", encoding="ascii") as handle:
        data = json.load(handle)
    assert data["variables"] == ["x", "y"]
    assert data["pairs"] == [list(pair) for pair in pairs]
    assert data["sha256"] == terms_hash(data["terms"])
    coefficients = {
        (int(i), int(j)): sp.Integer(coefficient)
        for i, j, coefficient in data["terms"]
    }
    return sp.Poly.from_dict(coefficients, (x, y), domain=sp.ZZ)


def load_or_compute(
    name: str, pairs: tuple[tuple[int, int], ...]
) -> sp.Poly:
    cached = load_polynomial(name, pairs)
    if cached is not None:
        print(
            f"{name}: loaded {len(cached.terms())} terms from verified cache",
            flush=True,
        )
        return cached
    started = time.perf_counter()
    expression = log_wronskian_for_pairs(pairs)
    polynomial = sp.Poly(expression, x, y, domain=sp.ZZ)
    save_polynomial(name, pairs, polynomial)
    print(
        f"{name}: computed {len(polynomial.terms())} terms in "
        f"{time.perf_counter() - started:.1f}s and cached",
        flush=True,
    )
    return polynomial


def delta(polynomial: sp.Poly) -> sp.Poly:
    return sp.Poly(
        x * sp.diff(polynomial.as_expr(), x)
        - y * sp.diff(polynomial.as_expr(), y),
        x,
        y,
        domain=sp.ZZ,
    )


def exponent_weight(pairs: tuple[tuple[int, int], ...]) -> sp.Expr:
    return sum(i * x - j * y for i, j in pairs)


def main() -> None:
    prefix16 = tuple(PAIRS[:16])
    prefix17 = tuple(PAIRS[:17])
    alternate17 = prefix16 + ((1, 4),)

    a = load_or_compute("lambda5_prefix16", prefix16)
    b = load_or_compute("lambda5_prefix17", prefix17)
    c = load_or_compute("lambda5_alternate17_1_4", alternate17)

    started = time.perf_counter()
    gauge_correction = sp.Poly(
        exponent_weight(alternate17) - exponent_weight(prefix17),
        x,
        y,
        domain=sp.ZZ,
    )
    assert gauge_correction.as_expr() == -4 * (x + y)
    numerator = b * delta(c) - c * delta(b) + gauge_correction * b * c
    quotient, remainder = sp.div(numerator, a, domain=sp.ZZ)
    assert remainder.is_zero
    print(
        "Sylvester division: exact,",
        f"numerator_terms={len(numerator.terms())},",
        f"quotient_terms={len(quotient.terms())},",
        f"elapsed={time.perf_counter() - started:.1f}s",
        flush=True,
    )
    expected_pairs = prefix17 + ((1, 4),)
    save_polynomial("lambda5_prefix18_sylvester", expected_pairs, quotient)

    coefficient, factors = sp.factor_list(quotient.as_expr())
    print(f"prefix18 coefficient={coefficient}", flush=True)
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
