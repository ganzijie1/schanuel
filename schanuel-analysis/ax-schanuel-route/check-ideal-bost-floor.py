import math
from fractions import Fraction


log_radius = 1.4763359659736186
tau_optimistic = Fraction(59, 48)
tau_direct = Fraction(125, 96)

ideal_bound_optimistic = log_radius / (log_radius - float(tau_optimistic))
ideal_bound_direct = log_radius / (log_radius - float(tau_direct))

assert Fraction(3, 4) * log_radius < float(tau_optimistic)
assert ideal_bound_optimistic > 4
assert ideal_bound_direct > ideal_bound_optimistic

print(f"three-quarters log radius = {0.75 * log_radius:.16f}")
print("optimistic tau_4 =", tau_optimistic)
print(f"ideal rank-four bound = {ideal_bound_optimistic:.16f}")
print(f"direct-profile rank-four bound = {ideal_bound_direct:.16f}")

