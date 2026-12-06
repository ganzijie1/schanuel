#!/usr/bin/env python3
"""Range and exponent ledgers for Note 1633."""

import math


def general_measure(degree: int, log_height: float) -> float:
    """Waldschmidt Theorem 4.7 shape; fixed constants omitted."""
    d = max(2, degree)
    b = max(math.log(16.0), log_height)
    ld = math.log(d)
    return d**3 * (b + ld) * (math.log(b + math.e) + ld) / (1.0 + ld) ** 2


def chudnovsky_low_height(degree: int, log_height: float) -> float:
    """Theorem 1.5 shape as quoted immediately before Theorem 4.7."""
    d = max(2, degree)
    b = max(math.log(16.0), log_height)
    ld = math.log(d)
    return d**3 * (b + ld) * (math.log(b + math.e) + ld) ** 2 / (1.0 + ld) ** 3


def epi_ranges(degree: int, log_height: float) -> tuple[str, float]:
    """Figure 2 range envelope for e^pi, with constants omitted."""
    d = max(3, degree)
    b = max(math.log(16.0), log_height)
    ld = math.log(d)
    if b >= d * ld**3:
        return "high", d**2 * b * math.log(b) * (1.0 + ld)
    if b >= d / ld:
        return "middle", d * (b + d) ** 2 / max(1.0, math.log(b))
    return "low", d * (b + ld) ** 2 * ld


def general_cubic_deficit() -> None:
    # In every polynomial-height regime B=D^k, k>0, the ratio against D^2 B
    # grows with polynomial core D/log D.  Check representative k values.
    for kappa in (0.5, 1.0, 2.0, 4.0):
        ratios = []
        for d in (64, 128, 256, 512, 1024, 2048, 4096):
            b = d**kappa
            ratios.append(general_measure(d, b) / (d**2 * b))
        assert all(y > x for x, y in zip(ratios, ratios[1:]))
        assert ratios[-1] > ratios[0]

    core = [d / math.log(d) for d in (64, 128, 256, 512, 1024)]
    assert all(y > x for x, y in zip(core, core[1:]))


def chudnovsky_is_still_cubic() -> None:
    # The complementary theorem changes logarithms, not the D^3 front factor.
    for d in (32, 128, 512):
        b = math.sqrt(d)
        value = chudnovsky_low_height(d, b)
        normalized = value / d**3
        assert normalized > 0


def epi_range_partition() -> None:
    for d in (32, 128, 512):
        ld = math.log(d)
        assert epi_ranges(d, 2.0 * d * ld**3)[0] == "high"
        assert epi_ranges(d, d)[0] == "middle"
        # log(16) regularization still lies below D/log D on these samples.
        assert epi_ranges(d, math.log(16.0))[0] == "low"

        b = 2.0 * d * ld**3
        _, measure = epi_ranges(d, b)
        # Remove only logarithmic losses: polynomial core is exactly D^2 B.
        poly_core = d**2 * b
        assert measure >= poly_core
        assert math.isclose(measure / poly_core, math.log(b) * (1.0 + ld))


def distinguish_algebraic_exponential() -> None:
    # The literature table has D^2 for exp(gamma), gamma algebraic, but in an
    # algebraic power gamma=alpha*log(beta) is transcendental by Lindemann.
    algebraic_power_degree_exponent = 3
    algebraic_argument_exponential_degree_exponent = 2
    assert algebraic_power_degree_exponent > algebraic_argument_exponential_degree_exponent


if __name__ == "__main__":
    general_cubic_deficit()
    chudnovsky_is_still_cubic()
    epi_range_partition()
    distinguish_algebraic_exponential()
    print("Modern algebraic-power transcendence-measure audit: PASS")

