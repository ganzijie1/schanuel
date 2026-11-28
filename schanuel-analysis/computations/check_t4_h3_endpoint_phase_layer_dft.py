"""Checks for the endpoint phase-layer finite Fourier reduction."""

from __future__ import annotations

from cmath import exp as cexp
from math import exp, pi
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-ENDPOINT-PHASE-LAYER-DFT-REDUCTION.md"


def check_dft_and_parseval() -> None:
    q = 7
    weights = [1.0, 0.7, 0.2, 0.1, 0.1, 0.2, 0.7]
    transform = [
        sum(weights[r] * cexp(2j * pi * d * r / q) for r in range(q))
        for d in range(q)
    ]
    recovered = [
        sum(transform[d] * cexp(-2j * pi * d * r / q) for d in range(q)) / q
        for r in range(q)
    ]
    assert max(abs(recovered[r] - weights[r]) for r in range(q)) < 1e-12
    lhs = sum(abs(value) ** 2 for value in transform)
    rhs = q * sum(value**2 for value in weights)
    assert abs(lhs - rhs) < 1e-11


def check_shifted_poisson_toy() -> None:
    # Lambda=q Z, delta=1, so alpha(m/q)=m/q on L=(1/q)Z.
    q = 5
    u = 0.83
    for d in range(q):
        primal = sum(
            exp(-pi * u * (q * n + d) ** 2)
            for n in range(-30, 31)
        )
        phased_dual = sum(
            exp(-pi * (m / q) ** 2 / u) * cexp(2j * pi * d * m / q)
            for m in range(-80, 81)
        ) / (q * u**0.5)
        assert abs(primal - phased_dual.real) < 1e-12
        assert abs(phased_dual.imag) < 1e-12


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "PHASE_LAYER_DFT_IDENTITY:                            PROVED",
        "PHASE_LAYER_FOURIER_INVERSION:                       PROVED",
        "MULTILEVEL_THETA_PARSEVAL:                           PROVED",
        "GRADE_ONE_MASS_FROM_PARSEVAL_ALONE:                  FALSE",
        "PRIMITIVE_GRADE_TRANSFER_INEQUALITY:                 OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    check_dft_and_parseval()
    check_shifted_poisson_toy()
    check_report_contract()
    print("T4_H3_ENDPOINT_PHASE_LAYER_DFT=PASS")
    print("PRIMITIVE_GRADE_TRANSFER_INEQUALITY=OPEN")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
