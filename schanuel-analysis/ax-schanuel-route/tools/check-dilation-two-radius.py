from math import factorial, lgamma, log


def exact_gain(n, multiplicity, alpha):
    radius = alpha * n
    return multiplicity * (lgamma(n + 1) - n * log(radius))


for n in (10, 100, 1000):
    for multiplicity in (1, 3, 11):
        for alpha in (1.1, 2.0, 5.0):
            gain = exact_gain(n, multiplicity, alpha)
            main = -multiplicity * n * (1 + log(alpha))
            # Stirling error is O(T log N).
            assert abs(gain - main) <= 2 * multiplicity * log(n + 1)


for multiplicity, exponential_type in ((5.0, 2.0), (7.0, 6.0), (3.0, 4.0)):
    if exponential_type < multiplicity:
        alpha = multiplicity / exponential_type
        surplus = multiplicity * (1 + log(alpha)) - exponential_type * alpha
        assert abs(surplus - multiplicity * log(multiplicity / exponential_type)) < 1e-12
        assert surplus > 0
    else:
        surplus = multiplicity - exponential_type
        assert surplus <= 0

print("integer-center two-radius constants and threshold: all checks passed")
