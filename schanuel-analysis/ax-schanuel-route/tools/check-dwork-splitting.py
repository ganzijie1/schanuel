from fractions import Fraction
from math import factorial, log


def v_p_fraction(value, p):
    if value == 0:
        return 10**9

    def valuation(integer):
        result = 0
        while integer % p == 0:
            result += 1
            integer //= p
        return result

    return valuation(abs(value.numerator)) - valuation(value.denominator)


def normalized_coefficient(n, p):
    # c_n/pi_p^n after using pi_p^(p-1)=-p.
    total = Fraction(0)
    for b in range(n // p + 1):
        total += Fraction(1, p**b * factorial(n - p * b) * factorial(b))
    return total


for prime in (3, 5, 7, 11):
    for n in range(80):
        normalized = normalized_coefficient(n, prime)
        pi_valuation = n + (prime - 1) * v_p_fraction(normalized, prime)
        assert pi_valuation >= 0

    finite_normalized = log(prime) / (prime - 1)
    archimedean = log(prime ** (1 / (prime - 1)))
    assert abs(finite_normalized - archimedean) < 1e-12

print("Dwork coefficient integrality and ramification equality: all checks passed")
