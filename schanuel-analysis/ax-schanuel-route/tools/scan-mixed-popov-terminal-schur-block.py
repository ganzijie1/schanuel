#!/usr/bin/env python3
"""Measure the prime-dependent terminal block in shifted Newton row-Popov form.

For fixed D, the terminal-block dimension is R minus the longest common prefix
of the reduced leading-position sequences over every prime D < p < T.  This
is an exact finite-field scan.  It does not assert an all-D bound.
"""

from __future__ import annotations

from argparse import ArgumentParser
from importlib.util import module_from_spec, spec_from_file_location
import json
from multiprocessing import Pool
from pathlib import Path


HERE = Path(__file__).resolve().parent
SPEC = spec_from_file_location(
    "terminal_schur_mixed_popov",
    HERE / "check-mixed-frobenius-krylov-popov.py",
)
MIXED = module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MIXED)

FROB_SPEC = spec_from_file_location(
    "terminal_schur_frobenius",
    HERE / "check-frobenius-powers-after-full-newton-reduction.py",
)
FROB = module_from_spec(FROB_SPEC)
assert FROB_SPEC.loader is not None
FROB_SPEC.loader.exec_module(FROB)


def longest_common_prefix(sequences: list[tuple[tuple[int, int], ...]]) -> int:
    assert sequences
    length = min(map(len, sequences))
    for i in range(length):
        if len({sequence[i] for sequence in sequences}) != 1:
            return i
    return length


def exact_high_matrix(D: int, h: int):
    """Build the characteristic-zero matrix once, then specialize at all p."""
    return MIXED.BOCK.analyzer.top_matrix(D, h, None)


def specialized_newton_rows(D: int, T: int, p: int, labels, exact_matrix):
    modulus = p * p
    ordinary_rows = []
    for row_index in range(exact_matrix.nrows()):
        r = row_index + 1
        divide = p * r < T
        row = []
        for column in range(exact_matrix.ncols()):
            value = exact_matrix[row_index, column]
            numerator = int(value.numerator)
            denominator = int(value.denominator)
            residue = (
                (numerator % modulus)
                * pow(denominator % modulus, -1, modulus)
            ) % modulus
            if divide:
                assert residue % p == 0, (D, p, r, labels[column], residue)
                residue //= p
            row.append(residue % p)
        ordinary_rows.append(row)

    index = {label: i for i, label in enumerate(labels)}
    rows = [[0] * len(labels) for _ in ordinary_rows]
    for column, (q, v) in enumerate(labels):
        for w, coefficient in enumerate(MIXED.NEWTON.ordinary_power_in_newton(D, 0, v)):
            target = (q, w)
            if coefficient and target in index:
                target_column = index[target]
                for row_index, ordinary in enumerate(ordinary_rows):
                    rows[row_index][target_column] = (
                        rows[row_index][target_column]
                        + ordinary[column] * int(coefficient)
                    ) % p
    return rows


def reduce_newton_layers(D: int, p: int, layers, relations):
    """Reduce arbitrary Newton-layer polynomials by the monic triangular basis."""
    layers = {v: polynomial[:] for v, polynomial in layers.items()}
    for v in range(D + 1):
        relation = relations[v]
        quotient, remainder = FROB.divmod_monic(layers.get(v, [0]), relation[0], p)
        layers[v] = remainder
        if any(quotient):
            for w in range(v + 1, D + 1):
                layers[w] = FROB.add(
                    layers.get(w, [0]),
                    FROB.mul(quotient, relation[w - v], p),
                    p,
                    -1,
                )
    return {v: polynomial for v, polynomial in layers.items() if any(polynomial)}


