"""Scale hierarchy for an n-level theta border and Airy depth T~n^2."""
import sympy as sp


n, c = sp.symbols("n c", positive=True)
k = c * n**2
T = 3 * k
airy_margin = T / 6
critical_interpolation = n**2 * sp.log(n)
assert sp.limit(airy_margin / critical_interpolation, n, sp.oo) == 0
assert sp.simplify(T / 3 - k) == 0

print("Airy margin is lower order than the critical n^2 log n interpolation ledger: passed")
