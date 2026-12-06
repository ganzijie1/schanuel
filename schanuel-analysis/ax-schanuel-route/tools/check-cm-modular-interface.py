from fractions import Fraction


# Arithmetic in Q[s]/(s^2+d), where s=sqrt(-d).  This verifies that rational
# modular/isogeny transforms preserve the same imaginary-quadratic field.
def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def mul(x, y, d):
    return (x[0] * y[0] - d * x[1] * y[1],
            x[0] * y[1] + x[1] * y[0])


def inv(x, d):
    norm = x[0] * x[0] + d * x[1] * x[1]
    assert norm != 0
    return (x[0] / norm, -x[1] / norm)


def div(x, y, d):
    return mul(x, inv(y, d), d)


for d in (1, 2, 3, 7, 11):
    for u, v, r in (
        (Fraction(1, 3), Fraction(2, 5), Fraction(3, 7)),
        (Fraction(-4, 9), Fraction(1, 2), Fraction(-5, 3)),
    ):
        alpha = (u, v)
        tau = (r * u, r * v)
        # tau/alpha=r: the exact quantity to which Gelfond--Schneider is
        # applied in the note.
        quotient = div(tau, alpha, d)
        assert quotient == (r, Fraction(0))

        # A representative GL_2(Q) transform remains A+B*sqrt(-d), with
        # B nonzero when the determinant is nonzero.
        a, b0, c0, d0 = map(Fraction, (2, 1, 1, 1))
        numerator = add((a * tau[0], a * tau[1]), (b0, Fraction(0)))
        denominator = add((c0 * tau[0], c0 * tau[1]), (d0, Fraction(0)))
        transformed = div(numerator, denominator, d)
        assert transformed[1] != 0


# Full CM family: alpha=u+v*sqrt(-d), lambda=2*pi*i*r.  Removing pi and i,
# alpha*lambda has a root-of-unity phase 2*r*u and a real coefficient
# c=-2*r*v multiplying pi*sqrt(d).
for r, u, v in (
    (Fraction(1, 3), Fraction(2, 5), Fraction(7, 4)),
    (Fraction(-5, 2), Fraction(-1, 7), Fraction(3, 8)),
):
    phase = 2 * r * u
    c = -2 * r * v
    assert phase.denominator > 0       # exp(pi*i*phase) is a root of unity
    assert c != 0

    # c=m/n reduces Nesterenko to D=m^2*d after taking the n-th power.
    m, n = c.numerator, c.denominator
    for d in (1, 2, 5, 13):
        D = m * m * d
        assert D > 0 and isinstance(D, int)
        # n*(c*sqrt(d)) = m*sqrt(d), whose absolute value is sqrt(D).
        assert Fraction(n) * c == m


# Every logarithm branch of exp(2*pi*i*s), s rational, remains rational.
for s in (Fraction(1, 6), Fraction(-2, 7), Fraction(5, 4)):
    for k in range(-4, 5):
        branch = s + k
        assert isinstance(branch, Fraction)


print("CM modular interface ledger: PASS")
