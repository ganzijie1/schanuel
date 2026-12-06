#!/usr/bin/env python3
"""Audit Note 2115's exchange identity and second-scale rate ledger."""

from __future__ import annotations

import math
from decimal import Decimal, getcontext


def beta_logdet(features, n, b, q):
    value = sum(
        math.lgamma(a + b + 1) - math.lgamma(a + b + q + n + 1)
        for a in features
    )
    value += sum(
        math.log(features[j] - features[i])
        for i in range(len(features))
        for j in range(i + 1, len(features))
    )
    return value


def exchange_delta(features, old, new, n, b, q):
    value = (
        math.lgamma(new + b + 1) - math.lgamma(new + b + q + n + 1)
        - math.lgamma(old + b + 1) + math.lgamma(old + b + q + n + 1)
    )
    return value + sum(
        math.log(abs(new - a)) - math.log(abs(old - a))
        for a in features if a != old
    )


# Deterministic exact-form check of the optimized exchange update.
features = [0, 2, 5, 7, 9, 12]
trial = sorted((set(features) - {5}) | {11})
lhs = beta_logdet(trial, 6, 3, 4) - beta_logdet(features, 6, 3, 4)
rhs = exchange_delta(features, 5, 11, 6, 3, 4)
assert abs(lhs - rhs) < 1e-12

omitted = [48, 49, 50, 51, 52, 53, 55, 56, 57, 58, 59, 60,
           62, 63, 64, 65, 66, 68, 69, 70, 72, 73, 75]
assert len(omitted) == 119 - 96 == 23
assert min(omitted) == 48 and max(omitted) == 75
assert sorted(set(range(48, 76)) - set(omitted)) == [54, 61, 67, 71, 74]

getcontext().prec = 50
pair2 = Decimal("5.0762487583507070172752253727927704059")
full2 = Decimal("5.3401408664250208571150323490682826633")
gap2 = full2 - pair2
assert gap2 == Decimal("0.2638921080743138398398069762755122574")
assert gap2 * Decimal(96**2) > Decimal(2432)

pair1 = Decimal("4.139399142164318")
full1 = Decimal("4.141315175391958")
gap1 = full1 - pair1
assert gap1 == Decimal("0.001916033227640")
assert gap2 > 100 * gap1

print("PASS: Note 2115 exchange identity, exclusion band, and rate gaps")

