"""Finite CRT/Minkowski toy checks for Note 805.

The number-field nearest-lattice statement is proved in the note.  This
checks its one-dimensional integer model and the exact adjacent determinant.
"""

from fractions import Fraction


p = 7
m = 3
modulus = p**m
residue = 19
eta = 2 * modulus

for Q in range(1, 80):
    if Q % p == 0:
        continue
    # Find the member of Q*r + modulus*Z nearest Q*xi, with xi=17/13.
    xi = Fraction(17, 13)
    target = Q * xi
    base = Q * residue
    k0 = round(float((target - base) / modulus))
    candidates = [base + modulus * (k0 + j) for j in (-1, 0, 1)]
    a = min(candidates, key=lambda n: abs(Fraction(n) - target))
    b_minus = Fraction(a, Q)
    b_plus = Fraction(a + eta, Q)

    assert (a - Q * residue) % modulus == 0
    assert (a + eta - Q * residue) % modulus == 0
    assert abs(Fraction(a) - target) <= Fraction(modulus, 2)
    assert b_minus - b_plus == Fraction(-eta, Q)

print("congruence-pinned grid checks passed")
