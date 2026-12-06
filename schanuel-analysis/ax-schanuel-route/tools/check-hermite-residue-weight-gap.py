#!/usr/bin/env python3
"""Test the filtered Hermite-residue condition HRF of Note 1110."""

from __future__ import annotations

import argparse
import importlib.util
from math import comb
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "cross_depth", HERE / "check-cross-depth-lift-ledger.py")
assert SPEC is not None and SPEC.loader is not None
CD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CD)


def audit(s: int, prime: int = 1_000_003, lam: int = 2):
    D = 2*s + 1
    B = s*s + 3*s + 1
    J = B + s
    d0 = 2*s*s + 10*s + 2
    types = tuple((a, r, v) for a in range(D+1)
                  for r in range(a+1)
                  for v in range((D-a-r)//2+1))
    type_index = {kind: i for i, kind in enumerate(types)}
    width = B*len(types)

    def row(q: int, d: int):
        values = [0]*width
        for u in range(min(B-1, q)+1):
            offset = u*len(types)
            for i, kind in enumerate(types):
                values[offset+i] = CD.coefficient(kind, d, q-u, prime)
        return values

    low_labels = [(q, d) for d in range(D+1) for q in range(J)]
    intermediate_labels = [(q, d) for d in range(D+1, d0)
                           for q in range(J)]
    rows = {label: row(*label)
            for label in low_labels + intermediate_labels}
    intermediate_labels = [label for label in intermediate_labels
                           if any(rows[label])]

    def lambda_power(exponent: int):
        if exponent >= 0:
            return pow(lam, exponent, prime)
        return pow(pow(lam, -exponent, prime), -1, prime)

    def residue(q: int, d: int):
        """lambda^(d-q) P_(q,d) - P_(q,d) C_lambda^hon."""
        base = rows[(q, d)]
        answer = [0]*width
        row_scalar = lambda_power(d-q)
        for u in range(B):
            offset = u*len(types)
            for i, (a, r, v) in enumerate(types):
                total = 0
                vmax = (D-a-r)//2
                # At lambda=2,
                # ((1+z)^2-1)^v=(2z+z^2)^v.
                for j in range(v, min(2*v, vmax)+1):
                    hermite = (comb(v, j-v)
                               * pow(2, 2*v-j, prime)) % prime
                    total += (lambda_power(a-u) * hermite
                              * base[offset+type_index[(a, r, j)]])
                answer[offset+i] = (row_scalar*base[offset+i]-total) % prime
        return answer

    cutoff = D-J+2
    basis = ([rows[label] for label in intermediate_labels
              if label[1]-label[0] >= cutoff]
             + [rows[label] for label in low_labels
                if label[1]-label[0] >= cutoff])
    residue_rows = [residue(*label) for label in intermediate_labels
                    if label[1]-label[0] >= cutoff]
    basis_rank = nmod_mat(basis, prime).rank()
    augmented_rank = nmod_mat(basis+residue_rows, prime).rank()

    first_failure = None
    for weight in sorted({d-q for q, d in intermediate_labels}, reverse=True):
        filtered_basis = ([rows[label] for label in intermediate_labels
                           if label[1]-label[0] >= weight]
                          + [rows[label] for label in low_labels
                             if label[1]-label[0] >= weight])
        filtered_residue = [residue(*label) for label in intermediate_labels
                            if label[1]-label[0] == weight]
        rank0 = nmod_mat(filtered_basis, prime).rank()
        rank1 = nmod_mat(filtered_basis+filtered_residue, prime).rank()
        if rank1 != rank0:
            first_failure = {
                "weight": weight,
                "basis_rank": rank0,
                "augmented_rank": rank1,
                "excess": rank1-rank0,
            }
            break

    return {
        "s": s,
        "prime": prime,
        "gap_cutoff": cutoff,
        "intermediate_rows": len(intermediate_labels),
        "gap_basis_rank": basis_rank,
        "gap_augmented_rank": augmented_rank,
        "gap_excess": augmented_rank-basis_rank,
        "first_filtered_failure": first_failure,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[1, 2, 3])
    parser.add_argument("--prime", type=int, default=1_000_003)
    args = parser.parse_args()
    for page in args.pages:
        report = audit(page, args.prime)
        print(report, flush=True)
        assert report["gap_excess"] > 0
        assert report["first_filtered_failure"] is not None
    print("PASS: HRF fails in the actual raw-t coefficient matrices")
