import sympy as s


def geometric_packet(m):
    alpha, b = s.Rational(2, 7), s.Integer(3)
    u, z = s.symbols("u z")
    q = alpha*m

    def v(zz):
        return s.Matrix([zz**t for t in range(m)])

    hs = [q+k for k in range(m+1)]
    ell = [s.prod((z-hs[t])/(hs[k]-hs[t])
                  for t in range(m+1) if t != k)
           for k in range(m+1)]
    R = sum((ell[k]*b**k*v(hs[k]) for k in range(m+1)), s.zeros(m, 1))
    fixed = [b**a*v(a)-u*R.subs(z, a) for a in range(1, m)]
    A = s.expand(s.Matrix.hstack(*fixed, v(z)).det())
    B = s.expand(s.Matrix.hstack(*fixed, R).det())

    weights = [(-1)**(m+i)*s.binomial(m, i)*b**(m-i)
               for i in range(m+1)]
    C = s.expand(sum(weights[i]*B.subs(z, z+i) for i in range(m+1)))
    assert s.expand(C.subs(z, q)) == 0
    D = s.cancel(C/(z-q))
    assert s.expand((z-q)*D-C) == 0

    P0 = s.expand(A.subs(z, 0)-u*B.subs(z, 0))
    Pm = s.expand(b**m*A.subs(z, m)-u*B.subs(z, m))
    c0, cm = P0.subs(u, 0), Pm.subs(u, 0)
    assert s.expand((c0*Pm-cm*P0)/u + c0*C.subs(z, 0)) == 0

    def coeff_det(F):
        return s.Matrix([
            [s.Poly(s.Poly(F, u).coeff_monomial(u**k), z)
             .coeff_monomial(z**a) for k in range(m)]
            for a in range(m)
        ]).det()

    phi = s.factor(coeff_det(A))
    omega = s.factor(coeff_det(D))
    expected = s.Rational((-1)**m, s.factorial(m)) \
        * b**(m*(m-1)//2) * (b-1)**(m*(m+1))
    assert s.factor(omega/phi-expected) == 0
    return m, phi, omega, expected


def falling_factorial_audit(m):
    b = s.symbols("b")
    c = b-1
    size = m+1
    T = s.zeros(size)
    for k in range(size):
        for t in range(k+1):
            T[k, t] = s.binomial(k, t)*b**t*c**(k-t)
    shift_minus_b = s.zeros(size)
    for t in range(size):
        shift_minus_b[t, t] = -c
        if t:
            shift_minus_b[t-1, t] = 1
    K = shift_minus_b**m*T

    change = s.zeros(size)
    for t in range(m):
        change[t, t] = t
        change[t+1, t] = t+1
    change[0, m] = 1
    coordinates = s.simplify(change.inv()*K)
    assert coordinates[m, m] == b**m
    assert all(coordinates[m, t] == 0 for t in range(m))
    L = coordinates[:m, :m]
    expected = s.Rational((-1)**m, s.factorial(m)) \
        * b**(m*(m-1)//2)*c**(m*(m+1))
    assert s.factor(L.det()-expected) == 0


if __name__ == "__main__":
    for m in range(1, 5):
        print(geometric_packet(m))
    for m in range(1, 6):
        falling_factorial_audit(m)
    print("PASS: zero-residue duality and determinant identity checked")
