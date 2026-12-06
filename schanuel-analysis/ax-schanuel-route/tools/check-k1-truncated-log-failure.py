#!/usr/bin/env python3
"""Regression certificates for the failure of the naive k=1 log model."""

from __future__ import annotations

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

from flint import nmod_mat


PATH = Path(__file__).with_name("check-bockstein-crt-boundary-frame.py")
SPEC = spec_from_file_location("boundary_frame", PATH)
frame = module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(frame)


def actual_and_log(D: int, p: int):
    h = frame.bockstein.ceil_two_thirds(D) + 1
    (actual, labels, forced), error = frame.transform_central(D, h, p)
    assert error is None
    m_p = sum(forced)
    actual = nmod_mat(
        [[actual[r, j] for j in range(actual.ncols())] for r in range(m_p)], p
    )
    logarithm, log_labels = frame.direct_central_bockstein(D, h, p)
    assert labels == log_labels
    return labels, actual, logarithm


def main() -> None:
    labels, actual, logarithm = actual_and_log(5, 7)
    assert labels == [(0, 1, i) for i in range(4)]
    assert [[int(actual[0, j]) for j in range(4)]] == [[5, 6, 6, 6]]
    assert [[int(logarithm[0, j]) for j in range(4)]] == [[6, 1, 1, 2]]
    assert actual != logarithm
    stacked = nmod_mat(
        [[actual[0, j] for j in range(4)],
         [logarithm[0, j] for j in range(4)]], 7
    )
    assert stacked.rank() == 2

    labels, actual, _ = actual_and_log(10, 11)
    assert labels == [(0, 1, i) for i in range(6)]
    leading = nmod_mat([[actual[r, j] for j in (0, 1)] for r in range(2)], 11)
    repaired = nmod_mat([[actual[r, j] for j in (0, 2)] for r in range(2)], 11)
    assert leading.det() == 0
    assert repaired.det() != 0

    # The central k=1 boundary has h slots.  Its first dimension failure is
    # D=82,p=83, where the divided block has 21 rows but h=20.
    first = None
    for D in range(5, 200):
        h = frame.bockstein.ceil_two_thirds(D) + 1
        T = frame.analyzer.tau(D) - h
        for p in frame.primes_between(D, T):
            m_p = min(frame.analyzer.target_rank(D, h), (T - 1) // p)
            if m_p > h:
                first = (D, p, h, m_p)
                break
        if first:
            break
    assert first == (82, 83, 20, 21)
    print("PASS: exact k=1 log mismatch at (D,p)=(5,7)")
    print("PASS: natural leading boundary minor fails at (D,p)=(10,11)")
    print("PASS: k=1 central-tail capacity first fails at (D,p)=(82,83)")


if __name__ == "__main__":
    main()
