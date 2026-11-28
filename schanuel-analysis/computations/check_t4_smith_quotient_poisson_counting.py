"""Checks for the Smith-quotient Poisson counting audit."""

from cmath import exp, pi
from fractions import Fraction
from itertools import product
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-SMITH-QUOTIENT-POISSON-COUNTING-AUDIT.md"


def character_orthogonality():
    for q in range(2, 13):
        for x in range(-2 * q, 2 * q + 1):
            average = sum(exp(2j * pi * a * x / q) for a in range(q)) / q
            expected = 1 if x % q == 0 else 0
            assert abs(average - expected) < 1e-10


def interval_count(radius, q):
    points = range(-radius, radius + 1)
    ambient = len(points)
    kernel = sum(x % q == 0 for x in points)
    return ambient, kernel


def finite_box_quotient_identity():
    # Lambda=Z^d and Gamma={x_d=0 mod q}.  Direct counting agrees with
    # character orthogonality for every tested integral box.
    for d in range(1, 5):
        for q in range(2, 8):
            for radii in product(range(4), repeat=d):
                direct_ambient = 1
                direct_kernel = 1
                for i, radius in enumerate(radii):
                    if i == d - 1:
                        ambient, kernel = interval_count(radius, q)
                    else:
                        ambient = kernel = 2 * radius + 1
                    direct_ambient *= ambient
                    direct_kernel *= kernel

                points = product(*(range(-r, r + 1) for r in radii))
                char_kernel = 0j
                for x in points:
                    char_kernel += sum(
                        exp(2j * pi * a * x[-1] / q) for a in range(q)
                    ) / q
                assert direct_ambient >= direct_kernel
                assert abs(char_kernel.real - direct_kernel) < 1e-9
                assert abs(char_kernel.imag) < 1e-9


def thin_axis_countermodel():
    # With the last half-width below one, all integer points have x_d=0;
    # the other directions may contain arbitrarily many points.
    q = 11
    for wide_radius in (1, 10, 10_000):
        d = 5
        ambient = (2 * wide_radius + 1) ** (d - 1)
        kernel = ambient
        assert ambient == kernel

    # Escape begins exactly when the thin direction reaches one lattice step.
    for q in range(2, 9):
        ambient0, kernel0 = interval_count(0, q)
        ambient1, kernel1 = interval_count(1, q)
        assert ambient0 == kernel0 == 1
        assert ambient1 > kernel1


def active_scale_ledger():
    coefficient_log_radius = Fraction(1, 1)
    smith_log_modulus = Fraction(27, 20)
    real_grid = Fraction(33, 50)
    ambient_rank = Fraction(9, 5)
    short_codim = Fraction(17, 10)
    all_grid_reads = real_grid
    assert coefficient_log_radius < smith_log_modulus
    assert all_grid_reads < short_codim < ambient_rank
    assert smith_log_modulus - coefficient_log_radius == Fraction(7, 20)
    assert short_codim - all_grid_reads == Fraction(26, 25)
    waldschmidt_log_boxes = 2 * smith_log_modulus
    assert waldschmidt_log_boxes == Fraction(27, 10)
    assert waldschmidt_log_boxes - smith_log_modulus == Fraction(27, 20)
    all_level_full_index_upper = smith_log_modulus + 2 * real_grid
    assert all_level_full_index_upper == Fraction(267, 100)
    assert waldschmidt_log_boxes - all_level_full_index_upper == Fraction(3, 100)


def report_contract():
    text = REPORT.read_text(encoding="utf-8")
    required = [
        "POISSON_QUOTIENT_ESCAPE_IDENTITY:                 PROVED",
        "COMPACT_BUMP_FOURIER_ESCAPE_CRITERION:             PROVED",
        "DISCRETE_GAUSSIAN_TAIL_ESCAPE_CRITERION:           PROVED",
        "DAVENPORT_LIPSCHITZ_UNIFORM_ERROR_AT_ACTIVE_BODY:   NOT SUPPLIED",
        "ACTIVE_INDEX_ONLY_SHIFT_TIMES_WIDTH_LOWER_BOUND:   NONE",
        "QUOTIENT_AWARE_WALDSCHMIDT_PIGEONHOLE:             FAILS_BY_LOG_EXPONENT_3/100",
        "(q-1) fhat(0) > (q-1)E_0(f)+E_1(f)",
        "W_D>Tail_K(D)",
        "K_R intersects (Lambda\\Gamma) iff R_d>=1",
        "H_N/Q_N",
        "SmithFourierTransversality(N)",
        "SmithGaussianEscape(N)",
        "#X > B_box M_Gamma(C)",
        "u-2s1=3/100",
        "CURRENT_TOP_SMITH_POISSON_ESCAPE:                  OPEN",
        "SCHANUEL_PROVED:                                   FALSE",
    ]
    for marker in required:
        assert marker in text, marker


if __name__ == "__main__":
    character_orthogonality()
    finite_box_quotient_identity()
    thin_axis_countermodel()
    active_scale_ledger()
    report_contract()
    print("PASS: quotient Poisson criteria isolated; active thin-direction input is missing")
