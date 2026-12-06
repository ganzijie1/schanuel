"""Exact checks for the filtered Sylvester cross-class in Note 959."""
import sympy as sp


# Symbolic change-of-splitting identity.
c, d, e, x = sp.symbols("c d e x")
M = sp.Matrix([[c, 0], [d, e]])
L = sp.Matrix([[1, 0], [x, 1]])
changed = sp.simplify(L.inv() * M * L)
assert changed == sp.Matrix([[c, 0], [d + e * x - x * c, e]])


def solutions_mod_prime_power(c_value, e_value, d_value, prime, exponent):
    modulus = prime ** exponent
    return [
        xx for xx in range(modulus)
        if (d_value + (e_value - c_value) * xx) % modulus == 0
    ]


# Disjoint residual spectra: c=1 and e=7 split uniquely at every level.
for exponent in range(1, 5):
    sols = solutions_mod_prime_power(1, 7, 1, 7, exponent)
    assert len(sols) == 1

# Matched zero spectra: c=7 and e=49 cannot kill a unit cross-entry.
for exponent in range(1, 5):
    sols = solutions_mod_prime_power(7, 49, 1, 7, exponent)
    assert sols == []

# If the cross-entry is in the scalar Sylvester ideal, it is split.
for exponent in range(1, 5):
    sols = solutions_mod_prime_power(7, 49, 42, 7, exponent)
    assert sols

print("filtered Sylvester cross-class and residual spectral matching: passed")
