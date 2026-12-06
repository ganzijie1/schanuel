from fractions import Fraction


def squarefree_part(value: int) -> int:
    value = abs(value)
    result = 1
    prime = 2
    while prime * prime <= value:
        exponent = 0
        while value % prime == 0:
            value //= prime
            exponent += 1
        if exponent % 2:
            result *= prime
        prime += 1
    return result * value


solutions = []
for a in range(2, 100):
    for b in range(2, 100):
        if (a - 2) * (b - 2) == 3:
            solutions.append((a, b))
assert solutions == [(3, 5), (5, 3)]

fields = {a: squarefree_part(a * a - 1) for a in (2, 3, 5)}
assert fields == {2: 3, 3: 2, 5: 6}

for upper in range(1, 20):
    product = Fraction(1)
    for m in range(upper, 3 * upper):
        product *= Fraction(m + 1, m)
    assert product == 3

print("two-term solutions:", solutions)
print("quadratic square classes:", fields)
print("telescoping products verified for 1 <= M < 20")

