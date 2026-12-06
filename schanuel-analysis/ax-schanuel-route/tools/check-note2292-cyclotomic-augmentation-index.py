import sympy as sp

U, V = sp.symbols("U V")

for ell in (2, 3, 5, 7, 11, 13):
    # Invariants of the cyclic permutation representation are constant
    # vectors; their augmentation is ell times the common coordinate.
    shift = sp.zeros(ell)
    for i in range(ell):
        shift[(i + 1) % ell, i] = 1
    invariants = (shift - sp.eye(ell)).nullspace()
    assert invariants == [sp.ones(ell, 1)]
    assert sum(invariants[0]) == ell

    divided_difference = sp.cancel((U**ell - V**ell) / (U - V))
    expected = sum(U ** (ell - 1 - j) * V**j for j in range(ell))
    assert sp.expand(divided_difference - expected) == 0
    assert sp.expand(expected.subs(U, V) - ell * V ** (ell - 1)) == 0

print("Note 2292 verified: invariant augmentation index and cyclotomic divided-difference factor through ell=13.")
