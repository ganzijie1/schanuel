#!/usr/bin/env python3
"""Audit the Ferrers-survivor basis against every actual preterminal kernel.

The pivot argument is characteristic zero and uniform.  Equality with the
complete Hermite left kernel is tested over finite fields and is therefore
reported only as finite evidence, not as a general theorem.
"""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ANALYZER = load("analyze-logproduct-stirling-hilbert.py", "preterminal_analyzer")
FERRERS = load("check-ferrers-weyl-edge-syzygies.py", "preterminal_ferrers")
BASE = FERRERS.BASE


def mod_fraction(value, prime: int) -> int:
    return value.numerator % prime * pow(value.denominator % prime, -1, prime) % prime


def survivor_c(L: int, H: int) -> int:
    if H <= 3:
        return 0
    return min(L - 1, H - 1 - 2 * ((H - 1) // 3))


def survivor_columns(L: int, cutoff: int):
    B = 2 * L + 1
    columns = []
    metadata = []
    H = 0
    while True:
        c = survivor_c(L, H)
        r = FERRERS.relation_power(c, H)
        shifts = cutoff - B * r
        if shifts <= 0:
            # The survivor depth is nondecreasing in H.
            if FERRERS.relation_power(survivor_c(L, H + 1), H + 1) * B >= cutoff:
                break
            H += 1
            continue
        for q in range(shifts):
            lower = FERRERS.ferrers_relation(L, c, H, q)
            upper = BASE.reflect(lower)
            columns.extend((lower, upper))
            metadata.extend(((c, H, r, q, "lower"), (c, H, r, q, "upper")))
        H += 1
        assert H < 4 * cutoff + 4
    return columns, metadata


def pivot_label(L: int, item):
    _c, H, r, q, chart = item
    top = q + r * (2 * L + 1)
    lower_angular = H - L - top
    return (top, lower_angular if chart == "lower" else -lower_angular)


def check_pivot_theorem(L: int, columns, metadata):
    """Verify the hypotheses of the uniform monic-pivot proof."""
    pivots = [pivot_label(L, item) for item in metadata]
    assert len(set(pivots)) == len(pivots)
    for column, item, pivot in zip(columns, metadata, pivots):
        assert pivot in column and column[pivot] != 0, (L, item, pivot)
        top = pivot[0]
        assert all(label[0] <= top for label in column)
        assert [label for label in column if label[0] == top] == [pivot]

        # Lower and upper pivots are disjoint because the lower pivot is
        # strictly negative in angular degree.
        _c, H, r, q, chart = item
        if chart == "lower":
            assert H - L - (q + r * (2 * L + 1)) < 0
    return len(pivots)


def check_boundary_normal_form(L: int, cutoff: int, metadata):
    """Endpoint pivots are exactly the two outer angular intervals."""
    B = 2 * L + 1
    by_order = {}
    for item in metadata:
        pivot = pivot_label(L, item)
        by_order.setdefault(pivot[0], set()).add(pivot[1])
    for order in range(cutoff):
        block = order // B
        depth = (3 * block + 1) // 2
        predicted = set(range(-L - order, -L - order + depth))
        predicted.update(range(L + order - depth + 1, L + order + 1))
        assert by_order.get(order, set()) == predicted, (
            L,
            cutoff,
            order,
            sorted(by_order.get(order, set())),
            sorted(predicted),
        )
    return sum(len(values) for values in by_order.values())


def check_case(L: int, cutoff: int, prime: int):
    B = 2 * L + 1
    terminal_shell = (8 * L * L + 11 * L + 4) // 4
    # Rows have q<T.  Hence T=terminal_shell is the last cutoff before the
    # first terminal row q=terminal_shell is adjoined.
    assert cutoff <= terminal_shell
    basis, labels, sparse_rows = ANALYZER.labeled_rows(L, cutoff, prime)
    label_index = {label: i for i, label in enumerate(labels)}
    source = nmod_mat(len(basis), len(labels), prime)
    for j, row in enumerate(sparse_rows):
        for i, value in row.items():
            source[i, j] = value

    columns, metadata = survivor_columns(L, cutoff)
    pivot_count = check_pivot_theorem(L, columns, metadata)
    boundary_pivot_count = check_boundary_normal_form(L, cutoff, metadata)
    assert boundary_pivot_count == pivot_count
    relation_matrix = nmod_mat(len(labels), len(columns), prime)
    for j, column in enumerate(columns):
        for label, value in column.items():
            assert label in label_index, (L, cutoff, metadata[j], label)
            relation_matrix[label_index[label], j] = mod_fraction(value, prime)

    residue = source * relation_matrix
    assert residue == nmod_mat(len(basis), len(columns), prime)
    survivor_rank = relation_matrix.rank()
    assert survivor_rank == pivot_count
    full_nullity = len(labels) - source.rank()
    return {
        "L": L,
        "T": cutoff,
        "prime": prime,
        "survivors": len(columns),
        "survivor_rank": survivor_rank,
        "full_nullity": full_nullity,
        "deficit": full_nullity - survivor_rank,
    }


def cutoffs_for(L: int, exhaustive: bool, last_only: bool = False):
    B = 2 * L + 1
    terminal_shell = (8 * L * L + 11 * L + 4) // 4
    if last_only:
        return [terminal_shell]
    if exhaustive:
        return range(1, terminal_shell + 1)
    return sorted({B, 2 * B - 1, min(4 * B, terminal_shell), terminal_shell})


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2, 3, 4])
    parser.add_argument("--exhaustive", action="store_true")
    parser.add_argument("--last-only", action="store_true")
    parser.add_argument("--primes", nargs="*", type=int, default=[1_000_003])
    args = parser.parse_args()

    checked = 0
    first_deficit = None
    samples = []
    for prime in args.primes:
        for L in args.degrees:
            for T in cutoffs_for(L, args.exhaustive, args.last_only):
                result = check_case(L, T, prime)
                checked += 1
                if result["deficit"] and first_deficit is None:
                    first_deficit = result
                if T == (8 * L * L + 11 * L + 4) // 4:
                    samples.append(result)
    print({"checked": checked, "first_preterminal_deficit": first_deficit})
    print({"last_preterminal_samples": samples})
    if first_deficit is None:
        print("PASS (finite audit): no preterminal Ferrers-survivor deficit in tested range")
    else:
        raise SystemExit(f"first preterminal deficit: {first_deficit}")
