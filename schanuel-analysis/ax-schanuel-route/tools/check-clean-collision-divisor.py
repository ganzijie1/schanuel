import sympy as s


u, z, q = s.symbols("u z q")


def phi_at(m, q_value):
    b = s.Integer(3)

    def v(zz):
        return s.Matrix([zz**t for t in range(m)])

    hs = [q_value+k for k in range(m+1)]
    ell = [s.prod((z-hs[t])/(hs[k]-hs[t])
                  for t in range(m+1) if t != k)
           for k in range(m+1)]
    R = sum((ell[k]*b**k*v(hs[k]) for k in range(m+1)), s.zeros(m, 1))
    fixed = [b**a*v(a)-u*R.subs(z, a) for a in range(1, m)]
    A = s.expand(s.Matrix.hstack(*fixed, v(z)).det())
    matrix = s.Matrix([
        [s.Poly(s.Poly(A, u).coeff_monomial(u**k), z)
         .coeff_monomial(z**a) for k in range(m)]
        for a in range(m)
    ])
    return s.factor(matrix.det())


def collision_product(m, qq):
    ans = qq**s.binomial(m, 2)
    for d in range(1, m):
        ans *= (qq**2-d**2)**s.binomial(m-d+1, 2)
    return s.expand(ans)


if __name__ == "__main__":
    for m in range(1, 5):
        phi = phi_at(m, q)
        delta = collision_product(m, q)
        quotient = s.factor(phi/delta)
        assert not quotient.has(q)
        target_degree = m*(m-1)*(2*m+5)//6
        assert s.degree(phi, q) == target_degree
        print(m, s.factor(phi), quotient)

    constants = []
    for m in range(1, 8):
        b = s.Integer(3)
        qq = s.Rational(1, 2)
        phi = phi_at(m, qq)
        scale = b**sum(a*a for a in range(1, m)) \
            * (b-1)**(m*(m*m-1)//3) * collision_product(m, qq)
        constant = s.factor(phi/scale)
        assert constant != 0
        constants.append(constant)
    print("constants", constants)
    print("PASS: clean collision divisors and sharp small degrees checked")
