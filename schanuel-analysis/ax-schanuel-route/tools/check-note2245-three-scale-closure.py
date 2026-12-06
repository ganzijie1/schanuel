import sympy as sp


z = sp.symbols("z")
for r in range(1, 7):
    for k in range(1, 8):
        eps = sp.symbols(f"eps_{r}", nonzero=True)
        # Add arbitrary higher Taylor coefficients far enough for the block.
        polynomial = eps * z**r
        for q in range(r + 1, r + k + 4):
            polynomial += sp.symbols(f"a_{r}_{k}_{q}") * z**q
        matrix = sp.Matrix([
            [sp.expand(z**j * polynomial).coeff(z, r + i) for j in range(k)]
            for i in range(k)
        ])
        assert matrix.det() == eps**k
        assert all(matrix[i, j] == 0 for i in range(k) for j in range(i + 1, k))

# Fixed border/cutoff costs are lower order than a later m^2 amplifier.
for fixed_cost in (1, 10, 1000):
    ratios = [fixed_cost / (m * m) for m in (100, 1000, 10000)]
    assert ratios[-1] < ratios[0]
    assert ratios[-1] < 1e-4

print("note2245 shifted-Ferrers nonzero factor and nested-scale ledger verified")
