#!/usr/bin/env python3
"""Checks for Note 2227's symmetric-power ratio no-go."""

from math import comb


for n in range(1, 8):
    previous = 0
    for d in range(1, 100):
        dimension = comb(n + d, n)
        assert dimension > previous
        previous = dimension

        sigma, tau = 3.25, 5.5
        sigma_d, tau_d = d*sigma, d*tau
        assert tau_d/sigma_d == tau/sigma
        if dimension - 1 > tau/sigma:
            assert not (tau_d > (dimension - 1)*sigma_d)


for fixed_ratio in (0.5, 1, 2, 10, 100):
    assert any(comb(2 + d, 2) - 1 > fixed_ratio for d in range(1, 100))

print("note2227 symmetric powers preserve efficiency while monomial dimension grows")
