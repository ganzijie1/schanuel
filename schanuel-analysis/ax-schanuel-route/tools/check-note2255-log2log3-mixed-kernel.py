from fractions import Fraction


def det2(a, b, c, d):
    return a*d-b*c


def g(rho, n):
    return sum(rho**l/Fraction(l) for l in range(1, n+1))


rho2, rho3 = Fraction(1, 2), Fraction(2, 3)
for c0 in (Fraction(2, 5), Fraction(7, 3)):
    for N in range(1, 8):
        for M in range(1, 8):
            x0, x1 = g(rho2, N), g(rho2, N+1)
            y0, y1 = g(rho3, M), g(rho3, M+1)
            F00, F01 = x0*y0-c0, x0*y1-c0
            F10, F11 = x1*y0-c0, x1*y1-c0
            lhs = det2(F00, F01, F10, F11)
            rhs = -c0*rho2**(N+1)/Fraction(N+1)*rho3**(M+1)/Fraction(M+1)
            assert lhs == rhs

# Every 3x3 determinant vanishes because F=x*y^t-c*1*1^t has rank <=2.
def det3(A):
    return (A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1])
            -A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])
            +A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0]))

for c0 in (Fraction(1), Fraction(11, 7)):
    xs = [g(rho2, n) for n in (1, 3, 6)]
    ys = [g(rho3, n) for n in (2, 4, 7)]
    A = [[x*y-c0 for y in ys] for x in xs]
    assert det3(A) == 0

print("note2255 log2-log3 mixed minor identity and rank-two obstruction verified")
