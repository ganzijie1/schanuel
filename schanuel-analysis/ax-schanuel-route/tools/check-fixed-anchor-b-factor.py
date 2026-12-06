import itertools
import sympy as s

b, t, u, z = s.symbols('b t u z')


def exponents(m):
    at_zero = m*(m-1)*(2*m-1)//6
    at_one = m*(m*m-1)//3
    degree = m*(m-1)*(4*m+1)//6
    assert at_zero+at_one == degree

    low = []
    high = []
    I = set(range(1, m))
    for k in range(m):
        values = [sum(I-set(K))+sum(H)
                  for K in itertools.combinations(sorted(I), k)
                  for H in itertools.combinations(range(m+1), k)]
        low.append(min(values))
        high.append(max(values))
        assert low[-1] == (k*(k-1)+(m-k-1)*(m-k))//2
        assert high[-1] == m*(m-1)//2+k*(m-k)
    assert sum(low) == at_zero
    assert sum(high) == degree
    assert sum(j*(j+1) for j in range(m)) == at_one


def valuation(poly, variable):
    P = s.Poly(s.expand(poly), variable)
    return min(monomial[0] for monomial, coefficient in P.terms()
               if coefficient != 0)


def error_matrix(m, q_value=s.Rational(1, 2)):
    # Falling-factorial coordinates for the rescaled high data b^(q+h).
    def fall(value, r):
        return s.prod(value-h for h in range(r))/s.factorial(r)

    hs = [q_value+h for h in range(m+1)]
    lagrange_at = {
        a: [s.prod((a-hs[ell])/(hs[h]-hs[ell])
                   for ell in range(m+1) if ell != h)
            for h in range(m+1)]
        for a in range(1, m)
    }
    order = 2*m*m+2

    def power(exponent):
        return s.series((1+t)**exponent, t, 0, order).removeO()

    return s.Matrix([
        [s.expand(power(a)*fall(a, r)-sum(
            lagrange_at[a][h]*power(hs[h])*fall(hs[h], r)
            for h in range(m+1)))
         for a in range(1, m)]
        for r in range(m)
    ])


def audit_error_minors(m):
    D = error_matrix(m)
    for j in range(1, m):
        vals = []
        for rows in itertools.combinations(range(m), j):
            for cols in itertools.combinations(range(m-1), j):
                det = s.factor(D.extract(rows, cols).det())
                if det != 0:
                    vals.append(valuation(det, t))
        assert min(vals) >= j*(j+1)


def phi_special_q(m, q_value=s.Rational(1, 2)):
    def v(value):
        return s.Matrix([value**r for r in range(m)])

    hs = [q_value+h for h in range(m+1)]
    ell = [s.prod((z-hs[j])/(hs[h]-hs[j])
                  for j in range(m+1) if j != h)
           for h in range(m+1)]
    R = sum((ell[h]*b**h*v(hs[h]) for h in range(m+1)), s.zeros(m, 1))
    fixed = [b**a*v(a)-u*R.subs(z, a) for a in range(1, m)]
    A = s.expand(s.Matrix.hstack(*fixed, v(z)).det())
    matrix = s.Matrix([
        [s.Poly(s.Poly(A, u).coeff_monomial(u**k), z)
         .coeff_monomial(z**ell_degree) for k in range(m)]
        for ell_degree in range(m)
    ])
    return s.factor(matrix.det())


for size in range(1, 9):
    exponents(size)

for size in range(2, 5):
    audit_error_minors(size)

for size in range(1, 5):
    phi = phi_special_q(size)
    zero, one, _ = (size*(size-1)*(2*size-1)//6,
                    size*(size*size-1)//3,
                    size*(size-1)*(4*size+1)//6)
    quotient = s.factor(phi/(b**zero*(b-1)**one))
    assert quotient != 0 and not quotient.has(b)

print('PASS: fixed-anchor b-degree and b=0,1 valuation filtrations')
