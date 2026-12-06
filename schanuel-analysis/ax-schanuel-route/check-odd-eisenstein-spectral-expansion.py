"""Check the checkerboard Lipschitz expansion of the odd Eisenstein tower."""

from math import factorial

import mpmath as mp


mp.mp.dps = 60


def sigma_power(n: int, exponent: int) -> int:
    return sum(d**exponent for d in range(1, n + 1) if n % d == 0)


def direct(weight: int, nome_parameter: mp.mpf,
           cutoff: int = 151) -> mp.mpf:
    rho = mp.e ** (-nome_parameter)
    return mp.fsum(
        sigma_power(n, weight - 1) * rho**n
        for n in range(1, cutoff + 1, 2)
    ) / factorial(weight - 1)


def spectral(weight: int, nome_parameter: mp.mpf,
             m_cutoff: int = 151,
             ell_cutoff: int = 120) -> mp.mpc:
    total = mp.mpc(0)
    for m in range(1, m_cutoff + 1, 2):
        for ell in range(-ell_cutoff, ell_cutoff + 1):
            total += (nome_parameter * m + 2j * mp.pi * ell) ** (-weight)
        # Odd imaginary coordinates pair under ell -> -ell-1.
        for ell in range(-ell_cutoff - 1, ell_cutoff + 1):
            total -= (nome_parameter * m
                      + 1j * mp.pi * (2 * ell + 1)) ** (-weight)
    return total / 2


target_parameter = mp.mpf(
    "3.67616410326473287725539712653580410552459320791293204058293"
)
for nome_parameter in (mp.pi, target_parameter):
    for weight in (6, 8, 12, 18, 24, 30):
        lhs = direct(weight, nome_parameter)
        rhs = spectral(weight, nome_parameter)
        assert abs(mp.im(rhs)) < mp.mpf("1e-50")
        assert abs(lhs - mp.re(rhs)) < mp.mpf("1e-8")

print("odd Eisenstein moments equal their rectangular checkerboard spectrum")
