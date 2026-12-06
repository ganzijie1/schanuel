"""On one Teichmuller component the first p=7 graded moment has support at most seven."""
import sympy as sp


p = 7
support = list(range(p))
weights = [1, 2, 3, 4, 5, 6, 1]
for n in range(1, 12):
    moments = [sum(weights[t] * pow(support[t], h, p) for t in range(p)) % p for h in range(2 * n)]
    H = sp.Matrix([[moments[i + j] for j in range(n)] for i in range(n)])
    assert H.rank(iszerofunc=lambda z: int(z) % p == 0) <= min(n, p)
    if n > p:
        assert int(H.det()) % p == 0

print("single-component p=7 graded Hankel rank is capped by seven: passed")
