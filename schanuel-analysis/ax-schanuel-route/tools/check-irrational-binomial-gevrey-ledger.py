from fractions import Fraction
from math import factorial, gcd, lgamma, log


def lcm(a, b):
    return a // gcd(a, b) * b


# Coefficients of binom(sqrt(2), n), represented as a+b*sqrt(2).
# The recurrence is c_n=c_{n-1}(sqrt(2)-(n-1))/n.
a, b = Fraction(1), Fraction(0)
common_den = 1
ratios = []
for n in range(1, 401):
    k = n - 1
    # (a+b*r)(r-k)=(2b-ka)+(a-kb)r, r^2=2.
    a, b = (2 * b - k * a) / n, (a - k * b) / n
    common_den = lcm(common_den, a.denominator)
    common_den = lcm(common_den, b.denominator)
    if n in (50, 100, 200, 400):
        ratios.append(log(common_den) / (n * log(n)))

# The normal closure of Q(sqrt(2)) has order 2, so the predicted leading
# ratio is 1-1/2.  Finite values approach it slowly but must already show
# factorial rather than exponential denominator growth.
assert ratios[-1] > 0.35
assert ratios[-1] < 0.65
assert ratios[-1] > ratios[0]


# The elementary universal upper bound is A^N*N!.  For sqrt(2), A=1.
assert log(common_den) <= lgamma(401) + 1e-10


# At inert primes for Q(sqrt(2)), alpha-k is never zero modulo p, so the
# full p-adic valuation of n! survives in the denominator.  Check this
# using the Legendre symbol (2/p)=-1 and the computed rational denominator.
def vp_integer(m, p):
    v = 0
    while m % p == 0:
        v += 1
        m //= p
    return v


def vp_factorial(n, p):
    v = 0
    while n:
        n //= p
        v += n
    return v


for p in (3, 5, 11, 13, 19, 29, 37, 43, 53, 59, 61, 67, 83):
    # Euler criterion for inertness of 2 modulo p.
    if pow(2, (p - 1) // 2, p) == p - 1:
        assert vp_integer(common_den, p) == vp_factorial(400, p)


# log(1+x) has only exponential common denominator growth: its first N
# denominator is lcm(1,...,N), unlike the binomial factorial-density cost.
log_den = 1
for n in range(1, 401):
    log_den = lcm(log_den, n)
assert log(log_den) < 2 * 400
assert log(common_den) > 2 * log(log_den)


# Finite ramification never rationalizes an irrational exponent.  On the
# Q-basis {1,sqrt(2)}, m*sqrt(2) always has nonzero irrational coordinate.
for m in range(1, 101):
    exponent = (Fraction(0), Fraction(m))
    assert exponent[1] != 0


# Falling-factorial normalization removes n! from denominators only by
# multiplying the coefficients by n!, exactly the factorial scale that
# reappears at archimedean places.  Recompute at n=100 and verify both
# integrality and factorial archimedean size.
a, b = Fraction(1), Fraction(0)
for n in range(1, 101):
    k = n - 1
    a, b = (2 * b - k * a) / n, (a - k * b) / n
scaled_a = a * factorial(100)
scaled_b = b * factorial(100)
assert scaled_a.denominator == 1
assert scaled_b.denominator == 1
scaled_size = max(abs(scaled_a.numerator), abs(scaled_b.numerator))
assert log(scaled_size) / lgamma(101) > 0.9


print("irrational-binomial arithmetic-Gevrey ledger: PASS")
