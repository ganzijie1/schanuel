#!/usr/bin/env python3
"""Exact residue audit for Note 1501."""

from math import gcd


for degree in range(2, 101):
    # Combined zero coordinate and the remaining degree-1 points.
    residue = [degree - 1] + [-1] * (degree - 1)
    content = 0
    for coefficient in residue:
        content = gcd(content, abs(coefficient))
    assert sum(residue) == 0
    assert content == 1

    for modulus in range(2, 101):
        if (degree - 2) % modulus:
            continue
        # The scalar residual line is isotropic, but the residue is not
        # divisible by the same nontrivial modulus.
        assert (4 - 2 * degree) % modulus == 0
        assert any(coefficient % modulus for coefficient in residue)
        assert gcd(degree, modulus) in (1, 2)

print("polylog isogeny residue audit: passed")

