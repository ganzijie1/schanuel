"""All normalized full-staircase channels have common denominator (n-1)! only."""
import sympy as sp
from check_three_channel_pade_frame import pair, rows, x


for n in range(3, 13):
    N = n - 1
    m = n - 3
    us = list(range(N, -1, -1))
    basis = [pair(u, N - u) for u in us]
    M = sp.Matrix([[rows(u, N, m)[r] for u in us] for r in range(n)])
    common_denominator = 1
    max_cleared = 0
    for index in range(n):
        weights = M.inv()[:, index]
        for side in (0, 1):
            polynomial = sp.Poly(sp.expand(sum(weights[j] * basis[j][side] for j in range(n))), x)
            for coefficient in polynomial.all_coeffs():
                common_denominator = sp.ilcm(common_denominator, sp.denom(coefficient))
                cleared = abs(int(coefficient * sp.factorial(N)))
                max_cleared = max(max_cleared, cleared)
    assert common_denominator == sp.factorial(N)
    assert max_cleared <= 3 * sp.factorial(N)

print("full staircase channels need only the common factorial denominator: passed")
