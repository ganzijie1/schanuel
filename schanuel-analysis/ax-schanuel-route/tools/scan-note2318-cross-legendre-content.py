#!/usr/bin/env python3
"""Audit aggregate common content of Q_m(2) and Q_m(3)."""

from math import gcd, log

maximum = 160
checkpoints = {10, 20, 30, 40, 60, 80, 100, 120, 140, 160}


def q_values(base):
    values = [1, 1+base]
    for order in range(2, maximum+1):
        numerator = ((2*order-1)*(base+1)*values[-1]
                     -(order-1)*(base-1)**2*values[-2])
        assert numerator % order == 0
        values.append(numerator//order)
    return values


q2 = q_values(2)
q3 = q_values(3)
lcm2 = lcm3 = 1

print("N logL2/N^2 logL3/N^2 logCross/N^2 cross-digits")
for order in range(1, maximum+1):
    lcm2 = lcm2//gcd(lcm2, q2[order])*q2[order]
    lcm3 = lcm3//gcd(lcm3, q3[order])*q3[order]
    if order in checkpoints:
        cross = gcd(lcm2, lcm3)
        print(order,
              f"{log(lcm2)/order**2:.6f}",
              f"{log(lcm3)/order**2:.6f}",
              f"{log(cross)/order**2:.6f}",
              len(str(cross)))

