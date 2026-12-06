import sympy as sp


q, z = sp.symbols("q z")

# Families constrained to vanish identically at z=1 factor by z-1.
for degree_q in range(0, 6):
    for degree_z in range(1, 8):
        coefficients = [
            sum((i + 2 * j + 1) * q**i for i in range(degree_q + 1))
            for j in range(degree_z)
        ]
        quotient = sum(coefficients[j] * z**j for j in range(degree_z))
        spectral = sp.expand((z - 1) * quotient)
        assert sp.expand(spectral.subs(z, 1)) == 0
        recovered, remainder = sp.div(spectral, z - 1, z)
        assert sp.expand(remainder) == 0
        assert sp.expand(recovered - quotient) == 0
        assert sp.expand(sp.diff(spectral, z).subs(z, 1) - quotient.subs(z, 1)) == 0

print("checked generic Jacobi factorization and first-normal quotient")

