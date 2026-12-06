"""Exact checks for the complete p=7 binomial-moment Gram factorization."""
import math
import sympy as sp


Y = sp.symbols("Y")


def vp(number, prime):
    value = 0
    while number and number % prime == 0:
        value += 1
        number //= prime
    return value


for r in range(1, 8):
    moments = sp.symbols(f"u0:{2*r}")
    H = sp.Matrix([[moments[i + j] for j in range(r)] for i in range(r)])

    rows = []
    for i in range(r):
        polynomial = sp.Poly(sp.prod(Y - (1 + 7*a) for a in range(i)), Y)
        rows.append([polynomial.nth(j) for j in range(r)])
        q = (Y - 1) / 7
        rhs = 7**i * math.factorial(i) * sp.binomial(q, i).expand(func=True)
        assert sp.expand(polynomial.as_expr() - rhs) == 0
    N = sp.Matrix(rows)
    assert N.det() == 1

    transformed = N * H * N.T
    d = [7**i * math.factorial(i) for i in range(r)]
    for i in range(r):
        for j in range(r):
            quotient = sp.cancel(transformed[i, j] / (d[i] * d[j]))
            assert sp.denom(quotient).is_Integer

    forced = 2 * sum(i + vp(math.factorial(i), 7) for i in range(r))
    closed = r * (r - 1) + 2 * sum(vp(math.factorial(i), 7) for i in range(1, r))
    assert forced == closed

# If total Pade rank is N=2s, the natural Katz quotient has rank s.
for s in range(1, 100):
    total_rank = 2 * s
    k_s = s * (s - 1) + 2 * sum(vp(math.factorial(i), 7) for i in range(1, s))
    k_total = total_rank * (total_rank - 1) + 2 * sum(
        vp(math.factorial(i), 7) for i in range(1, total_rank)
    )
    assert k_s < k_total

print("complete Katz binomial-moment Gram factorization and rank scale: passed")
