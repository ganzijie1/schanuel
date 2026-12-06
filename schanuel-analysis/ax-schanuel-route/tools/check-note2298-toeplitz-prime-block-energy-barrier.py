from fractions import Fraction
from math import factorial

import sympy as sp


def one_moment(base, k):
    if k > 0:
        return Fraction(base**k - 1, k * base**k)
    if k < 0:
        return Fraction(base**(-k) - 1, -k)
    raise ValueError("the zero moment is the formal target")


def rational_moment(k):
    if k == 0:
        return Fraction(0)
    return one_moment(2, k) * one_moment(3, k)


def R(size):
    return sp.Matrix([
        [sp.Rational(rational_moment(i-j).numerator,
                     rational_moment(i-j).denominator)
         for j in range(size)]
        for i in range(size)
    ])


# These are the only residue-block sizes in n/9 < q <= n/2.
determinants = [sp.factor(R(size).det()) for size in range(2, 10)]
assert all(value != 0 for value in determinants)


# Check the Frobenius digit reduction and the resulting full-rank block
# decomposition on representative primes and matrix sizes.
for q in (11, 13, 17, 19, 23):
    for k in range(-8, 9):
        if k == 0:
            continue
        lhs = rational_moment(q*k) * q*q
        rhs = rational_moment(k)
        assert lhs.denominator % q != 0
        assert rhs.denominator % q != 0
        assert (lhs.numerator * pow(lhs.denominator, -1, q)
                - rhs.numerator * pow(rhs.denominator, -1, q)) % q == 0


# A completely rational certificate for
# log((sqrt(6)-1)/(2*6**(1/4))) > -5/6, hence in particular > -7/9.
# We use sqrt(6)>2449/1000, 6**(1/4)<1566/1000, and the positive
# Taylor lower bound for exp(5/6).
sqrt_lower = Fraction(2449, 1000)
fourth_root_upper = Fraction(1566, 1000)
assert sqrt_lower**2 < 6
assert fourth_root_upper**4 > 6
exp_lower = sum(Fraction(5, 6)**k / factorial(k) for k in range(4))
assert exp_lower * (sqrt_lower - 1) > 2 * fourth_root_upper

print("R_2,...,R_9 determinants:")
for size, value in enumerate(determinants, 2):
    print(size, value)
print("note2298 prime-block and energy-gap certificates verified")
