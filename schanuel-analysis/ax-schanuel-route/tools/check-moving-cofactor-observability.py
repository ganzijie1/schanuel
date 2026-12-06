import sympy as s
from itertools import combinations


def build(m, symbolic):
    if symbolic:
        alpha, b = s.symbols("alpha b")
    else:
        alpha, b = s.Rational(2, 7), s.Integer(3)
    u, z = s.symbols("u z")
    q = alpha * m

    def v(zz):
        return s.Matrix([zz**t for t in range(m)])

    hs = [q + k for k in range(m + 1)]
    ell = [s.prod((z-hs[t])/(hs[k]-hs[t])
                  for t in range(m+1) if t != k)
           for k in range(m+1)]
    R = sum((ell[k]*b**k*v(hs[k]) for k in range(m+1)),
            s.zeros(m, 1))
    X = s.Matrix.hstack(*[b**a*v(a) for a in range(1, m)])
    U = s.Matrix.hstack(X, v(0))
    Y = s.Matrix.hstack(*[s.expand(R.subs(z, a))
                          for a in range(1, m)])
    normalized = s.simplify(U.inv()*Y)
    M = normalized[:m-1, :]
    row = normalized[m-1:m, :]

    obs = s.Matrix.vstack(*[row*(M**k) for k in range(m-1)])
    left = s.Matrix.hstack(
        u*row*(s.eye(m-1)-u*M).adjugate(),
        s.Matrix([[s.det(s.eye(m-1)-u*M)]])
    )
    pencil = s.Matrix.vstack(s.eye(m-1), s.zeros(1, m-1)) \
        - u*normalized
    assert all(s.cancel(entry) == 0 for entry in left*pencil)

    fixed = [b**a*v(a)-u*s.expand(R.subs(z, a))
             for a in range(1, m)]
    A = s.expand(s.Matrix.hstack(*fixed, v(z)).det())
    coeff = s.Matrix([
        [s.Poly(s.Poly(A, u).coeff_monomial(u**k), z)
         .coeff_monomial(z**a) for k in range(m)]
        for a in range(m)
    ])
    assert (coeff.det() == 0) == (obs.det() == 0)
    return alpha, b, s.factor(coeff.det()), s.factor(obs.det())


if __name__ == "__main__":
    a, b, phi2, obs2 = build(2, True)
    assert phi2 == -a*b*(2*a-1)*(2*a+1)*(b-1)**2
    assert obs2 == -a*(2*a-1)*(2*a+1)*(b-1)**2

    a, b, phi3, obs3 = build(3, True)
    collision3 = a**3*(3*a-2)*(3*a-1)**3*(3*a+1)**3*(3*a+2)
    assert phi3 == -s.Rational(3, 8)*collision3*b**5*(b-1)**8
    assert obs3 == -s.Rational(3, 32)*collision3*(b-1)**8/b

    for m in (2, 3, 4):
        _, _, phi, obs = build(m, False)
        assert phi != 0 and obs != 0
        print(m, phi, obs)

    # Ordinary total positivity of M is not the missing theorem.
    m = 4
    alpha, b = s.Rational(2, 7), s.Integer(3)
    z = s.symbols("z")
    q = alpha*m
    v = lambda zz: s.Matrix([zz**t for t in range(m)])
    hs = [q+k for k in range(m+1)]
    ell = [s.prod((z-hs[t])/(hs[k]-hs[t])
                  for t in range(m+1) if t != k)
           for k in range(m+1)]
    R = sum((ell[k]*b**k*v(hs[k]) for k in range(m+1)), s.zeros(m, 1))
    U = s.Matrix.hstack(*[b**a*v(a) for a in range(1, m)], v(0))
    Y = s.Matrix.hstack(*[R.subs(z, a) for a in range(1, m)])
    M = (U.inv()*Y)[:m-1, :]
    gauge = s.diag(1, -1, 1)
    G = gauge*M*gauge
    assert all(entry > 0 for entry in G)
    signs = {
        s.sign(G.extract(rows, cols).det())
        for rows in combinations(range(3), 2)
        for cols in combinations(range(3), 2)
    }
    assert signs == {-1, 1}
    print("PASS: moving-cofactor observability equivalence checked")
