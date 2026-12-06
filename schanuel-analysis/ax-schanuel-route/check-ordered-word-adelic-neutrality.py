"""Check product-formula neutrality of the target theta normalization."""

from fractions import Fraction
from math import gcd, log


def valuation(value: Fraction, prime: int) -> int:
    numerator = abs(value.numerator)
    denominator = value.denominator
    result = 0
    while numerator and numerator % prime == 0:
        numerator //= prime
        result += 1
    while denominator % prime == 0:
        denominator //= prime
        result -= 1
    return result


z = Fraction(9, 100)
places = [2, 3, 5]
log_product = log(float(z))
for prime in places:
    log_product += -valuation(z, prime) * log(prime)
assert abs(log_product) < 1e-12

# If q=a/d is reduced, h=d(2A^2-AB)-a has coefficient content one.
for denominator in range(1, 30):
    for numerator in range(-30, 31):
        if gcd(abs(numerator), denominator) == 1:
            assert gcd(gcd(2 * denominator, denominator), abs(numerator)) == 1

print("theta target ratio is product-formula neutral and the rational H carrier is primitive")
