#!/usr/bin/env python3
"""Audit the honest coupled q0-shell elimination of the Newton matrix.

Columns are filtered by q0=min(i,j)+u+v and rows by their radial degree q.
The structural zero q<q0 makes the matrix block lower triangular.  At stage
q one must take the kernel of *all* earlier row blocks after adjoining the
new q0=q columns; restricting to one fixed shell gives a different object.

The finite full-rank checks below imply all prefix maps are onto: if a prefix
of rows had a relation, extending it by zero would be a relation among the
rows of the full square matrix.  This avoids basis-dependent repeated RREFs.
"""

from __future__ import annotations

import argparse
import importlib.util
from collections import Counter
from pathlib import Path

from flint import fmpz_mat, nmod_mat


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


NEWTON = load("check-newton-amplitude-central-staircase.py", "coupled_newton")


def data(L: int):
    _B, Q, size, _source_surplus = NEWTON.STAIR.ledger(L)
    labels = []
    for q in range(Q):
        left, right = NEWTON.STAIR.BASE.central_bounds(L, q)
        labels.extend((q, n) for n in range(left, right + 1))
    columns = NEWTON.STAIR.staircase(L, size)
    assert len(labels) == len(columns) == size
    return Q, labels, columns


def valuation(column):
    i, j, u, v = column
    return min(i, j) + u + v


def page_ledger(L: int, labels, columns):
    """Combinatorial dimensions of the coupled boundary states."""
    row_count = Counter(q for q, _n in labels)
    column_count = Counter(map(valuation, columns))
    Q = max(max(row_count), max(column_count)) + 1
    boundary = 0
    pages = []
    for q in range(Q):
        before = boundary + column_count[q]
        boundary = before - row_count[q]
        pages.append({
            "q": q,
            "new_columns": column_count[q],
            "new_rows": row_count[q],
            "domain_before_quotient": before,
            "predicted_page_rank": row_count[q],
            "boundary_after": boundary,
        })
    assert min(page["boundary_after"] for page in pages) >= 0
    assert pages[-1]["boundary_after"] == 0
    return pages


def matrix(L: int, labels, columns, prime: int | None):
    stirling = NEWTON.stirling2_table(max(q for q, _n in labels))
    if prime is None:
        result = fmpz_mat(len(labels), len(columns))
    else:
        result = nmod_mat(len(labels), len(columns), prime)
    for row, (q, n) in enumerate(labels):
        for col, column in enumerate(columns):
            # The test is a major speedup and is also the block-triangular
            # structural assertion on which the coupled filtration rests.
            if q < valuation(column):
                continue
            value = NEWTON.scaled_entry(q, n, column, stirling)
            if value:
                result[row, col] = value if prime is None else value % prime
    return result


def leading_block_ranks(L: int, labels, columns, prime: int):
    """Ranks of A_(q,q), only for comparison with the coupled page."""
    stirling = NEWTON.stirling2_table(max(q for q, _n in labels))
    Q = max(q for q, _n in labels) + 1
    answer = []
    for q in range(Q):
        rows = [(degree, n) for degree, n in labels if degree == q]
        cols = [column for column in columns if valuation(column) == q]
        block = nmod_mat(len(rows), len(cols), prime)
        for r, (degree, n) in enumerate(rows):
            for c, column in enumerate(cols):
                value = NEWTON.scaled_entry(degree, n, column, stirling)
                if value:
                    block[r, c] = value % prime
        answer.append(block.rank())
    return answer


def lowest_lex_q1_anchor_rank(L: int, labels, columns, prime: int):
    """Test the tempting first-columns anchor at the first nontrivial page."""
    rows = [(q, n) for q, n in labels if q <= 1]
    active = sorted((c for c in columns if valuation(c) <= 1),
                    key=lambda c: (valuation(c), c))
    anchor = active[:len(rows)]
    stirling = NEWTON.stirling2_table(1)
    block = nmod_mat(len(rows), len(anchor), prime)
    for r, (q, n) in enumerate(rows):
        for c, column in enumerate(anchor):
            value = NEWTON.scaled_entry(q, n, column, stirling)
            if value:
                block[r, c] = value % prime
    return block.rank(), len(rows)


