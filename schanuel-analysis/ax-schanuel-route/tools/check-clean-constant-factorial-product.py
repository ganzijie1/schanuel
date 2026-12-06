import sympy as s

q, x = s.symbols('q x')


def V(k):
    return s.prod(s.factorial(j) for j in range(1, k))


def constant_formula(m):
    numerator = s.prod(s.factorial(j)**(3*(m-j-1))
                       for j in range(1, m-1))
    denominator = s.prod(s.factorial(h)**(h-1)
                         for h in range(2, m+1))
    return s.Rational((-1)**(m*(m-1)//2))*numerator/denominator


def row_product(m):
    ans = s.Rational((-1)**(m*(m-1)//2))
    for k in range(m):
        ans *= V(k)**2*V(m-1-k)/s.prod(
            s.factorial(h) for h in range(m-k+1, m+1))
    return s.factor(ans)


def cardinal_leader(m, k):
    if k == 0:
        return s.Integer(1)
    K = list(range(1, k+1))
    H = list(range(m-k+1, m+1))
    matrix = s.Matrix([
        [s.prod((a-q-ell)/(h-ell)
                for ell in range(m+1) if ell != h)
         for h in H] for a in K
    ])
    degree = k*(m-k+1)
    actual = s.Poly(s.cancel(matrix.det()), q).coeff_monomial(q**degree)
    predicted = (-1)**degree*V(k)/s.prod(
        s.factorial(h) for h in H)
    assert s.factor(actual-predicted) == 0


known = [
    s.Integer(1), -s.Rational(1, 2), -s.Rational(1, 72),
    s.Rational(1, 124416), s.Rational(1, 14929920000),
    -s.Rational(1, 120932352000000000),
    -s.Rational(1, 48018049696512000000000000),
]

for m in range(1, 21):
    assert s.factor(row_product(m)-constant_formula(m)) == 0

for m in range(2, 8):
    for k in range(1, m):
        cardinal_leader(m, k)

for m, expected in enumerate(known, 1):
    assert constant_formula(m) == expected

print('constants:', [constant_formula(m) for m in range(1, 8)])
print('PASS: clean-family rational constant factorial product')
