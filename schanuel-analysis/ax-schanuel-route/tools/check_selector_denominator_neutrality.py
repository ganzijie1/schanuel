"""The nonselected denominator norm consumes the full one-sixth margin."""
import sympy as sp


d, T, logq = sp.symbols("d T logq", positive=True)
total_entry_norm = d * sp.Rational(1, 2) * T * logq
selected_prime_part = d * sp.Rational(1, 3) * T * logq
denominator_norm = sp.expand(total_entry_norm - selected_prime_part)
assert denominator_norm == d * T * logq / 6

high_quotient = d * sp.Rational(2, 3) * T * logq
arch_growth = d * sp.Rational(1, 2) * T * logq
assert high_quotient - arch_growth == denominator_norm

print("scalar denominator absorption consumes exactly the one-sixth margin: passed")
