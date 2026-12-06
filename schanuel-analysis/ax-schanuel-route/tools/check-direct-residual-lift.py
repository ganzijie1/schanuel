import itertools
import sympy as s

x = s.symbols('Theta')


def minors(M, k):
    return [s.expand(M[:, J].det())
            for J in itertools.combinations(range(M.cols), k)]


# Nontrivial old content Delta=x and residual quotient rho=x.
A = s.Matrix([[x, 0, x, 0], [0, 1, 1, x]])
v = s.Matrix([[0, x*(1+x), x**4, 0]])
H = A.col_join(v)
Delta = s.gcd_list(minors(A, 2))
Delta_hat = s.gcd_list(minors(H, 3))
assert s.expand(Delta) == x
assert s.expand(Delta_hat) == x**2
assert s.cancel(Delta_hat/Delta) == x

residuals = []
for J in itertools.combinations(range(A.cols), A.rows+1):
    z = s.zeros(A.cols, 1)
    for k, col in enumerate(J):
        JJ = list(J[:k] + J[k+1:])
        z[col] = (-1)**k * A[:, JJ].det()
    assert A*z == s.zeros(A.rows, 1)
    assert all(s.rem(s.Poly(z[i], x), s.Poly(Delta, x)) == 0
               for i in range(z.rows))
    c = s.simplify(z/Delta)
    g = s.expand((v*c)[0])
    aug = s.expand(H[:, J].det())
    assert s.expand(g-(-1)**A.rows*aug/Delta) == 0
    residuals.append(g)
assert s.expand(s.gcd_list(residuals)) in (x, -x)

# Minimal local/global counterexample: inverse modulo x^D is forced.
D = 7
geom = sum((-x)**k for k in range(D))
assert s.expand((1+x)*geom - (1-(-x)**D)) == 0
assert s.rem(s.Poly(geom*(1+x), x), s.Poly(x**D, x)) == s.Poly(1, x)
assert s.degree(geom, x) == D-1

# Uniqueness modulo x^D: any solution has this residue class, hence no
# representative of degree below D-1.
for deg in range(D-1):
    coeffs = s.symbols('c0:'+str(deg+1))
    trial = sum(coeffs[k]*x**k for k in range(deg+1))
    equations = [s.expand((1+x)*trial-1).coeff(x, k) for k in range(D)]
    assert s.solve(equations, coeffs, dict=True) == []

# Sharp degree-plus-one subcover family.
primes = [x-k for k in range(1, 6)]
family = [s.prod(primes[:i] + primes[i+1:]) for i in range(len(primes))]
assert s.gcd_list(family) == 1
for omitted in range(len(family)):
    proper = family[:omitted] + family[omitted+1:]
    assert s.degree(s.gcd_list(proper), x) == 1

print('PASS: normalized Pluecker lifts and sharp local/global Bezout obstruction checked')
