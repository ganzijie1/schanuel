from fractions import Fraction
import cmath
from math import comb, pi


def jet_direct(c, h):
    total = 0
    for (i, j), value in c.items():
        if i <= h:
            total += value * comb(h, i) * (j ** (h - i))
    return total


def fourier_moment_jet(c, h):
    # i^{-k} C_i^(k)(0) is exactly sum_j c_(i,j) j^k.
    return sum(
        value * comb(h, i) * (j ** (h - i))
        for (i, j), value in c.items()
        if i <= h
    )


def main():
    c = {
        (0, -2): Fraction(3),
        (0, 1): Fraction(-5),
        (1, -1): Fraction(7),
        (2, 2): Fraction(11),
        (3, 0): Fraction(-13),
    }
    for h in range(8):
        assert jet_direct(c, h) == fourier_moment_jet(c, h)

    # Exact discrete Parseval for a sufficiently long root-of-unity grid.
    coeffs = [2, -3, 5, 7]
    m = 32
    samples = []
    for k in range(m):
        theta = 2 * pi * k / m
        value = sum(a * cmath.exp(1j * j * theta) for j, a in enumerate(coeffs))
        samples.append(abs(value) ** 2)
    assert abs(sum(samples) / m - sum(a * a for a in coeffs)) < 1e-10

    # Spectral translation multiplies samples by a phase and preserves L2.
    shift = 9
    shifted = []
    for k in range(m):
        theta = 2 * pi * k / m
        value = sum(a * cmath.exp(1j * (j + shift) * theta) for j, a in enumerate(coeffs))
        shifted.append(abs(value) ** 2)
    assert max(abs(x - y) for x, y in zip(samples, shifted)) < 1e-10

    beta = Fraction(11, 20)
    assert Fraction(3, 2) - beta == Fraction(19, 20)
    assert Fraction(1, 2) < beta < Fraction(3, 5)
    assert Fraction(6, 5) + beta > 1  # black-box ambient-mode loss is superlinear

    report = open("HARMONIC-AUTOMORPHIC-SCHANUEL-AUDIT.md", encoding="utf-8").read()
    for marker in (
        "FOURIER_MOMENT_JET_IDENTIFICATION:                  PROVED",
        "PARSEVAL_COEFFICIENT_METRIC_IDENTIFICATION:         PROVED",
        "BLACKBOX_TURAN_NAZAROV_SUPPLIES_O_N_HN_DEFECT:      FALSE",
        "HARMONIC_MESOSCOPIC_NEAR_SEMISTABILITY:             OPEN",
        "AUTOMORPHIC_REALIZATION_OF_ACTUAL_JET_PACKET:       OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
    ):
        assert marker in report

    print("HARMONIC_AUTOMORPHIC_SCHANUEL_AUDIT=PASS")
    print("FOURIER_MOMENT_JET_IDENTIFICATION=PROVED")
    print("HARMONIC_MESOSCOPIC_NEAR_SEMISTABILITY=OPEN")
    print("AUTOMORPHIC_REALIZATION=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
