import sympy as s


x, z = s.symbols("Theta z")


def packet(p):
    alpha = s.Rational(2, 7)
    b = s.Integer(3)
    q = s.symbols("q")
    hs = [k + alpha * p for k in range(p + 1)]

    def v(u):
        return s.Matrix([u**t for t in range(p)])

    lagrange = []
    for k, hk in enumerate(hs):
        ell = s.prod((z - hs[t]) / (hk - hs[t])
                     for t in range(p + 1) if t != k)
        lagrange.append(s.expand(ell))
    R = s.simplify(sum((lagrange[k] * b**k * v(hs[k])
                        for k in range(p + 1)), s.zeros(p, 1)))

    def R_at(u):
        return s.simplify(R.subs(z, u))

    fixed = [b**a * v(a) - q * R_at(a) for a in range(1, p)]

    def det_with(first):
        return s.expand(s.Matrix.hstack(first, *fixed).det())

    W = s.expand(det_with(v(z)))
    IbW = s.expand(sum(lagrange[k] * b**k * W.subs(z, hs[k])
                       for k in range(p + 1)))

    def formula(i, j):
        zz = i + alpha * j
        return s.expand(b**i * x**j * W.subs({z: zz, q: x**p})
                        - x**p * IbW.subs({z: zz, q: x**p}))

    def direct(i, j):
        zz = i + alpha * j
        moving = b**i * x**j * v(zz) - x**p * R_at(zz).subs(q, x**p)
        direct_fixed = [col.subs(q, x**p) for col in fixed]
        return s.expand(s.Matrix.hstack(moving, *direct_fixed).det())

    moving = [(0, 0), (p, 0)]
    moving += [(i, j) for j in range(1, p) for i in range(p + 1)]
    polys = []
    for i, j in moving:
        f = formula(i, j)
        assert s.expand(f - direct(i, j)) == 0
        polys.append(f)

    full = s.Matrix([[s.Poly(f, x).coeff_monomial(x**d) for f in polys]
                     for d in range(p * p + 1)])

    kernels = []
    side_ranks = []
    for j in range(1, p):
        side = []
        for i in range(p + 1):
            f = formula(i, j)
            side.append([s.Poly(f, x).coeff_monomial(x**(j + k*p))
                         for k in range(p)])
        A = s.Matrix(side).T
        side_ranks.append(A.rank())
        expected = s.Matrix([b**(-i) * (-1)**i * s.binomial(p, i)
                             for i in range(p + 1)])
        assert A * expected == s.zeros(p, 1)
        assert A.rank() == p
        kernels.append(expected)

    zero_polys = [formula(0, 0), formula(p, 0)]
    for j, ker in zip(range(1, p), kernels):
        combo = s.expand(sum(ker[i] * formula(i, j)
                             for i in range(p + 1)))
        assert all(s.Poly(combo, x).coeff_monomial(x**d) == 0
                   for d in range(p*p + 1) if d % p)
        zero_polys.append(combo)

    zero = s.Matrix([[s.Poly(f, x).coeff_monomial(x**(k*p))
                      for f in zero_polys] for k in range(p + 1)])
    assert zero.rank() == p + 1
    assert full.rank() == p * p + 1

    Wcoeff = s.Matrix([[s.Poly(s.Poly(W, q).coeff_monomial(q**k), z)
                                .coeff_monomial(z**a)
                                for k in range(p)] for a in range(p)])
    assert Wcoeff.det() != 0
    return p, full.shape, tuple(side_ranks), zero.det(), Wcoeff.det()


if __name__ == "__main__":
    for p in (1, 2, 3):
        print(packet(p))
    print("PASS: T=r-1 residue-class block decomposition checked")
