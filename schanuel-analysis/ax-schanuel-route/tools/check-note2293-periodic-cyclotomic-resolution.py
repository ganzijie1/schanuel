import sympy as sp


for ell in (2, 3, 5, 7, 11):
    g = sp.zeros(ell)
    for i in range(ell):
        g[(i + 1) % ell, i] = 1
    d = g - sp.eye(ell)
    norm = sp.ones(ell, ell)

    assert d * norm == sp.zeros(ell)
    assert norm * d == sp.zeros(ell)
    assert d.rank() == ell - 1
    assert norm.rank() == 1

    # ker(g-1) is the constant line, and ker(N) is the sum-zero space.
    assert d.nullspace() == [sp.ones(ell, 1)]
    for vector in norm.nullspace():
        assert sum(vector) == 0
    assert len(norm.nullspace()) == ell - 1

    # On the trivial representation, g-1 acts by 0 and N by ell.
    trivial = sp.ones(1, ell)
    assert trivial * d == sp.zeros(1, ell)
    assert trivial * norm == ell * trivial

print("Note 2293 verified: the cyclic resolution alternates exact rank ell-1/1 maps and specializes to 0/ell.")
