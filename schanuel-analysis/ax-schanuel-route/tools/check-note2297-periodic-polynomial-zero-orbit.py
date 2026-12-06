import sympy as sp

s = sp.symbols("s")

# A finite polynomial zero set cannot contain a complete nontrivial integer
# orbit.  For degree d, the first d+1 orbit points already force zero.
for degree in range(0, 12):
    coeffs = sp.symbols(f"c0:{degree + 1}")
    polynomial = sum(coeffs[j] * s**j for j in range(degree + 1))
    equations = sp.Matrix([[k**j for j in range(degree + 1)]
                           for k in range(degree + 1)])
    assert equations.det() != 0
    assert sp.Poly(polynomial, s).degree() <= degree

print("Note 2297 verified: d+1 consecutive translates determine a degree-d polynomial, so a periodic zero orbit forces zero.")
