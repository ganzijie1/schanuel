import math


def agm(a: float, b: float) -> float:
    while abs(a - b) > 1e-16 * max(abs(a), abs(b)):
        a, b = (a + b) / 2, math.sqrt(a * b)
    return a


def elliptic_k(parameter: float) -> float:
    return math.pi / (2 * agm(1.0, math.sqrt(1.0 - parameter)))


eta = lambda a: 0.5 * math.log((a + 1) / (a - 1))
assert abs(eta(2) - eta(3) - eta(5)) < 1e-15

r3 = (3 - math.sqrt(8), 3 + math.sqrt(8))
r5 = (5 - math.sqrt(24), 5 + math.sqrt(24))
products = sorted(a * b * c for a in r3 for b in r3 for c in r5)

expected = [
    0.00297376629235,
    0.10102051443364,
    0.10102051443364,
    0.29139874893624,
    3.4317237244516,
    9.8989794855663,
    9.8989794855663,
    336.27390376032,
]
for actual, target in zip(products, expected):
    assert abs(actual - target) < 2e-12 * max(1.0, target)

x1 = 5 - 2 * math.sqrt(6)
a_odd = x1 * x1 / (1 - x1)
m = a_odd / (a_odd + 4)
r_cov = (
    (a_odd + 4)
    * 8
    * m
    * (1 - m)
    * elliptic_k(m)
    * elliptic_k(1 - m)
    / math.pi
)

assert abs(a_odd - 0.011351921262150823) < 1e-15
assert abs(r_cov - 0.1958532080346801) < 1e-14
assert r_cov < 1

print(f"eta2-eta3-eta5 = {eta(2) - eta(3) - eta(5):.3e}")
print(f"A_odd = {a_odd:.16f}")
print(f"R_cov = {r_cov:.16f}")
print(f"log R_cov = {math.log(r_cov):.16f}")

