"""Audit the root-of-unity dilogarithm redistribution family."""

from __future__ import annotations

import argparse
import math

import mpmath as mp


mp.mp.dps = 60


def root_sum(m: int, n: int) -> int:
    return m - 1 if n % m == 0 else -1


def scaled_coefficient_numerator(m: int, n: int) -> mp.mpf:
    """Return A_m(n), where [x^n]H_m=A_m(n)/n^2."""
    s = root_sum(m, n)
    return (
        1
        + mp.mpf(3) ** n
        - 8 * mp.mpf(2) ** n
        - mp.mpf(3 * m) / (m - 1) * mp.mpf(4) ** n * s
    ) / 2


def lambda_01(z: complex) -> mp.mpf:
    """Curvature -4 hyperbolic density on C minus {0,1} (Agard)."""
    z = mp.mpc(z)
    product = mp.ellipk(z) * mp.ellipk(1 - mp.conj(z))
    return mp.pi / (8 * abs(z * (1 - z)) * mp.re(product))


def two_puncture_radius(a: complex, b: complex) -> mp.mpf:
    """Universal-cover conformal radius of C minus {a,b} at zero."""
    a, b = mp.mpc(a), mp.mpc(b)
    z = -a / (b - a)
    return abs(b - a) / lambda_01(z)


def chosen_root_pair(m: int) -> tuple[mp.mpc, mp.mpc, mp.mpf]:
    k = 1
    j = 1 + m // 2
    a = mp.e ** (-2j * mp.pi * k / m) / 4
    b = mp.e ** (-2j * mp.pi * j / m) / 4
    theta = 2 * mp.pi * (j - k) / m
    if theta > mp.pi:
        theta = 2 * mp.pi - theta
    return a, b, theta


def congruence_residue(m: int, p: int) -> int:
    """Compute 2(m-1)A_m(p) modulo p without huge integers."""
    s = root_sum(m, p)
    return (
        (m - 1) * (1 + pow(3, p, p) - 8 * pow(2, p, p))
        - 3 * m * pow(4, p, p) * s
    ) % p


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-m", type=int, default=20)
    args = parser.parse_args()

    c_h = mp.gamma(mp.mpf(1) / 4) ** 4 / (4 * mp.pi**2)
    uniform = (c_h + mp.log(2)) / 2
    tau = mp.mpf(13) / 9

    print("C_H:", mp.nstr(c_h, 16))
    print("uniform Hempel bound:", mp.nstr(uniform, 16))
    print("log(bound)-tau:", mp.nstr(mp.log(uniform) - tau, 16))
    print("m  theta/pi  exact pair radius  log(radius)-tau")
    for m in range(3, args.max_m + 1):
        a, b, theta = chosen_root_pair(m)
        radius = two_puncture_radius(a, b)
        print(
            f"{m:2d} {float(theta/mp.pi):9.6f} "
            f"{float(radius):18.12f} {float(mp.log(radius)-tau):17.12f}"
        )

    # A few exact modular checks of the prime denominator obstruction.
    for m in range(2, min(args.max_m, 12) + 1):
        for p in (101, 103, 107, 109):
            if math.gcd(p, 6 * m * (m - 1)) != 1:
                continue
            lhs = congruence_residue(m, p)
            # 2(m-1)A_m(p) = 12 (mod p).
            assert lhs == 12 % p, (m, p, lhs)

    # The formula reduces to the previous m=2 integer numerator.
    for n in range(1, 20):
        old = (1 + 3**n - 8 * 2**n - 6 * (-4) ** n) // 2
        assert scaled_coefficient_numerator(2, n) == old

    print("coefficient and prime-congruence checks: OK")


if __name__ == "__main__":
    main()
