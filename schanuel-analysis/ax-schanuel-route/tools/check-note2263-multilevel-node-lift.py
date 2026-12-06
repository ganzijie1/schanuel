from fractions import Fraction
from math import comb, factorial


nodes = [Fraction(1, 3), Fraction(1, 2), Fraction(2, 3),
         Fraction(1), Fraction(3, 2), Fraction(2)]


def forward_root_power(x, n, i):
    return sum(Fraction(comb(n, u)) * (-x)**(n-u)
               * x**(i+u) / Fraction(i+u+1)
               for u in range(n+1))


for x in nodes:
    for n in range(9):
        for i in range(9):
            expected = ((-1)**n * x**(i+n)
                        * Fraction(factorial(i)*factorial(n),
                                   factorial(i+n+1)))
            assert forward_root_power(x, n, i) == expected

print("note2263 exact matched-node beta lift verified")
