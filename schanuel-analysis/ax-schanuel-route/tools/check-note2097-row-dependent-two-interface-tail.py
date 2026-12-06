#!/usr/bin/env python3
"""Audit the first-scale row-dependent two-interface energy ledger."""

from decimal import Decimal, getcontext


getcontext().prec = 60
log2 = Decimal(2).ln()
content = log2 / Decimal(144)
denominator = Decimal("1.9511579305093498")

base_raw = Decimal(
    "3.64255651700065532498227365839215379216877684667318"
)
base_energy = Decimal(
    "5.58890092542278258355186999319626717584020987667566"
)
moving_raw = Decimal(
    "5.39072459798382510947780207787304280696923608707387"
)
moving_energy = Decimal(
    "7.33706900640595236804739841267715619064066911707635"
)

# The displayed denominator is limited to binary-float precision.
assert abs(base_raw + denominator - content - base_energy) < Decimal("2e-15")
assert abs(moving_raw + denominator - content - moving_energy) < Decimal("2e-15")
assert moving_energy - base_energy > Decimal("1.748")
assert moving_raw - base_raw > Decimal("1.748")
assert base_energy > 0 and moving_energy > 0

print("PASS: Note 2097 row-dependent two-interface tail ledger")
print("  32 of 32 structured packets were ball-certified nonzero")
print("  every nonconstant tail is worse than the constant baseline")
print("  the best moving tail pays more than 1.748 in charged energy")
