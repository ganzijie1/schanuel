#!/usr/bin/env python3
"""Exact audit of the corrected causal rank-defect potential rho."""

from __future__ import annotations

from argparse import ArgumentParser
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path


HERE = Path(__file__).resolve().parent


def load(name: str, filename: str):
    spec = spec_from_file_location(name, HERE / filename)
    module = module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


FAST = load("filtered_transfer_1577", "check-filtered-hermite-pascal-transfer.py")


def exact_profile(D: int, p: int):
    """Return exact (a,mu,dimW,delta-rho,rho,cokernel) records."""
    source, target, matrix = FAST.fast_matrix(D, p)
    previous_rank = previous_min = previous_rho = 0
    previous_rows = previous_surplus = 0
    answer = []
    for a in sorted(set(v for _, v in target)):
        rows = [i for i, (_, v) in enumerate(target) if v <= a]
        columns = [j for j, (_, v) in enumerate(source) if v <= a + 1]
        rank = FAST.select(matrix, rows, columns).rank()
        smaller = min(len(rows), len(columns))
        mu = smaller - previous_min
        target_layer = len(rows) - previous_rows
        surplus = len(columns) - len(rows)
        assert mu == (target_layer + min(0, surplus)
                      - min(0, previous_surplus))
        dim_w = rank - previous_rank
        rho = smaller - rank
        cokernel = len(rows) - rank
        delta_rho = rho - previous_rho
        assert delta_rho == mu - dim_w
        assert rho == cokernel - max(0, len(rows) - len(columns))
        answer.append((a, mu, dim_w, delta_rho, rho, cokernel))
        previous_rank, previous_min, previous_rho = rank, smaller, rho
        previous_rows, previous_surplus = len(rows), surplus
    return answer


def scan(through_D: int, primes_per_degree: int):
    one = (-10**9, None)
    paired = (-10**9, None)
    parity = {0: (-10**9, None), 1: (-10**9, None)}
    for D in range(5, through_D + 1):
        _, cutoff = FAST.NF.cutoff(D)
        primes = FAST.primes_between(D, cutoff)
        if len(primes) > primes_per_degree:
            if primes_per_degree == 1:
                primes = primes[:1]
            else:
                indices = [round(j * (len(primes) - 1) / (primes_per_degree - 1))
                           for j in range(primes_per_degree)]
                primes = [primes[j] for j in indices]
        for p in primes:
            profile = exact_profile(D, p)
            for i, (a, mu, dim_w, delta, rho, cokernel) in enumerate(profile):
                witness = (D, p, a, mu, dim_w, rho, cokernel)
                one = max(one, (delta, witness))
                parity[a % 2] = max(parity[a % 2], (delta, witness))
                old_two = profile[i - 2][4] if i >= 2 else 0
                paired = max(paired, (rho - old_two, witness))
    print("largest one-step delta-rho:", one)
    print("largest by target-layer parity:", parity)
    print("largest same-parity two-step growth:", paired)
    assert one[0] <= 16 and paired[0] <= 16


def capacity_audit(through_D: int):
    """Audit the prime-independent smaller-side capacity increments."""
    largest_forced = (-10**9, None)
    for D in range(5, through_D + 1):
        old_rows = old_columns = 0
        for a, rows, columns, _ in FAST.capacity_profile(D):
            target_layer = rows - old_rows
            mu = min(rows, columns) - min(old_rows, old_columns)
            largest_forced = max(
                largest_forced,
                (mu - target_layer,
                 (D, a, rows, columns, target_layer, mu)),
            )
            old_rows, old_columns = rows, columns
    print("largest capacity-forced delta-rho through D=", through_D,
          largest_forced)
    assert largest_forced[0] <= 0


def compensation_table():
    print("D p a bare-jump old-c actual-delta-c delta-rho")
    for D in (8, 14, 16, 48):
        _, cutoff = FAST.NF.cutoff(D)
        p = FAST.primes_between(D, cutoff)[0]
        cokernel_profile = FAST.prefix_profile(D, p)[3]
        capacity = FAST.capacity_profile(D)
        a, increment, _ = cokernel_profile[-1]
        old_c = cokernel_profile[-2][2]
        bare_jump = capacity[-1][3] - capacity[-2][3]
        delta_rho = exact_profile(D, p)[-1][3]
        print(D, p, a, bare_jump, old_c, increment, delta_rho)


def main():
    parser = ArgumentParser()
    parser.add_argument("--through", type=int, default=60)
    parser.add_argument("--primes-per-degree", type=int, default=3)
    parser.add_argument("--capacity-through", type=int, default=5000)
    args = parser.parse_args()
    capacity_audit(args.capacity_through)
    compensation_table()
    scan(args.through, args.primes_per_degree)


if __name__ == "__main__":
    main()
