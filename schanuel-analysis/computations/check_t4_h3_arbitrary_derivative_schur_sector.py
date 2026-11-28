"""Exact low-rank audit for arbitrary confluent derivative subsets.

The computation is intentionally restricted to s <= 3: it enumerates all
minors exactly and therefore provides a regression certificate rather than an
asymptotic experiment.
"""

from __future__ import annotations

import itertools
from collections import defaultdict
from math import comb, factorial
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-ARBITRARY-DERIVATIVE-SCHUR-SECTOR-AUDIT.md"


def jet_matrix(s: int) -> sp.Matrix:
    n = s * s // 2
    return sp.Matrix(
        n,
        s * s,
        lambda h, c: (
            0
            if h < c % s
            else factorial(h) // factorial(h - c % s)
            * (c // s) ** (h - c % s)
        ),
    )


def multiplicities(selection: tuple[int, ...], s: int) -> tuple[int, ...]:
    return tuple(sum(c // s == j for c in selection) for j in range(s))


def initial_columns(m: tuple[int, ...], s: int) -> tuple[int, ...]:
    return tuple(j * s + r for j, count in enumerate(m) for r in range(count))


def enumerate_sector(s: int, external: bool) -> dict[str, object]:
    a = jet_matrix(s)
    b = sp.Matrix([s**h for h in range(a.rows)])
    size = a.rows - int(external)
    ratios: dict[tuple[int, ...], list[sp.Rational]] = defaultdict(list)
    total = sp.Integer(0)
    initial_total = sp.Integer(0)

    for selection in itertools.combinations(range(a.cols), size):
        m = multiplicities(selection, s)
        base_columns = initial_columns(m, s)
        if external:
            det = a[:, selection].row_join(b).det()
            base = a[:, base_columns].row_join(b).det()
        else:
            det = a[:, selection].det()
            base = a[:, base_columns].det()
        assert base != 0
        ratio = sp.Rational(det, base)
        ratios[m].append(ratio)
        total += det * det
        if selection == base_columns:
            initial_total += det * det

    max_abs = max(abs(value) for values in ratios.values() for value in values)
    max_sq_sum = max(sum(value * value for value in values) for values in ratios.values())
    has_nonintegral = any(value.q != 1 for values in ratios.values() for value in values)
    has_negative = any(value < 0 for values in ratios.values() for value in values)
    max_pattern_count = max(len(values) for values in ratios.values())
    assert max_pattern_count <= max(
        sp.prod(comb(s, count) for count in m) for m in ratios
    )
    return {
        "total": total,
        "initial_total": initial_total,
        "max_abs": max_abs,
        "max_sq_sum": max_sq_sum,
        "has_nonintegral": has_nonintegral,
        "has_negative": has_negative,
        "sector_count": len(ratios),
    }


def exact_checks() -> None:
    expected = {
        (2, False): (sp.Rational(1), False, True),
        (2, True): (sp.Rational(1), True, True),
        (3, False): (sp.Rational(12), True, True),
        (3, True): (sp.Rational(6), True, True),
    }
    for s in (2, 3):
        for external in (False, True):
            result = enumerate_sector(s, external)
            max_abs, nonintegral, negative = expected[(s, external)]
            assert result["max_abs"] == max_abs
            assert result["has_nonintegral"] is nonintegral
            assert result["has_negative"] is negative
            assert result["total"] >= result["initial_total"] > 0
            print(
                f"s={s} external={external} max|Phi|={result['max_abs']} "
                f"initial/full={result['initial_total']}/{result['total']} "
                f"negative={result['has_negative']} "
                f"nonintegral={result['has_nonintegral']}"
            )


def entropy_checks() -> None:
    # There are 2^(s^2) unrestricted nodewise derivative subsets.  At fixed
    # cardinality the central binomial coefficient still has s^2-scale log.
    for s in range(2, 20):
        n = s * s // 2
        count = comb(s * s, n)
        assert count <= 2 ** (s * s)
        assert count >= 2 ** (s * s) // (s * s + 1)


def report_checks() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "SUNKO_ARBITRARY_DERIVATIVE_DECODING:       APPLICABLE_WITH_COLLISION_CAVEAT",
        "SUNKO_BLACKBOX_PROVES_S2_BOUND:            FALSE",
        "RIBBON_STRUCTURE_FOR_ALL_SUBSETS:          FALSE",
        "INITIAL_SECTOR_EQUALS_FULL_PARTITION:      FALSE",
        "S2_FREE_ENERGY_EQUIVALENCE:                OPEN",
        "CANDIDATE_LIMIT_PROMOTED_TO_THEOREM:       FALSE",
        "SCHANUEL_PROVED:                           FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    exact_checks()
    entropy_checks()
    report_checks()
    print("PASS: arbitrary-derivative Schur-sector audit")


if __name__ == "__main__":
    main()
