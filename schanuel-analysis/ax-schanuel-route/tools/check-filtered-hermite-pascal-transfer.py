#!/usr/bin/env python3
"""Fast exact finite audit of Note 1569's causal Hermite--Pascal transfer."""

from __future__ import annotations

from argparse import ArgumentParser
from importlib.util import module_from_spec, spec_from_file_location
from math import isqrt
from pathlib import Path

from flint import nmod_mat, nmod_poly


HERE = Path(__file__).resolve().parent


def load(name: str, filename: str):
    spec = spec_from_file_location(name, HERE / filename)
    module = module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


NF = load("full_nf_1569", "check-full-newton-difference-normal-form.py")
RIM = load("rim_1569", "check-high-rim-horizontal-morse-compression.py")


def primes_between(low: int, high: int) -> list[int]:
    sieve = bytearray(b"\x01") * high
    sieve[:2] = b"\x00\x00"
    for q in range(2, isqrt(high - 1) + 1):
        if sieve[q]:
            sieve[q * q:high:q] = b"\x00" * (((high - 1 - q * q) // q) + 1)
    return [q for q in range(low + 1, high) if sieve[q]]


def q_poly(target_D: int, s: int, p: int) -> nmod_poly:
    x = nmod_poly([0, 1], p)
    answer = nmod_poly([1], p)
    multiplicity = target_D - s + 1
    for k in range(s + 1):
        answer *= (x - k) ** multiplicity
    return answer


def newton_value(order: list[int], v: int, w: int, p: int) -> int:
    answer = 1
    for ell in range(v):
        answer = answer * (order[w] - order[ell]) % p
    return answer


def truncated_relations(target_D: int, last_layer: int, p: int):
    order = NF.central_order(target_D)
    qs = [q_poly(target_D, order[v], p) for v in range(last_layer + 1)]
    zero = nmod_poly([], p)
    relations = []
    for v in range(last_layer + 1):
        coefficients = {v: qs[v]}
        for w in range(v + 1, last_layer + 1):
            value = zero
            for u in range(v, w):
                value += coefficients[u] * newton_value(order, u, w, p)
            remainder = value % qs[w]
            denominator = newton_value(order, w, w, p)
            coefficients[w] = -remainder * pow(denominator, -1, p)
        relations.append([coefficients[w] for w in range(v, last_layer + 1)])
    return qs, relations


def fast_matrix(D: int, p: int):
    source_intervals = RIM.active_intervals(D)[2]
    target_intervals = RIM.active_intervals(D - 1)[2]
    source = [(q, v) for v, lo, hi in source_intervals for q in range(lo, hi + 1)]
    target = [(q, v) for v, lo, hi in target_intervals for q in range(lo, hi + 1)]
    target_index = {cell: i for i, cell in enumerate(target)}
    last_layer = max(v for _, v in target)
    qs, relations = truncated_relations(D - 1, last_layer, p)
    x = nmod_poly([0, 1], p)
    zero = nmod_poly([], p)
    columns = []
    for q, v in source:
        delta = (x + 1) ** q - x ** q
        layers = {}
        if v <= last_layer:
            layers[v] = delta
        coefficient = v if v % 2 == D % 2 else 0
        if coefficient and v - 1 <= last_layer:
            layers[v - 1] = delta * coefficient
        for w in range(last_layer + 1):
            quotient, remainder = divmod(layers.get(w, zero), qs[w])
            layers[w] = remainder
            if quotient:
                relation = relations[w]
                for u in range(w + 1, last_layer + 1):
                    layers[u] = layers.get(u, zero) - quotient * relation[u - w]
        column = [0] * len(target)
        for w, polynomial in layers.items():
            for k in range(len(polynomial)):
                row = target_index.get((k, w))
                if row is not None:
                    column[row] = int(polynomial[k])
        columns.append(column)
    matrix = nmod_mat([[columns[j][i] for j in range(len(columns))]
                       for i in range(len(target))], p)
    return source, target, matrix


def select(matrix: nmod_mat, rows: list[int], columns: list[int]) -> nmod_mat:
    return nmod_mat([[matrix[i, j] for j in columns] for i in rows], matrix.modulus())


def prefix_profile(D: int, p: int):
    source, target, matrix = fast_matrix(D, p)
    previous = 0
    increments = []
    for a in sorted(set(v for _, v in target)):
        rows = [i for i, (_, v) in enumerate(target) if v <= a]
        columns = [j for j, (_, v) in enumerate(source) if v <= a + 1]
        block = select(matrix, rows, columns)
        cokernel = len(rows) - block.rank()
        increments.append((a, cokernel - previous, cokernel))
        previous = cokernel
    return source, target, matrix, increments


def capacity_profile(D: int):
    """Prime-independent row/column lower bounds for causal cokernels."""
    source_lengths = {v: hi - lo + 1
                      for v, lo, hi in RIM.active_intervals(D)[2]}
    target_lengths = {v: hi - lo + 1
                      for v, lo, hi in RIM.active_intervals(D - 1)[2]}
    profile = []
    for a in sorted(target_lengths):
        rows = sum(length for v, length in target_lengths.items() if v <= a)
        columns = sum(length for v, length in source_lengths.items() if v <= a + 1)
        profile.append((a, rows, columns, max(0, rows - columns)))
    return profile


def capacity_stress(through_D: int):
    """Locate the first jump >16 forced by dimensions alone.

    This is not automatically a counterexample to the actual cokernel-increment
    bound: the preceding prefix can already have nonzero cokernel.
    """
    first = None
    record = (-1, None)
    for D in range(5, through_D + 1):
        previous = 0
        for a, rows, columns, deficit in capacity_profile(D):
            jump = deficit - previous
            candidate = (jump, (D, a, rows, columns, previous, deficit))
            record = max(record, candidate)
            if jump > 16 and first is None:
                first = candidate
            previous = deficit
    print("capacity stress through D=", through_D,
          "largest deficit jump=", record,
          "first jump >16=", first)
    if through_D >= 4838:
        assert first == (17, (4838, 35, 7122, 7105, 0, 17))
        assert capacity_profile(4838)[-2] == (34, 7105, 7105, 0)


def corrected_rank_defect_profile(D: int, p: int):
    """Return rho_a=min(rows,columns)-rank and its signed increments."""
    _, _, _, cokernels = prefix_profile(D, p)
    capacities = {a: (rows, columns, deficit)
                  for a, rows, columns, deficit in capacity_profile(D)}
    previous = 0
    answer = []
    for a, _, cokernel in cokernels:
        rows, columns, deficit = capacities[a]
        rho = cokernel - deficit
        assert rho >= 0
        answer.append((a, rho - previous, rho, cokernel, rows, columns, deficit))
        previous = rho
    return answer


def compare_slow(through_D: int):
    slow = load("slow_1569", "check-newton-morse-defect-dimension.py")
    for D in range(5, through_D + 1):
        _, cutoff = NF.cutoff(D)
        p = primes_between(D, cutoff)[0]
        source, target, fast = fast_matrix(D, p)
        old_source, old_target, old = slow.moving_matrix(D, p)
        assert source == old_source and target == old_target
        assert [[int(fast[i, j]) for j in range(fast.ncols())]
                for i in range(fast.nrows())] == old
    print("fast/slow matrices agree through D=", through_D)


def scan(through_D: int, all_primes: bool):
    print("D primes max-increment witness final-cokernel max-delta-rho")
    for D in range(5, through_D + 1):
        _, cutoff = NF.cutoff(D)
        primes = primes_between(D, cutoff)
        deficits = {a: deficit for a, _, _, deficit in capacity_profile(D)}
        if not all_primes and len(primes) > 3:
            primes = [primes[0], primes[len(primes) // 2], primes[-1]]
        best = (-1, None)
        largest_final = 0
        largest_delta_rho = -1
        for p in primes:
            _, _, _, profile = prefix_profile(D, p)
            candidate = max((increment, (p, a, cokernel))
                            for a, increment, cokernel in profile)
            best = max(best, candidate)
            largest_final = max(largest_final, profile[-1][2])
            previous_rho = 0
            for a, _, cokernel in profile:
                rho = cokernel - deficits[a]
                largest_delta_rho = max(largest_delta_rho, rho - previous_rho)
                previous_rho = rho
        print(D, len(primes), best[0], best[1], largest_final,
              largest_delta_rho)
        assert best[0] <= 16


def all_prime_anchor(D: int):
    _, cutoff = NF.cutoff(D)
    primes = primes_between(D, cutoff)
    distribution = {}
    best = (-1, None)
    for p in primes:
        _, _, _, profile = prefix_profile(D, p)
        value = max(increment for _, increment, _ in profile)
        distribution[value] = distribution.get(value, 0) + 1
        best = max(best, (value, (p, profile)))
    assert best[0] <= 16
    print("all-prime anchor:", D, len(primes), distribution, "best", best)


def main():
    parser = ArgumentParser()
    parser.add_argument("--through", type=int, default=40)
    parser.add_argument("--all-primes", action="store_true")
    parser.add_argument("--compare-slow", type=int, default=10)
    parser.add_argument("--anchor", type=int, default=50)
    parser.add_argument("--capacity-through", type=int, default=4838)
    args = parser.parse_args()
    capacity_stress(args.capacity_through)
    compare_slow(args.compare_slow)
    scan(args.through, args.all_primes)
    all_prime_anchor(args.anchor)


if __name__ == "__main__":
    main()
