from fractions import Fraction
import mpmath as mp

mp.mp.dps = 80


def one_moment(base, k):
    if k == 0:
        return mp.log(base)
    if k > 0:
        return Fraction(base**k - 1, k*base**k)
    return Fraction(base**(-k) - 1, -k)


def as_mpf(x):
    if isinstance(x, Fraction):
        return mp.mpf(x.numerator)/x.denominator
    return x


rates = []
for n in range(1, 13):
    matrix = mp.matrix([
        [as_mpf(one_moment(2, i-j))*as_mpf(one_moment(3, i-j))
         for j in range(n)]
        for i in range(n)
    ])
    value = mp.det(matrix)
    expected_sign = -1 if (n*(n-1)//2) % 2 else 1
    assert expected_sign*value > 0
    rates.append(mp.log(abs(value))/(n*n))

assert rates[-1] < mp.mpf("-0.75")
print("note2276 Laurent Toeplitz sign and quadratic decay through order 12 verified")