def audit(L: int, primes):
    Q, labels, columns = data(L)
    pages = page_ledger(L, labels, columns)
    last_occupied_valuation = max(map(valuation, columns))
    assert last_occupied_valuation <= 5 * L
    pure_drain_rows = sum(
        page["new_rows"] for page in pages[last_occupied_valuation + 1:]
    )
    # Once the final structural valuation has entered, no new source column
    # can appear.  The remaining rows must drain exactly the accumulated
    # boundary state.  This is the combinatorial dimension equality behind
    # GLOBAL TAIL INJECTIVITY; it does not assert coefficient-level rank.
    assert all(page["new_columns"] == 0
               for page in pages[last_occupied_valuation + 1:])
    assert pages[last_occupied_valuation]["boundary_after"] == pure_drain_rows

    # Characteristic-zero certificates are still cheap in the first two
    # degrees.  Higher degrees are audited at two unrelated large primes.
    exact_rank = matrix(L, labels, columns, None).rank() if L <= 2 else None
    if exact_rank is not None:
        assert exact_rank == len(labels)

    modular_ranks = []
    leading_profiles = []
    lex_q1 = []
    for prime in primes:
        full = matrix(L, labels, columns, prime)
        modular_ranks.append(full.rank())
        leading_profiles.append(leading_block_ranks(L, labels, columns, prime))
        lex_q1.append(lowest_lex_q1_anchor_rank(L, labels, columns, prime))
    assert all(rank == len(labels) for rank in modular_ranks)
    assert all(profile == leading_profiles[0] for profile in leading_profiles[1:])
    assert all(value == lex_q1[0] for value in lex_q1[1:])

    leading = leading_profiles[0]
    for page, rank in zip(pages, leading):
        page["fixed_shell_leading_rank"] = rank
        page["rank_supplied_by_old_boundary"] = page["new_rows"] - rank
        assert 0 <= page["rank_supplied_by_old_boundary"] <= page["new_rows"]

    return {
        "L": L,
        "Q": Q,
        "size": len(labels),
        "exact_rank": exact_rank,
        "modular_ranks": dict(zip(primes, modular_ranks)),
        "lowest_lex_q1_anchor": lex_q1[0],
        "last_occupied_valuation": last_occupied_valuation,
        "pure_drain_rows": pure_drain_rows,
        "pages": pages,
    }


def compact(report):
    """Keep command-line output readable while retaining every page datum."""
    return {
        "L": report["L"],
        "Q": report["Q"],
        "size": report["size"],
        "exact_rank": report["exact_rank"],
        "modular_ranks": report["modular_ranks"],
        "lowest_lex_q1_anchor": report["lowest_lex_q1_anchor"],
        "last_occupied_valuation": report["last_occupied_valuation"],
        "pure_drain_rows": report["pure_drain_rows"],
        "new_columns": [p["new_columns"] for p in report["pages"]],
        "new_rows/page_rank": [p["new_rows"] for p in report["pages"]],
        "boundary_after": [p["boundary_after"] for p in report["pages"]],
        "fixed_shell_leading_rank": [
            p["fixed_shell_leading_rank"] for p in report["pages"]
        ],
        "old_boundary_rank": [
            p["rank_supplied_by_old_boundary"] for p in report["pages"]
        ],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2, 3, 4])
    parser.add_argument("--primes", nargs="*", type=int,
                        default=[1_000_003, 1_000_033])
    args = parser.parse_args()
    for degree in args.degrees:
        report = audit(degree, args.primes)
        print(compact(report), flush=True)
    print("PASS (finite audit): honest coupled shell pages have maximal rank")