def first_fermat_quotient_layers(D: int, p: int):
    """Compute C_p=(U_1+K^p-K)/p mod p in the complete quotient.

    Only U_1 is reconstructed over Z/p^2.  This replaces reconstruction of
    all R compatible rows; the remaining mixed rows are Krylov/Frobenius
    powers of C_p and Q_p.
    """
    modulus = p * p
    full_h = MIXED.BOCK.analyzer.tau(D)
    labels, first = MIXED.BOCK.analyzer.top_matrix(
        D, full_h, modulus, row_limit=1
    )
    index = {label: j for j, label in enumerate(labels)}
    ordinary = [[0] * MIXED.BOCK.analyzer.lengths(D)[v] for v in range(D + 1)]
    for (q, v), j in index.items():
        value = int(first[0, j])
        if (q, v) == (p, 0):
            value += 1
        if (q, v) == (1, 0):
            value -= 1
        value %= modulus
        assert value % p == 0, (D, p, q, v, value)
        ordinary[v][q] = (value // p) % p

    layers = {}
    for v, polynomial in enumerate(ordinary):
        if not any(polynomial):
            continue
        for w, coefficient in enumerate(MIXED.NEWTON.ordinary_power_in_newton(D, 0, v)):
            coefficient = int(coefficient) % p
            if not coefficient:
                continue
            layers[w] = FROB.add(layers.get(w, [0]), polynomial, p, coefficient)
    return layers


def fast_mixed_newton_rows(D: int, T: int, p: int, labels):
    """Construct the saturated mixed family from one p^2 Fermat quotient."""
    R = MIXED.BOCK.analyzer.target_rank(
        D, MIXED.BOCK.ceil_two_thirds(D) + 1
    )
    relations = FROB.groebner_relations(D, p)
    C_layers = first_fermat_quotient_layers(D, p)
    label_index = {label: j for j, label in enumerate(labels)}
    rows = []
    for r in range(1, R + 1):
        if p * r < T:
            power = FROB.frobenius_power(p, r - 1)
            initial = {
                v: FROB.mul(polynomial, power, p)
                for v, polynomial in C_layers.items()
            }
            layers = reduce_newton_layers(D, p, initial, relations)
        else:
            layers = FROB.normal_layers(D, p, r, relations)
        row = [0] * len(labels)
        for v, polynomial in layers.items():
            for q, value in enumerate(polynomial):
                j = label_index.get((q, v))
                if j is not None:
                    row[j] = value % p
        rows.append(row)
    return rows


def direct_profile(task):
    D, p = task
    labels, rows, _ = MIXED.newton_high_rows(D, p)
    leading, _, _ = MIXED.shifted_popov(labels, rows, p)
    return p, tuple(leading)


def krylov_profile(task):
    D, T, p, labels = task
    rows = fast_mixed_newton_rows(D, T, p, labels)
    leading, _, _ = MIXED.shifted_popov(labels, rows, p)
    return p, tuple(leading)


def cached_profiles(D: int, primes, method: str, jobs: int, labels, T: int, cache_dir):
    cache_path = None
    profiles = {}
    if cache_dir is not None:
        cache_path = Path(cache_dir) / f"mixed-popov-D{D}-{method}.jsonl"
        cache_path.parent.mkdir(parents=True, exist_ok=True)
        if cache_path.exists():
            for line in cache_path.read_text(encoding="utf-8").splitlines():
                record = json.loads(line)
                profiles[int(record["p"])] = tuple(map(tuple, record["leading"]))

    missing = [p for p in primes if p not in profiles]
    worker = direct_profile if method == "direct" else krylov_profile
    tasks = (
        [(D, p) for p in missing]
        if method == "direct"
        else [(D, T, p, labels) for p in missing]
    )
    if jobs == 1:
        stream = map(worker, tasks)
        pool = None
    else:
        pool = Pool(processes=jobs)
        stream = pool.imap_unordered(worker, tasks, chunksize=1)
    try:
        for completed, (p, leading) in enumerate(stream, start=1):
            profiles[p] = leading
            if cache_path is not None:
                with cache_path.open("a", encoding="utf-8") as handle:
                    handle.write(json.dumps({"p": p, "leading": leading}) + "\n")
                    handle.flush()
            print(
                f"  progress D={D}: {len(primes) - len(missing) + completed}/{len(primes)} primes",
                flush=True,
            )
    finally:
        if pool is not None:
            pool.close()
            pool.join()
    return [(p, profiles[p]) for p in primes]


def scan_degree(
    D: int, method: str = "direct", jobs: int = 1, cache_dir=None
):
    h = MIXED.BOCK.ceil_two_thirds(D) + 1
    T = MIXED.BOCK.analyzer.tau(D) - h
    primes = MIXED.BOCK.primes_between(D, T)
    if method == "exact":
        labels, exact_matrix = exact_high_matrix(D, h)
    else:
        labels = [
            (q, v)
            for v, width in enumerate(MIXED.BOCK.analyzer.lengths(D))
            for q in range(max(0, T - v), width)
        ]
        exact_matrix = None
    patterns: dict[tuple[tuple[int, int], ...], list[int]] = {}
    if method == "exact":
        profiles = []
        for p in primes:
            rows = specialized_newton_rows(D, T, p, labels, exact_matrix)
            leading, _, _ = MIXED.shifted_popov(labels, rows, p)
            profiles.append((p, tuple(leading)))
    else:
        profiles = cached_profiles(
            D, primes, method, jobs, labels, T, cache_dir
        )
    for p, leading in profiles:
        patterns.setdefault(leading, []).append(p)
    if not patterns:
        return None
    sequences = list(patterns)
    R = len(sequences[0])
    assert all(len(sequence) == R for sequence in sequences)
    stable_prefix = longest_common_prefix(sequences)
    active_layers = len({v for _, v in labels})
    return {
        "D": D,
        "h": h,
        "T": T,
        "R": R,
        "prime_count": len(primes),
        "pattern_count": len(patterns),
        "stable_prefix": stable_prefix,
        "unstable_suffix": R - stable_prefix,
        "active_layers": active_layers,
        "patterns": patterns,
    }


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--min-D", type=int, default=5)
    parser.add_argument("--max-D", type=int, default=30)
    parser.add_argument(
        "--method", choices=("direct", "krylov", "exact"), default="direct"
    )
    parser.add_argument("--jobs", type=int, default=1)
    parser.add_argument(
        "--cache-dir",
        help="append one JSONL record per completed prime and resume from it",
    )
    parser.add_argument(
        "--show-patterns",
        action="store_true",
        help="print each leading-position pattern and the primes realizing it",
    )
    args = parser.parse_args()

    records = []
    print("D h T R #p #patterns active-layers stable-prefix unstable-suffix b/L layer-slack")
    for D in range(args.min_D, args.max_D + 1):
        record = scan_degree(D, args.method, args.jobs, args.cache_dir)
        if record is None:
            continue
        records.append(record)
        print(
            record["D"],
            record["h"],
            record["T"],
            record["R"],
            record["prime_count"],
            record["pattern_count"],
            record["active_layers"],
            record["stable_prefix"],
            record["unstable_suffix"],
            f'{record["unstable_suffix"] / record["active_layers"]:.3f}',
            record["active_layers"] - record["unstable_suffix"],
            flush=True,
        )
        if args.show_patterns:
            for pattern, primes in record["patterns"].items():
                print(f"  {pattern}: {primes}", flush=True)

    maximum = max(record["unstable_suffix"] for record in records)
    witnesses = [
        record["D"] for record in records if record["unstable_suffix"] == maximum
    ]
    assert all(record["stable_prefix"] + record["unstable_suffix"] == record["R"] for record in records)
    assert all(record["unstable_suffix"] <= record["active_layers"] for record in records)
    print(f"maximum unstable suffix = {maximum}; witness D = {witnesses}")
    print("PASS: every scanned unstable suffix fits inside the active Newton-layer count")


if __name__ == "__main__":
    main()
