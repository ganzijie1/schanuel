import sympy as s

x, u, z = s.symbols('Theta u z')


def audit_combinatorics(m):
    r = m + 1
    base = set(range(m)) | set(range(r*m, r*r))
    outside = set(range(r*r)) - base
    assert len(base) == 2*m + 1
    assert len(outside) == m*m

    def separated(J):
        levels = sorted(c // r for c in J)
        return levels[m-1] < levels[m]

    assert separated(base)
    for inn in outside:
        assert separated((base-{0}) | {inn})


def exact_packet(m):
    alpha = s.Rational(2, 7)
    bb = s.Integer(3)
    q = alpha*m

    def v(n, zz):
        return s.Matrix([zz**k for k in range(n)])

    W = s.Matrix.hstack(*[v(m+1, q+h) for h in range(m+1)])
    Y = s.Matrix.hstack(*[bb**h*v(m, q+h) for h in range(m+1)])
    R = s.simplify(Y*W.inv()*v(m+1, z))

    def R_at(zz):
        return R.subs(z, zz)

    fixed_u = [bb**i*v(m, i)-u*R_at(i) for i in range(1, m)]

    def det_last(last):
        return s.expand(s.Matrix.hstack(*(fixed_u+[last])).det())

    A = det_last(v(m, z))
    B = det_last(R)

    def p(i, j):
        zz = s.Rational(i) + alpha*j
        direct_cols = [c.subs(u, x**m) for c in fixed_u]
        last = bb**i*x**j*v(m, zz)-x**m*R_at(zz)
        direct = s.expand(s.Matrix.hstack(*(direct_cols+[last])).det())
        formula = s.expand(bb**i*x**j*A.subs({z: zz, u: x**m})
                           - x**m*B.subs({z: zz, u: x**m}))
        assert s.expand(direct-formula) == 0
        return direct

    candidates = [(0, 0), (m, 0)] + [
        (i, j) for j in range(1, m) for i in range(m+1)
    ]
    polys = [p(i, j) for i, j in candidates]
    assert len(polys) == m*m+1

    Ak = [s.Poly(A, u).coeff_monomial(u**k) for k in range(m)]
    C = s.Matrix([[s.Poly(Ak[k], z).coeff_monomial(z**ell)
                   for ell in range(m)] for k in range(m)])
    phi = s.factor(C.det())
    vand = s.prod(c-a for a in range(m) for c in range(a+1, m))
    eval_det = s.Matrix([[bb**i*Ak[k].subs(z, i+alpha)
                          for i in range(m)] for k in range(m)]).det()
    assert s.simplify(eval_det-bb**(m*(m-1)//2)*phi*vand) == 0

    lam = [(-1)**(m+i)*s.binomial(m, i)*bb**(m-i)
           for i in range(m+1)]
    for j in range(1, m):
        for k in range(m):
            assert s.expand(sum(lam[i]*bb**i*Ak[k].subs(z, i+alpha*j)
                                for i in range(m+1))) == 0

    P0 = s.expand(A.subs(z, 0)-u*B.subs(z, 0))
    Pm = s.expand(bb**m*A.subs(z, m)-u*B.subs(z, m))
    Q = [s.expand(-u*sum(lam[i]*B.subs(z, i+alpha*j)
                         for i in range(m+1))) for j in range(1, m)]
    residue = [P0, Pm] + Q
    R0 = s.Matrix([[s.Poly(f, u).coeff_monomial(u**k) for f in residue]
                   for k in range(m+1)])
    psi = s.factor(R0.det())
    assert phi != 0 and psi != 0

    if m <= 3:
        full = s.Matrix([[s.Poly(f, x).coeff_monomial(x**d) for f in polys]
                         for d in range(m*m+1)]).det()
        block = (bb**(m*(m-1)//2)*phi*vand)**(m-1)*psi
        assert s.simplify(full-block) == 0 or s.simplify(full+block) == 0
    return phi, psi


for size in range(1, 13):
    audit_combinatorics(size)

for size in range(1, 5):
    phi, psi = exact_packet(size)
    print('m =', size, 'Phi nonzero =', phi != 0, 'Psi nonzero =', psi != 0)

print('PASS: clean-family block factorization and exact small packets')
