import math
from fractions import Fraction


def agm(a: float, b: float) -> float:
    for _ in range(20):
        a, b = (a + b) / 2, math.sqrt(a * b)
    return a


tau_flat = Fraction(15, 16) + Fraction(7, 32)
tau_sharp = Fraction(7, 16)
tau_integrated = tau_flat + tau_sharp
tau_direct_layers = Fraction(15, 16) + (
    Fraction(1, 2) + Fraction(1, 3)
) * Fraction(7, 16)

assert tau_flat == Fraction(37, 32)
assert tau_integrated == Fraction(51, 32)
assert tau_direct_layers == Fraction(125, 96)
assert tau_direct_layers < tau_integrated

elliptic_k = math.pi / (2 * agm(1.0, math.sqrt(0.5)))
log_cover_radius = math.log(4 * elliptic_k**2 / math.pi)
assert log_cover_radius < float(tau_integrated)

print("tau_flat =", tau_flat)
print("tau_sharp =", tau_sharp)
print("tau_integrated =", tau_integrated)
print("tau_direct_layers =", tau_direct_layers)
print(f"integration-threshold deficit = {float(tau_integrated) - log_cover_radius:.16f}")

