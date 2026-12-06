#!/usr/bin/env python3
"""Check whether finite-wall ITL defects are absorbed by the old-row image."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import nmod_mat

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "modp", HERE / "check-local-surjectivity-modp.py")
assert SPEC is not None and SPEC.loader is not None
MODP = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODP)


def select_columns(A, indices, p):
    out = nmod_mat(A.nrows(), len(indices), p)
    for i in range(A.nrows()):
        for j, old in enumerate(indices):
            out[i, j] = A[i, old]
    return out


def hstack(left, right, p):
    out = nmod_mat(left.nrows(), left.ncols() + right.ncols(), p)
    for i in range(out.nrows()):
        for j in range(left.ncols()):
            out[i, j] = left[i, j]
        for j in range(right.ncols()):
            out[i, left.ncols() + j] = right[i, j]
    return out


def audit(s, p):
    B, _chart, _labels, rows, M = MODP.modular_matrix(s, p)
    P = M.transpose()
    kernel, nullity = P.nullspace()
    row_index = {row: i for i, row in enumerate(rows)}
    old = [i for i, (q, _d) in enumerate(rows) if q < B]
    O = select_columns(P, old, p)
    old_rank = O.rank()
    reports = []
    for name, dq, dd in (("T", 1, 0), ("X", 1, 1), ("Y", 1, 2)):
        failures = []
        for j in range(nullity):
            shifted = nmod_mat(len(rows), 1, p)
            for i, (q, d) in enumerate(rows):
                target = (q + dq, d + dd)
                if target in row_index:
                    shifted[row_index[target], 0] += kernel[i, j]
            image = P * shifted
            if image.rank() != 0:
                failures.append(image)
        if failures:
            F = nmod_mat(P.nrows(), len(failures), p)
            for j, col in enumerate(failures):
                for i in range(P.nrows()):
                    F[i, j] = col[i, 0]
            outside = hstack(O, F, p).rank() - old_rank
        else:
            outside = 0
        # Check the stronger-looking but independently useful old-image
        # closure: shift every old label and compare its image with O.
        shifted_old = nmod_mat(P.nrows(), len(old), p)
        for j, i in enumerate(old):
            q, d = rows[i]
            target = (q + dq, d + dd)
            if target in row_index:
                source_col = row_index[target]
                for z in range(P.nrows()):
                    shifted_old[z, j] = P[z, source_col]
        old_closure_defect = hstack(O, shifted_old, p).rank() - old_rank
        reports.append({"operator": name, "failures": len(failures),
                        "outside_old_image_rank": outside,
                        "old_image_closure_defect": old_closure_defect})
    return {"s": s, "prime": p, "shape": (P.nrows(), P.ncols()),
            "kernel_dimension": nullity, "old_rank": old_rank,
            "reports": reports,
            "relative_ITL": all(x["outside_old_image_rank"] == 0
                                for x in reports),
            "old_image_stable": all(
                x["old_image_closure_defect"] == 0 for x in reports)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[1, 2])
    parser.add_argument("--prime", type=int, default=1000003)
    args = parser.parse_args()
    for s in args.pages:
        print(audit(s, args.prime), flush=True)
