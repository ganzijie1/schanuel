"""The p=7 Katz-Mahler Hankel determinant has forced order n(n-1)."""
import sympy as sp


p = sp.symbols("p")
for n in range(1, 6):
    b = sp.symbols(f"b0:{2*n}")

    def u(j):
        return sum(sp.binomial(j, h) * p**h * b[h] for h in range(j + 1))

    moment = sp.Matrix([[u(i + j) for j in range(n)] for i in range(n)])
    determinant = sp.expand(moment.det())
    forced = n * (n - 1)
    quotient = sp.expand(determinant / p**forced)
    graded = sp.Matrix([[b[i + j] for j in range(n)] for i in range(n)]).det()
    assert sp.expand(quotient.subs(p, 0) - graded) == 0

print("p=7 Katz Hankel divisor and graded determinant: passed")
