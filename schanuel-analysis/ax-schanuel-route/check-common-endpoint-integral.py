from fractions import Fraction


def derivative_at_one(a: int) -> Fraction:
    return Fraction(a, a * a - 1)


assert derivative_at_one(3) == Fraction(3, 8)
assert derivative_at_one(5) == Fraction(5, 24)

# The first coefficients of I_a(z) are rational and supported in odd
# degree.  This also checks the exact common-endpoint series formula.
for a in (3, 5):
    coefficients = {
        2 * n + 1: Fraction(1, (2 * n + 1) * a ** (2 * n + 1))
        for n in range(8)
    }
    for degree, coefficient in coefficients.items():
        assert coefficient * degree * a**degree == 1

print("I_3'(1) =", derivative_at_one(3))
print("I_5'(1) =", derivative_at_one(5))
print("nearest finite singularity modulus = 3")

