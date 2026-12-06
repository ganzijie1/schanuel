"""Checks the exact ordinary-lattice paired determinant and Barnes constant."""
import math
import sympy as sp


def superfactorial(r):
    return math.prod(math.factorial(j) for j in range(1, r))


x = sp.symbols("x")
for N in range(2, 10, 2):
    s = N // 2
    A = sp.Matrix([
        [x**(j-i)/sp.factorial(j-i) if j >= i else 0 for j in range(N)]
        for i in range(s)
    ])
    T = sp.Matrix([
        [(-1)**(i-j)*sp.binomial(i, j) if i >= j else 0 for j in range(N)]
        for i in range(N)
    ])
    divided = sp.factor(A.col_join(A*T).det())
    ordinary = sp.factor(divided * superfactorial(N))
    expected_constant = sp.Rational(superfactorial(s)**4, superfactorial(N))
    polynomial = sp.Poly(ordinary, x)
    assert polynomial.monoms() == [(N*N//2,)]
    assert abs(polynomial.LC()) == expected_constant

zeta_prime_minus_one = -0.16542114370045092921
for N in (40, 80, 160, 320):
    s = N // 2
    log_ratio = 4*sum(math.lgamma(j + 1) for j in range(1, s)) - sum(
        math.lgamma(j + 1) for j in range(1, N)
    )
    main = (
        -(N*N/2)*math.log(2)
        +(N/2)*math.log(2*math.pi)
        -0.25*math.log(N/2)
        +(1/12)*math.log(2)
        +3*zeta_prime_minus_one
    )
    assert abs(log_ratio - main) < 0.01

print("ordinary-lattice paired determinant quadratic window: passed")
