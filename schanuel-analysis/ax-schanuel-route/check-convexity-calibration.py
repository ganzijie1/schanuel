import math
from fractions import Fraction


tau_three = Fraction(8, 9)
tau_four_optimistic = Fraction(59, 48)
tau_four_direct = Fraction(125, 96)

required_log_radius = 4 * tau_four_optimistic - 3 * tau_three
required_direct = 4 * tau_four_direct - 3 * tau_three

assert required_log_radius == Fraction(9, 4)
assert required_direct > required_log_radius

# N_4 - N_3 = S/12 for every S >= 0.
for numerator_twelve in range(101):
    s = Fraction(numerator_twelve, 12)
    n_three = Fraction(7, 3) - s / 3
    n_four = Fraction(7, 3) - s / 4
    assert n_four >= n_three

available_log_radius = 1.4763359659736186
assert available_log_radius < float(required_log_radius)

print("required log-radius, optimistic profile =", required_log_radius)
print("required log-radius, direct profile =", required_direct)
print(f"available log-radius = {available_log_radius:.16f}")
print("convexity numerator monotonicity verified")

