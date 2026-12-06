#!/usr/bin/env python3
"""Exact rational FACE-2 certificates for the L=2,3 base widths."""

import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "endpoint", HERE / "check-general-endpoint-reflection-blocks.py")
ENDPOINT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ENDPOINT)


def audit():
    reports = []
    for degree in (2, 3):
        for page in range(1, 2 * degree - 1):
            if not ((page + 3) // 2 <= degree <= 2 * page + 1):
                continue
            result = ENDPOINT.audit(
                page, degree, prime=1_000_003,
                witness=True, exact_witness=True)
            plus = result["exact_quotient_witness_plus"]
            minus = result["exact_quotient_witness_minus"]
            plus_det = plus["determinants"]["j2"]["value"]
            minus_det = minus["determinants"]["j2"]["value"]
            assert plus_det != "0" and minus_det != "0"
            reports.append({
                "s": page,
                "L": degree,
                "order": result["closed_block_profile"][1],
                "plus": plus_det,
                "minus": minus_det,
            })
    assert len(reports) == 6
    return reports


if __name__ == "__main__":
    for report in audit():
        print(report, flush=True)
    print("PASS: all six L=2,3 FACE-2 base blocks are nonzero over Q")

