"""Subleading diagnostics for the equilibrium multiplicity/Christoffel bridge."""

from __future__ import annotations

import argparse
from functools import lru_cache
from fractions import Fraction
from math import asin, comb, pi, sqrt
from pathlib import Path

import mpmath as mp
from scipy.integrate import quad
from scipy.optimize import brentq


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-CRITICAL-SUBLEADING-CAUCHY-BRIDGE-AUDIT.md"


def density(x: mp.mpf) -> mp.mpf:
    c = mp.mpf("0.5")
    d = mp.sqrt(1-c*c)
    u = 2*x-1
    if abs(u) >= d:
        return mp.mpf(1)
    return 2/mp.pi*mp.asin(c/mp.sqrt(1-u*u))


def cumulative(x: mp.mpf) -> mp.mpf:
    c = mp.mpf("0.5")
    d = mp.sqrt(1-c*c)
    a = (1-d)/2
    b = 1-a
    if x <= a:
        return x
    if x >= b:
        return c-(1-x)
    if x <= mp.mpf("0.5"):
        return a+mp.quad(density, [a, x])
    return c-(a+mp.quad(density, [a, 1-x]))


def density_float(x: float) -> float:
    d = sqrt(3)/2
    u = 2*x-1
    if abs(u) >= d:
        return 1.0
    return 2/pi*asin(0.5/sqrt(1-u*u))


def cumulative_float(x: float) -> float:
    a = (2-sqrt(3))/4
    if x <= a:
        return x
    if x >= 1-a:
        return x-0.5
    if x <= 0.5:
        return a+quad(density_float, a, x, epsabs=2e-13)[0]
    return 0.5-cumulative_float(1-x)


def inverse_cumulative(y: float) -> float:
    return brentq(lambda x: cumulative_float(x)-y, 0.0, 1.0,
                  xtol=2e-14, rtol=2e-14)


@lru_cache(maxsize=None)
def selected_sites(s: int, phase: Fraction = Fraction(1, 2)) -> tuple[int, ...]:
    mp.mp.dps = 70
    tau = phase.numerator/phase.denominator
    count = s//2
    quantiles = [inverse_cumulative((k+tau)/s) for k in range(count)]
    a = (2-sqrt(3))/4
    saturated = {j for j in range(s)
                 if j/(s-1) <= a or j/(s-1) >= 1-a}
    targets = [(s-1)*x for x in quantiles]
    states: dict[int, tuple[float, tuple[int, ...]]] = {0: (0.0, ())}
    for j in range(s):
        updated: dict[int, tuple[float, tuple[int, ...]]] = {}
        for chosen, (cost, sites) in states.items():
            if j not in saturated:
                updated[chosen] = min(updated.get(chosen, (float("inf"), ())),
                                      (cost, sites))
            if chosen < count:
                candidate = (cost+(j-targets[chosen])**2, sites+(j,))
                updated[chosen+1] = min(
                    updated.get(chosen+1, (float("inf"), ())), candidate)
        states = updated
    selected = list(states[count][1])
    assert saturated.issubset(selected), (s, phase, saturated, selected)
    return tuple(selected)


def multiplicities(s: int, phase: Fraction = Fraction(1, 2)) -> list[int]:
    selected = selected_sites(s, phase)
    mult = [0]*s
    for j in selected:
        mult[j] = s
    mult[-1] = s-1
    if s % 2:
        partial = min(
            (j for j in range(s) if j not in selected),
            key=lambda j: (abs(2*j-(s-1)), j),
        )
        mult[partial] = (s-1)//2
    assert sum(mult) == s*s//2-1
    return mult


def normalized_coefficients(mult: list[int], node: int, degree: int) -> list[Fraction]:
    coeff = [Fraction(1)]+[Fraction(0)]*degree
    for other, multiplicity in enumerate(mult):
        if other == node or multiplicity == 0:
            continue
        width = min(multiplicity, degree)
        factor = [Fraction(comb(multiplicity, k), (node-other)**k)
                  for k in range(width+1)]
        updated = [Fraction(0)]*(degree+1)
        for left in range(degree+1):
            if not coeff[left]:
                continue
            for right in range(min(width, degree-left)+1):
                updated[left+right] += coeff[left]*factor[right]
        coeff = updated
    return coeff


