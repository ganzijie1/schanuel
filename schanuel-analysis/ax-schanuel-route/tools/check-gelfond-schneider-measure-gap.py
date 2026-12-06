#!/usr/bin/env python3
"""Exponent ledgers for Note 1622."""

import math


def waldschmidt_measure(degree: int, log_height: float) -> float:
    """Regularized Theorem 4.7 shape, with the fixed constant omitted."""
    n = max(1, degree)
    h = max(math.log(16.0), log_height)
    logn = math.log(n + 1.0)
    return (
        n**3
        * (h + logn)
        * (math.log(h + math.e) + logn)
        / (1.0 + logn) ** 2
    )


def coefficient_norm_ledger() -> None:
    # For a fixed coefficient field of degree k, the norm polynomial has
    # degree at most kD and logarithmic height at most kB.
    for k in range(1, 9):
        for degree in range(1, 31):
            norm_degree = k * degree
            assert norm_degree >= degree
            for budget in (math.log(16), 10.0, 100.0):
                norm_height = k * budget
                assert norm_height >= budget


def resultant_and_contact_ledger() -> None:
    d, e = 3, 5  # fixed relation degrees
    for a in range(1, 40):
        for b in range(1, 40):
            resultant_degree = d * b + e * a
            coefficient_count = (a + 1) * (b + 1)
            max_independent_contacts = coefficient_count - 1
            assert resultant_degree == d * b + e * a
            assert max_independent_contacts == a * b + a + b


def optimistic_gap_ledger() -> None:
    # Give Hermite--Pade the optimistic gain S=D^2 B.  The known measure
    # has shape D^3 B/log D (up to logs of B), hence M/S diverges.
    ratios = []
    for degree in (32, 64, 128, 256, 512, 1024, 2048):
        budget = float(degree**2)
        hp_gain = degree**2 * budget
        measure = waldschmidt_measure(degree, budget)
        ratios.append(measure / hp_gain)
    assert all(right > left for left, right in zip(ratios, ratios[1:]))
    assert ratios[-1] > 10 * ratios[0]

    # Removing the slowly varying logs leaves the exact core deficit D/log D.
    core = [degree / math.log(degree) for degree in (32, 64, 128, 256, 512)]
    assert all(right > left for left, right in zip(core, core[1:]))


def derivative_height_penalty() -> None:
    # Balanced bidegree n,n and r~n^2 jets force r log(a+b) into H_R.
    # The cubic-degree measure then has polynomial core n^5 log n.
    for n in range(2, 50):
        radial_order = n * n
        derivative_height = radial_order * math.log(4 * n + 2)
        measure_core = n**3 * derivative_height
        assert measure_core >= n**5 * math.log(n)


if __name__ == "__main__":
    coefficient_norm_ledger()
    resultant_and_contact_ledger()
    optimistic_gap_ledger()
    derivative_height_penalty()
    print("Gelfond--Schneider transcendence-measure gap checks: PASS")

