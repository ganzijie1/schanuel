#!/usr/bin/env python3
"""Check failure of digit-additive valuations and supersingular half-slopes."""


def q_values(base, maximum):
    values = [1, 1+base]
    for order in range(2, maximum+1):
        numerator = ((2*order-1)*(base+1)*values[-1]
                     -(order-1)*(base-1)**2*values[-2])
        assert numerator % order == 0
        values.append(numerator//order)
    return values[:maximum+1]


def valuation(number, prime):
    result = 0
    while number % prime == 0:
        number //= prime
        result += 1
    return result


q2 = q_values(2, 1200)
q3 = q_values(3, 264)

# Two bad base-p digits need not give valuation two.
assert valuation(q2[4], 3) == 1       # 4=(11)_3
assert valuation(q2[24], 7) == 1      # 24=(33)_7
assert valuation(q2[60], 11) == 1     # 60=(55)_11
assert valuation(q2[264], 23) == 1    # 264=(11,11)_23
assert valuation(q3[264], 23) == 1

# Along the repeated middle-digit tower n=(p^s-1)/2, the tested
# supersingular CM cases have ceiling(s/2), not s, valuation.
for prime, maximum_level in ((3, 5), (7, 4), (11, 3)):
    for level in range(1, maximum_level+1):
        order = (prime**level-1)//2
        assert valuation(q2[order], prime) == (level+1)//2

print("note2320 digit-additivity fails and tested supersingular towers have half-slope")