def log_integer(value: int) -> mp.mpf:
    assert value > 0
    return mp.log(value)


def log_fraction_abs(value: Fraction) -> mp.mpf:
    assert value
    return log_integer(abs(value.numerator))-log_integer(value.denominator)


def jet_residual(s: int, phase: Fraction = Fraction(1, 2)) -> tuple[mp.mpf, tuple[int, int], mp.mpf]:
    """Return log(rho), dominant noncorner jet, and max log ratio."""
    mp.mp.dps = 100
    mult = multiplicities(s, phase)
    endpoint = s-1
    log_corner = mp.loggamma(s)
    for node, multiplicity in enumerate(mult):
        if node != endpoint and multiplicity:
            log_corner += multiplicity*log_integer(endpoint-node)

    logs: list[tuple[mp.mpf, tuple[int, int]]] = []
    for node in range(s):
        local = mult[node]
        if local >= s:
            continue
        max_degree = s-1-local
        coefficients = normalized_coefficients(mult, node, max_degree)
        log_q = mp.mpf(0)
        for other, multiplicity in enumerate(mult):
            if other != node and multiplicity:
                log_q += multiplicity*log_integer(abs(node-other))
        for derivative in range(local, s):
            if (node, derivative) == (endpoint, s-1):
                continue
            coefficient = coefficients[derivative-local]
            if not coefficient:
                continue
            value = (mp.loggamma(derivative+1)+log_q
                     +log_fraction_abs(coefficient)-log_corner)
            logs.append((value, (node, derivative)))
    assert logs
    maximum, index = max(logs)
    log_rho = maximum+mp.log(mp.fsum(mp.exp(2*(value-maximum)) for value, _ in logs))/2
    return log_rho, index, maximum


def profile_diagnostics(max_s: int) -> None:
    gstar = mp.mpf(3)/4*mp.log(3)-mp.log(2)
    phases = (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4))
    for phase in phases:
        print(f"PHASE {phase}")
        for s in range(8, max_s+1):
            log_rho, index, maximum = jet_residual(s, phase)
            correction = -log_rho-gstar*s*s
            print(
                f"s={s:2d} minus_log_rho/s2={mp.nstr(-log_rho/(s*s), 14)} "
                f"corr={mp.nstr(correction, 12)} dominant={index} "
                f"l2_minus_linf={mp.nstr(log_rho-maximum, 8)}"
            )


def exact_structure_checks() -> None:
    for phase in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)):
        for s in (4, 5, 8, 9):
            mult = multiplicities(s, phase)
            assert sum(mult) == s*s//2-1
            assert mult[-1] == s-1
            log_rho, index, maximum = jet_residual(s, phase)
            assert log_rho >= maximum
            assert index != (s-1, s-1)


def subleading_numeric_checks() -> None:
    gstar = mp.mpf(3)/4*mp.log(3)-mp.log(2)
    christoffel = {
        12: mp.mpf("-2.3737926780475473"),
        16: mp.mpf("-1.2139580900363853"),
        20: mp.mpf("-1.2533352079774684"),
    }
    for phase in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)):
        for s, c_k in christoffel.items():
            log_rho, _, _ = jet_residual(s, phase)
            c_rho = -log_rho-gstar*s*s
            assert c_rho < 0
            assert c_k-c_rho > 0


def report_checks() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "EQUILIBRIUM_PROFILE_JET_RESIDUAL_EXACT_RATIONAL:     IMPLEMENTED",
        "CHRISTOFFEL_MINUS_GSTAR_S2_HIGH_PRECISION:           VERIFIED_TO_S20",
        "CORRECTED_QUANTIZATION_NUMERICS:                     VERIFIED_TO_S24",
        "CORRECTED_QUANTIZATION_ASYMPTOTICS:                  UNRESOLVED",
        "SUBLEADING_STRICT_CAUCHY_MARGIN:                     NOT_PROVED",
        "FULL_MINOR_BOUNDARY_FREE_ENERGY_EXPANSION:           OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--scan", action="store_true")
    parser.add_argument("--max-s", type=int, default=30)
    args = parser.parse_args()
    exact_structure_checks()
    subleading_numeric_checks()
    if args.scan:
        profile_diagnostics(args.max_s)
    report_checks()
    print("PASS: critical subleading bridge audit")


if __name__ == "__main__":
    main()
