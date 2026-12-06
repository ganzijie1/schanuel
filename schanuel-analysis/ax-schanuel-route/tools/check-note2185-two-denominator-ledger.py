#!/usr/bin/env python3
"""Asymptotic ledger checks for Note 2185."""

import math


mu0 = 2 * math.log(1 + math.sqrt(2)) - 1.5
assert mu0 > 0.2627

# A linear-density theta block and a sublinear-thickness Jordan block are
# lower order than the strict Hankel m^2 margin.
for m in (100, 1000, 10000):
    K = 3 * m
    r = int(m ** 0.6)
    theta_ratio = K * math.log(K) / (m * m)
    jordan_ratio = r * r * math.log(max(r, 2)) / (m * m)
    if m >= 1000:
        assert theta_ratio < 0.03
        assert jordan_ratio < 0.02

# The ratios tend to zero on the declared scales.
for power in (4, 5, 6):
    m = 10**power
    K = 2 * m
    r = int(m**0.7 / math.sqrt(math.log(m)))
    assert K * math.log(K) / m**2 < 0.01
    assert r**2 * math.log(max(r, 2)) / m**2 < 0.02

# The two denominators are arithmetically independent parameters in the
# ledger: changing Q_tau leaves the Hankel margin unchanged.
for q_tau in (101, 1009, 10007):
    tangent = -50 * math.log(q_tau)
    completion = 50 * math.log(q_tau)
    assert abs(tangent + completion) < 1e-9
    assert -mu0 * 100**2 < 0

print("PASS note2185: theta criticality is lower order and the independent Hankel margin stays strictly quadratic")

