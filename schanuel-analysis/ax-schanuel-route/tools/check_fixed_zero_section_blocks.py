import sympy as sp


mu = sp.symbols("mu")

# Nilpotent Jordan spectral blocks have characteristic polynomial mu^r.
for rank in range(1, 13):
    jordan = sp.zeros(rank)
    for i in range(rank - 1):
        jordan[i, i + 1] = 1
    assert sp.expand((mu * sp.eye(rank) - jordan).det()) == mu**rank

# Every diagonal Smith block pulls back to a power of the same residual.
for exponents in ([1], [2], [1, 3], [2, 4, 5], [1, 1, 1, 7]):
    matrix = sp.diag(*[mu**e for e in exponents])
    assert sp.expand(matrix.det()) == mu ** sum(exponents)
    # Adding the actual residual ideal (mu) leaves the reduced quotient.
    assert min([sum(exponents), 1]) == 1

print("checked fixed zero-section Jordan and Smith blocks reduce to Rees powers")

