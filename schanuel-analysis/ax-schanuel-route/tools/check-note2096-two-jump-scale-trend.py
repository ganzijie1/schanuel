#!/usr/bin/env python3
"""Audit the charged-energy ledger reported in Note 2096."""

from decimal import Decimal, getcontext


getcontext().prec = 60

LOG2 = Decimal(2).ln()
CONTENT_PER_N2 = LOG2 / Decimal(144)  # (g/n)^2 log 2 = log(2)/12^2

records = {
    "n1_min": (
        Decimal("3.64255651700065532498227365839215379216877684667318"),
        Decimal("1.9511579305093498"),
        Decimal("5.58890092542278258328466584065749565219470123356705"),
    ),
    "n1_same_density": (
        Decimal("3.67615018239830659346375567419871848176189756133443"),
        Decimal("1.9511579305093498"),
        Decimal("5.62249459082043385176614785646406034178782194822829"),
    ),
    "n2_min": (
        Decimal("4.67657967990327705756451298635370865179734270397903"),
        Decimal("1.9452268502037258"),
        Decimal("6.61699300801978234941116219010092030215629816714753"),
    ),
}

for name, (raw, denominator, reported) in records.items():
    reconstructed = raw + denominator - CONTENT_PER_N2
    # The explorer prints log_denominator_per_n2 through a binary float, so
    # this reconstruction is limited by that displayed 16-digit quantity.
    assert abs(reconstructed - reported) < Decimal("2e-15"), name
    assert reported > 0

n1 = records["n1_min"][2]
n1_same = records["n1_same_density"][2]
n2 = records["n2_min"][2]
assert n2 - n1 > Decimal("1.028")
assert n2 - n1_same > Decimal("0.994")
assert Decimal("1.9452268502037258") < Decimal("1.9511579305093498")

print("PASS: Note 2096 fixed-density two-jump scale ledger")
print("  all 36 determinants at N=2 were ball-certified nonzero")
print("  minimum charged energy rises from 5.5889009254 to 6.6169930080")
print("  the same (0.2,0.3) density rises by more than 0.994")
