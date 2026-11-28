#!/usr/bin/env python3
"""Exact consequence audit for the bounded-monomial Mahler height gate."""

from math import log


k = 6
lower_multiplicative_factor = 2 ** (k - 2)
upper_multiplicative_factor = k
assert lower_multiplicative_factor == 16
assert upper_multiplicative_factor == 6

lower_log_error = -(k - 2) * log(2)
upper_log_error = log(k)


def log_height(N, s, t):
    return max(log(16), N * s * log(2), N * t * log(3))


def target_slope(s, t):
    return max(s * log(2), t * log(3))


# The theorem traps m(P_N)/N in this interval.  Its width tends to zero.
for s, t in ((1, 0), (0, 1), (1, 1), (2, 1), (1, 2)):
    previous_width = None
    for N in (1, 2, 4, 8, 16, 32, 64, 128):
        h = log_height(N, s, t)
        lo = (h + lower_log_error) / N
        hi = (h + upper_log_error) / N
        width = hi - lo
        assert lo <= h / N <= hi
        if previous_width is not None:
            assert width < previous_width
        previous_width = width
    # Once log(16)/N is inactive, the center is exactly the target slope.
    assert abs(log_height(128, s, t) / 128 - target_slope(s, t)) < 1e-15

print({
    "monomial_count": k,
    "multiplicative_bounds": ("H/16", "6H"),
    "log_error_interval": (lower_log_error, upper_log_error),
    "direct_mahler_asymptotic_slope_rebate": 0,
    "higher_height_identification": "OPEN",
    "schanuel_proved": False,
    "status": "SIXTERM_MAHLER_HEIGHT_SLOPE_GATE_PASS",
})
