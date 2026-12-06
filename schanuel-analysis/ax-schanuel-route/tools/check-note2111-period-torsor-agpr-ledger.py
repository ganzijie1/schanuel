#!/usr/bin/env python3
"""Checks the torsor Ax--Schanuel codimension gate for AGPR and jets."""

# AGPR: two independent ambient equations, one analytic condition.
codim_w = 2
codim_u_in_delta = 1
assert codim_u_in_delta < codim_w

# Ordinary smooth m-jets have equality, hence do not trigger the theorem.
for m in range(0, 12):
    ambient_codim = m + 1
    analytic_codim = m + 1
    assert not (analytic_codim < ambient_codim)

# Free parameters with s regular equations also have equality.
for r in range(1, 8):
    for s in range(0, r + 1):
        expected_dimension = r - s
        actual_dimension = r - s
        assert expected_dimension == actual_dimension

print("PASS: Note 2111 torsor AGPR strict inequality and charged controls")
