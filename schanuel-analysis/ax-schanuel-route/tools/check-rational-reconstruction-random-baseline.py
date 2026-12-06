#!/usr/bin/env python3
"""Audit the random-residue baseline for the current L=5 CRT output."""

from math import pi, sqrt

coordinates = 12_705
reconstructed = 7_917
modulus = 1_000_073_001_431_003_663

baseline = 6 / pi**2
observed = reconstructed / coordinates
sigma = sqrt(coordinates * baseline * (1 - baseline))
z_score = (reconstructed - coordinates * baseline) / sigma

report = {
    "modulus": modulus,
    "wang_height_bound": sqrt(modulus / 2),
    "coordinates": coordinates,
    "reconstructed": reconstructed,
    "observed_fraction": observed,
    "random_residue_asymptotic": baseline,
    "binomial_reference_z_score": z_score,
    "warning": "hit rate alone is not a rational-kernel certificate",
}
print(report)
assert abs(observed - baseline) < 0.03
print("PASS: observed hit rate lies near the random-residue baseline")

