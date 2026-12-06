import sympy as s

x = s.symbols('x')


def val(p):
    P = s.Poly(s.expand(p), x)
    return min(mon[0] for mon, coeff in P.terms() if coeff)


# Exact PID example with N=2, m=4, L=2.  The maximal-minor divisor is x,
# while the chosen chart determinant is also x.
A = s.Matrix([[x, 0, x, 0], [0, 1, 1, x]])
B = [0, 1]
E = [2, 3]
AB = A[:, B]
D = s.expand(AB.det())
minors = []
for i in range(4):
    for j in range(i+1, 4):
        minors.append(s.expand(A[:, [i, j]].det()))
Delta = s.gcd_list(minors)
assert s.expand(D) == x and s.expand(Delta) == x

# Fundamental circuits, with free block D I_L.
F = s.zeros(4, 2)
for k, e in enumerate(E):
    F[e, k] = D
    F[slice(0, 2), k] = -AB.adjugate() * A[:, e]
assert A*F == s.zeros(2, 2)
assert s.expand(F[E, :].det()) == D**2

# A saturated kernel basis and the two determinant identities.
C = s.Matrix([[-1, 0], [-1, -x], [1, 0], [0, 1]])
assert A*C == s.zeros(2, 2)
assert s.expand(C[E, :].det()) == s.expand(D/Delta)
W = s.simplify((C.T*C).inv()*C.T*F)  # exact coordinates F=CW
assert C*W == F
assert s.expand(W.det()) == s.expand(D**(len(E)-1)*Delta)
assert val(W.det()) == len(E)*val(D)

# The paired alternant is NOT divisible by the beta Vandermonde for T=2.
bs = s.symbols('b0:4')
ys = s.symbols('y0:4')
Alt = s.Matrix([[1]*4, list(bs), list(ys),
                [ys[k]*bs[k] for k in range(4)]]).det()
V = s.prod(bs[j]-bs[i] for i in range(4) for j in range(i+1, 4))
quot = s.cancel(Alt/V)
assert s.denom(quot) != 1
assert s.Poly(Alt, *ys).total_degree() == 2

print('PASS: circuit index is D^(L-1)*Delta; false Vandermonde factor rejected')
