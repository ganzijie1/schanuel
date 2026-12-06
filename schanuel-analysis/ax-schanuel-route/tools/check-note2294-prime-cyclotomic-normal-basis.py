import sympy as sp


for ell in (2, 3, 5, 7, 11, 13, 17, 19):
    n = ell - 1
    # Standard basis: 1,z,...,z^(ell-2). Columns: z^1,...,z^(ell-1).
    change = sp.zeros(n)
    for exponent in range(1, ell - 1):
        change[exponent, exponent - 1] = 1
    change[:, n - 1] = -sp.ones(n, 1)
    assert abs(int(change.det())) == 1

    orbit_sum = change * sp.ones(n, 1)
    expected = sp.zeros(n, 1)
    expected[0] = -1
    assert orbit_sum == expected

print("Note 2294 verified: prime cyclotomic conjugates form a unimodular normal basis through ell=19.")
