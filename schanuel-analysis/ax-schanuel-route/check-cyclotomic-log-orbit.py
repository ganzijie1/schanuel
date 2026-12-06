import cmath
import math


zeta = cmath.exp(2j * math.pi / 3)
a = cmath.log(1 - 1j)
a_bar = cmath.log(1 + 1j)
b = cmath.log(1 - zeta)
b_bar = cmath.log(1 - zeta.conjugate())

assert abs(a - (math.log(2) / 2 - 1j * math.pi / 4)) < 1e-14
assert abs(a_bar - (math.log(2) / 2 + 1j * math.pi / 4)) < 1e-14
assert abs(b - (math.log(3) / 2 - 1j * math.pi / 6)) < 1e-14
assert abs(b_bar - (math.log(3) / 2 + 1j * math.pi / 6)) < 1e-14
assert abs(a + a_bar - math.log(2)) < 1e-14
assert abs(b + b_bar - math.log(3)) < 1e-14

# Both independent conjugations fix the trace product.
products = {
    (u + v) * (s + t)
    for u, v in ((a, a_bar), (a_bar, a))
    for s, t in ((b, b_bar), (b_bar, b))
}
assert len(products) == 1

print("log-norm product =", products.pop().real)
print("log(2) log(3) =", math.log(2) * math.log(3))
