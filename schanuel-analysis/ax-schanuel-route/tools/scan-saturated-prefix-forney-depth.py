#!/usr/bin/env python3
"""Arithmetic top-depth scan for Spencer p-saturated compatible prefixes.

For every D<p<T_D, build the matrix modulo p^2, divide precisely the rows
with p*r<T_D, reduce modulo p, and recover the minimum Forney degree of
every prefix from its high-Ferrers tail ranks.
"""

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


BOCK = load("first_bockstein_forney_depth", "check-periodic-hermite-first-bockstein-rank.py")
AN = BOCK.analyzer


def select_rows(matrix, R: int):
    return type(matrix)(
        [[int(matrix[i, j]) for j in range(matrix.ncols())] for i in range(R)],
        matrix.modulus(),
    )


def select_columns(matrix, selected):
    return type(matrix)(
        [[int(matrix[i, j]) for j in selected] for i in range(matrix.nrows())],
        matrix.modulus(),
    )


def parameters(D: int):
    h = BOCK.ceil_two_thirds(D) + 1
    tau = AN.tau(D)
    T = tau - h
    R = AN.target_rank(D, h)
    return tau, h, T, R


def generic_depth(D: int, R: int):
    return next(s for s in range(AN.tau(D) + 1) if AN.capacity(D, s) >= R)


def depths_from_saturated(D: int, p: int):
    tau, h, T, Rmax = parameters(D)
    high, matrix, forced = BOCK.saturated_matrix(D, h, p)
    assert matrix.nrows() == Rmax
    answer = [None] * (Rmax + 1)
    for s in range(h + 1):
        selected = [j for j, (q, v) in enumerate(high) if q + v >= tau - s]
        tail = select_columns(matrix, selected)
        for R in range(1, Rmax + 1):
            if answer[R] is None and select_rows(tail, R).rank() == R:
                answer[R] = s
    assert all(answer[R] is not None for R in range(1, Rmax + 1)), (D, p, answer)
    depths = tuple(answer[1:])
    minimum_degrees = tuple(tau - value for value in depths)
    return {
        "p": p,
        "forced": sum(forced),
        "depths": depths,
        "minimum_degrees": minimum_degrees,
        "target_minimum": minimum_degrees[-1],
        "target_slack": minimum_degrees[-1] - T,
    }


def scan_degree(D: int, prime_limit: int | None = None):
    tau, h, T, R = parameters(D)
    if R <= 0:
        return None
    high = T if prime_limit is None else min(T, prime_limit + 1)
    primes = BOCK.primes_between(D, high)
    records = [depths_from_saturated(D, p) for p in primes]
    generic = tuple(generic_depth(D, r) for r in range(1, R + 1))
    for record in records:
        assert record["target_minimum"] >= T
    worst = min((record["target_slack"] for record in records), default=None)
    worst_primes = [record["p"] for record in records if record["target_slack"] == worst]
    maximum_delay = max(
        (a - g for record in records for a, g in zip(record["depths"], generic)),
        default=0,
    )
    print(
        f"D={D} tau={tau} h={h} T={T} R={R} primes={len(primes)} "
        f"generic={generic} worst_slack={worst} worst_primes={worst_primes} "
        f"max_delay={maximum_delay}",
        flush=True,
    )
    print(
        "  arithmetic="
        + " ".join(
            f"p{r['p']}:f{r['forced']}:a{r['depths']}:m{r['target_minimum']}:s{r['target_slack']}"
            for r in records
        ),
        flush=True,
    )
    return {
        "D": D,
        "tau": tau,
        "h": h,
        "T": T,
        "R": R,
        "generic": generic,
        "records": records,
        "worst_slack": worst,
        "worst_primes": worst_primes,
        "maximum_delay": maximum_delay,
    }


def main():
    parser = ArgumentParser()
    parser.add_argument("--start", type=int, default=5)
    parser.add_argument("--through", type=int, default=24)
    parser.add_argument("--prime-limit", type=int)
    args = parser.parse_args()
    output = []
    for D in range(args.start, args.through + 1):
        item = scan_degree(D, args.prime_limit)
        if item is not None:
            output.append(item)
    exhausted = [(item["D"], item["worst_primes"]) for item in output if item["worst_slack"] == 0]
    max_delay = max((item["maximum_delay"] for item in output), default=0)
    print(f"EXHAUSTED_SLACK={exhausted}", flush=True)
    print(f"GLOBAL_MAX_DELAY={max_delay}", flush=True)


if __name__ == "__main__":
    main()
