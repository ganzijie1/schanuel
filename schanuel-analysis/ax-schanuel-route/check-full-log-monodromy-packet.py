from fractions import Fraction


log_radius = 1.4763359659736186

tau_seven = (
    Fraction(48, 49)
    + Fraction(1, 2) * Fraction(33, 49)
    + Fraction(1, 3) * Fraction(13, 49)
)
tau_eight = (
    Fraction(63, 64)
    + Fraction(1, 2) * Fraction(48, 64)
    + Fraction(1, 3) * Fraction(15, 64)
)

assert tau_seven == Fraction(59, 42)
assert tau_eight == Fraction(23, 16)
assert float(tau_seven) > Fraction(6, 7) * log_radius
assert float(tau_eight) > Fraction(7, 8) * log_radius

print("tau_7 =", tau_seven)
print("ideal rank-7 threshold =", Fraction(6, 7) * log_radius)
print("tau_8 =", tau_eight)
print("ideal rank-8 threshold =", Fraction(7, 8) * log_radius)

