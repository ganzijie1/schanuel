#!/usr/bin/env python3
"""Audit corrected-WI relative matrices and the triangle/half block split."""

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


ACTUAL = load("check-actual-triangular-jet-modp.py", "wi_blocks_actual")
SHELL = ACTUAL.SHELL


def submatrix(matrix, rows, columns, prime):
    return nmod_mat([[matrix[i, j] for j in columns] for i in rows], prime)


def ferrers_labels(s: int, n: int):
    B = s*s+3*s+1
    J = B+s
    return ([(J-j, n+2-j, "current" if j == 0 else "old")
             for j in range(n)]
            + [(J-(n-1)-b, 2+b,
                "current" if n == 1 and b == 0 else "old")
               for b in range((n+1)//2)])


def audit(s: int, n: int, prime: int, allow_pivot_fallback: bool = False):
    level = s-n
    pages = [SHELL.page_data(s, m, prime) for m in (level, level+1)]
    raw = [page[0] for page in pages]
    row_labels, source_labels = pages[0][1], pages[0][2]
    B = s*s+3*s+1
    R = 2*(s+1)**2
    lower_count = B*R
    boundary_labels = row_labels[lower_count:]

    kernels = [SHELL.residual_boundary_kernel(page, lower_count, prime)
               for page in raw]
    quotient = SHELL.quotient_basis(kernels[0], kernels[1], prime)
    labels = ferrers_labels(s, n)
    missing_closed_labels = [label for label in labels
                             if label not in boundary_labels]
    if missing_closed_labels:
        if not allow_pivot_fallback:
            raise ValueError(
                "closed Ferrers coordinates lie outside the actual boundary "
                f"for (s,n)=({s},{n}): {missing_closed_labels}; "
                "rerun with allow_pivot_fallback=True to use actual quotient "
                "pivots")
        label_indices = SHELL.pivot_columns(quotient)
        labels = [boundary_labels[i] for i in label_indices]
        coordinate_kind = "actual_quotient_pivots_missing_closed_labels"
    else:
        label_indices = [boundary_labels.index(label) for label in labels]
        coordinate_kind = "closed_ferrers"
    coordinate_minor = submatrix(
        quotient, list(range(quotient.nrows())), label_indices, prime)
    assert coordinate_minor.nrows() == coordinate_minor.ncols()
    if coordinate_minor.rank() != quotient.nrows():
        if not allow_pivot_fallback:
            raise ValueError(
                "closed Ferrers coordinate minor is singular "
                f"for (s,n)=({s},{n}) modulo {prime}; "
                "rerun with allow_pivot_fallback=True to use actual quotient "
                "pivots")
        label_indices = SHELL.pivot_columns(quotient)
        labels = [boundary_labels[i] for i in label_indices]
        coordinate_minor = submatrix(
            quotient, list(range(quotient.nrows())), label_indices, prime)
        coordinate_kind = "actual_quotient_pivots_singular_closed_minor"
    assert coordinate_minor.rank() == quotient.nrows()
    quotient = coordinate_minor.inv()*quotient

    boundaries = [ACTUAL.normalized_boundary(
        raw[i], s, level+i, lower_count, prime) for i in range(2)]
    delta = boundaries[1]-boundaries[0]
    source_pivots = ACTUAL.predicted_source_pivots(n, s)
    source_indices = [source_labels.index(label) for label in source_pivots]
    relative = quotient*delta
    minor = submatrix(relative, list(range(relative.nrows())),
                      source_indices, prime)
    assert minor.rank() == minor.nrows()

    triangle = n
    half = (n+1)//2
    A = submatrix(minor, list(range(triangle)),
                  list(range(triangle)), prime)
    Bblock = submatrix(minor, list(range(triangle)),
                       list(range(triangle, triangle+half)), prime)
    C = submatrix(minor, list(range(triangle, triangle+half)),
                  list(range(triangle)), prime)
    D = submatrix(minor, list(range(triangle, triangle+half)),
                  list(range(triangle, triangle+half)), prime)
    strict = C.rank() == 0
    factors = None
    if A.rank() == triangle:
        schur = D-C*A.inv()*Bblock
        factors = {
            "triangle_det": int(A.det()),
            "half_schur_det": int(schur.det()),
            "product": int(A.det()*schur.det()),
        }
        assert factors["product"] == int(minor.det())

    return {
        "s": s, "n": n, "level": level, "prime": prime,
        "corrected_wi_dimension": (1 if (s, n) == (1, 1)
                                    else triangle+half),
        "formal_dimension": triangle+half,
        "current_endpoint_exception": ((s, n) == (1, 1)),
        "row_labels_triangle_then_half": tuple(labels),
        "row_coordinate_kind": coordinate_kind,
        "missing_closed_ferrers_labels": tuple(missing_closed_labels),
        "source_pivots_triangle_then_half": tuple(source_pivots),
        "relative_minor": tuple(tuple(int(minor[i, j])
                                      for j in range(minor.ncols()))
                                for i in range(minor.nrows())),
        "det": int(minor.det()),
        "block_ranks": {"A": A.rank(), "B": Bblock.rank(),
                        "C": C.rank(), "D": D.rank()},
        "old_correction_strictly_raises_family_filtration": strict,
        "det_factors_when_A_invertible": factors,
    }


def corrected_page_one(prime: int):
    """Audit the endpoint quotient in CWI(1,1)."""
    shell = SHELL.audit(1, prime)["shells"][0]
    assert shell["distance"] == 1
    assert shell["shell_rank"] == 1
    assert shell["boundary_pivots"] == [(6, 2, "current")]
    return {
        "s": 1, "n": 1, "prime": prime,
        "formal_dimension": 2,
        "endpoint_kernel_dimension": 1,
        "corrected_wi_dimension": 1,
        "surviving_half_coordinate": (6, 2, "current"),
        "missing_triangle_coordinate": (6, 3, "current"),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--pages", nargs="+", type=int, default=[2, 3])
    parser.add_argument("--primes", nargs="+", type=int,
                        default=[1_000_003, 1_000_033])
    parser.add_argument("--allow-pivot-fallback", action="store_true")
    args = parser.parse_args()
    stable = {}
    for prime in args.primes:
        print(corrected_page_one(prime), flush=True)
        for s in args.pages:
            for n in range(1, s+1):
                report = audit(s, n, prime, args.allow_pivot_fallback)
                key = (s, n)
                signature = (report["row_labels_triangle_then_half"],
                             report["source_pivots_triangle_then_half"],
                             report["block_ranks"],
                             report["old_correction_strictly_raises_family_filtration"])
                assert key not in stable or stable[key] == signature
                stable[key] = signature
                print(report, flush=True)
    if 2 in args.pages:
        assert audit(2, 1, args.primes[0], args.allow_pivot_fallback)[
            "old_correction_strictly_raises_family_filtration"]
    if 3 in args.pages:
        assert not audit(3, 2, args.primes[0], args.allow_pivot_fallback)[
            "old_correction_strictly_raises_family_filtration"]
    print("PASS: corrected-WI relative minors completed for requested pages")
