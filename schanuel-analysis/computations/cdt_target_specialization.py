"""Audit the direct CDT logarithm-product specialization (a,b)=(3,2)."""

from __future__ import annotations

import mpmath as mp


mp.mp.dps = 80


def hauptmodul(q: mp.mpf) -> mp.mpf:
    product = mp.mpf(1)
    for n in range(1, 10000):
        term = q**n
        if term < mp.mpf("1e-75"):
            break
        product *= (1 + term) ** 24
    return -256 * q * product


def symmetrized_singularities(a: int, b: int) -> list[tuple[mp.mpf, mp.mpf]]:
    result = []
    for sign_a in (-1, 1):
        for sign_b in (-1, 1):
            x = (a + sign_a * mp.sqrt(a * a - 1)) * (
                b + sign_b * mp.sqrt(b * b - 1)
            )
            result.append((x, x * x / (x - 1)))
    return result


def main() -> None:
    singularities = symmetrized_singularities(3, 2)
    for index, (x, y) in enumerate(singularities):
        print(index, "x=", mp.nstr(x, 30), "y=", mp.nstr(y, 30))

    y_one = singularities[1][1]
    q_one = mp.findroot(
        lambda q: hauptmodul(q) - y_one,
        (mp.mpf("0.003"), mp.mpf("0.006")),
    )
    radius = 2 * q_one * mp.log(1 / q_one) * (1 - q_one * q_one)
    tau = mp.mpf(1032659) / 242760
    elementary_upper = 2 * mp.mpf("1.14") * mp.log(256 / mp.mpf("1.14"))
    print("q1=", mp.nstr(q_one, 50))
    print("punctured-disc radius=", mp.nstr(radius, 50))
    print("256*radius=", mp.nstr(256 * radius, 50))
    print("log(256*radius)=", mp.nstr(mp.log(256 * radius), 50))
    print("elementary derivative upper=", mp.nstr(elementary_upper, 50))
    print("tau=", mp.nstr(tau, 50))
    print("precise log gap=", mp.nstr(mp.log(256 * radius) - tau, 50))


if __name__ == "__main__":
    main()
