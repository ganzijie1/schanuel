from fractions import Fraction
from math import factorial

import sympy as sp


def ff(n, r):
    if n < r:
        return 0
    return factorial(n) // factorial(n - r)


def check(s):
    a = s - 1
    N = s * s // 2
    M = N - a

    # Original monomial-derivative matrix.
    cols = [(j, r) for j in range(s) for r in range(s)]
    A = sp.Matrix(
        [[ff(h, r) * j ** (h - r) if h >= r else 0 for j, r in cols]
         for h in range(N)]
    )
    corner = cols.index((a, a))
    C = A[:, :corner].row_join(A[:, corner + 1 :])
    q_original = sp.det(C * C.T) / sp.det(A * A.T)

    # Exact Taylor collocation matrix; a row basis change preserves the ratio.
    T = sp.Matrix(
        [[sp.Rational((j - a) ** (k - r), factorial(k - r)) if k >= r else 0
          for j, r in cols] for k in range(N)]
    )
    Ct_raw = T[:, :corner].row_join(T[:, corner + 1 :])
    q_taylor = sp.det(Ct_raw * Ct_raw.T) / sp.det(T * T.T)
    assert q_original == q_taylor

    other = [(d, r) for d in range(1, a + 1) for r in range(a + 1)]
    endpoint_low_indices = [cols.index((a, r)) for r in range(a)]
    other_indices = [cols.index((a - d, r)) for d, r in other]
    Ct = T[:, endpoint_low_indices + other_indices]
    B = sp.zeros(a, len(other))
    D = sp.zeros(M, len(other))
    for c, (d, r) in enumerate(other):
        for k in range(a):
            if k >= r:
                B[k, c] = sp.Rational((-d) ** (k - r), factorial(k - r))
        for n in range(M):
            D[n, c] = sp.Rational((-d) ** (a + n - r), factorial(a + n - r))

    # D^t g is exactly the grid of iterated integrals of E_g.
    x = sp.symbols("x")
    g_test = sp.Matrix([sp.Integer(n + 1) for n in range(M)])
    E = sum(g_test[n] * x ** n / factorial(n) for n in range(M))
    for c, (d, r) in enumerate(other):
        value = E
        for _ in range(a - r):
            value = sp.integrate(value, (x, 0, x))
        assert sp.expand(value.subs(x, -d)) == (D[:, c].T * g_test)[0]

    assert Ct[:a, :a] == sp.eye(a)
    assert Ct[a:, :a] == sp.zeros(M, a)
    assert Ct[:a, a:] == B
    assert Ct[a:, a:] == D

    W = sp.eye(B.cols) + B.T * B
    S = D * W.inv() * D.T
    e0 = sp.zeros(M, 1)
    e0[0] = 1
    K = (e0.T * S.inv() * e0)[0]
    q_block = sp.cancel(1 / (1 + K))
    assert q_block == q_original

    # Weighted constrained minimum: z=-W^-1 D^t S^-1 e0.
    z = -W.inv() * D.T * S.inv() * e0
    assert D * z == -e0
    minimum = sp.cancel((z.T * W * z)[0])
    assert sp.cancel(1 / q_original) == 1 + minimum
    return q_original


def main():
    for s in range(2, 6):
        q = check(s)
        print(f"s={s} q={float(q):.12g}")
    print("PASS: endpoint Taylor--hypergeometric reduction")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
