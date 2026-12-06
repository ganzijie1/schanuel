#!/usr/bin/env python3
"""CRT/reconstruct an exact-Q separator for the proposed s=5 FTS vector.

The checkpoint is resumable.  No finite CRT candidate is accepted: success
requires streaming verification against every original rational row.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
from fractions import Fraction
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path

import sympy as sp
from flint import nmod_mat

HERE = Path(__file__).resolve().parent
DEFAULT_CHECKPOINT = HERE.parent / "artifacts" / "s5-fts-separator-crt.json"


def load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE/filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


G = load("check-general-stable-boundary-symbol.py", "s5_sep_general")
C = load("check-base-fts-dual-certificates.py", "s5_sep_chart")
S = 5
B, R, TYPES, LABELS = C.data(S)
N = B*R


def row_specs():
    for q in range(B):
        for d in range(R):
            yield q, d
    for h in range(S):
        for d in range(2, R):
            if h == 0 and d == 2:
                continue
            yield B+h, d
    for d in range(2, 2*S+2):
        yield B+S, d


ROW_SPECS = tuple(row_specs())


def mod_row(q, deficit, prime):
    out = [0]*N
    for u in range(max(0, q-B+1), min(B-1, q)+1):
        degree = q-u
        off = u*R
        for j, kind in enumerate(TYPES):
            value = G.coefficient(kind, deficit, degree, prime)
            if value:
                out[off+j] = value
    return out


def direct_vector_mod(prime):
    out = mod_row(B, 2, prime)
    terminal = LABELS.index((B-1, 0, 0, S-1))
    out[terminal] = (out[terminal]+4) % prime
    return out


def canonical_vector(prime, expected_pivots=None, expected_free=None):
    matrix = nmod_mat([mod_row(q, d, prime) for q, d in ROW_SPECS], prime)
    reduced, rank = matrix.rref()
    pivots = [next(j for j in range(N) if reduced[i, j]) for i in range(rank)]
    free = [j for j in range(N) if j not in set(pivots)]
    if expected_pivots is not None and pivots != expected_pivots:
        raise RuntimeError(f"pivot pattern changed at prime {prime}")
    direct = direct_vector_mod(prime)
    candidates = []
    for f in free:
        pairing = direct[f]
        support_size = 1
        for i, pivot in enumerate(pivots):
            value = int(reduced[i, f])
            if value:
                support_size += 1
                pairing = (pairing-direct[pivot]*value) % prime
        if pairing:
            candidates.append((support_size, f, pairing))
    if not candidates:
        raise RuntimeError(f"no separating canonical nullvector at {prime}")
    _size, chosen, pairing = min(candidates)
    if expected_free is not None and chosen != expected_free:
        raise RuntimeError(
            f"canonical free coordinate changed: {chosen} != {expected_free}")
    vector = {chosen: 1}
    for i, pivot in enumerate(pivots):
        value = int(reduced[i, chosen])
        if value:
            vector[pivot] = (-value) % prime
    return pivots, chosen, pairing, vector


def rational_reconstruct(value, modulus):
    """Balanced rational reconstruction with sqrt(modulus/2) bounds."""
    value %= modulus
    bound = isqrt(modulus//2)
    old_r, r = modulus, value
    old_t, t = 0, 1
    while r and abs(r) > bound:
        quotient = old_r//r
        old_r, r = r, old_r-quotient*r
        old_t, t = t, old_t-quotient*t
    if not r or not old_t and not t:
        return None
    numerator, denominator = r, t
    if denominator < 0:
        numerator, denominator = -numerator, -denominator
    common = gcd(abs(numerator), denominator)
    numerator //= common
    denominator //= common
    if (abs(numerator) > bound or denominator > bound or
            (denominator*value-numerator) % modulus):
        return None
    return Fraction(numerator, denominator)


def exact_verify(vector):
    """Stream every defining row over Q; return the direct pairing."""
    support = [(LABELS[i], value) for i, value in vector.items() if value]
    for q, deficit in ROW_SPECS:
        total = Fraction(0)
        low, high = max(0, q-B+1), min(B-1, q)
        for (u, a, radial, hermite), value in support:
            if low <= u <= high:
                total += value*C.coefficient(
                    (a, radial, hermite), deficit, q-u)
        if total:
            raise AssertionError((q, deficit, total))
    direct = C.row(S, B, 2)
    terminal = LABELS.index((B-1, 0, 0, S-1))
    direct[terminal] += 4
    pairing = sum(direct[i]*value for i, value in vector.items())
    if not pairing:
        raise AssertionError("separator annihilates the direct FTS vector")
    return pairing


def read_checkpoint(path):
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def write_checkpoint(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--count", type=int, default=8,
                        help="number of new good primes to accumulate")
    parser.add_argument("--checkpoint", type=Path, default=DEFAULT_CHECKPOINT)
    parser.add_argument("--start", type=int, default=1_000_003)
    args = parser.parse_args()
    state = read_checkpoint(args.checkpoint)
    if state is None:
        state = {"modulus": "1", "primes": [], "residues": {},
                 "pivots": None, "free_coordinate": None}
    modulus = int(state["modulus"])
    used = set(state["primes"])
    residues = {int(k): int(v) for k, v in state["residues"].items()}
    prime = int(sp.nextprime(max([args.start-1, *used])))
    completed = 0
    while completed < args.count:
        if prime in used:
            prime = int(sp.nextprime(prime)); continue
        pivots, free, pairing, vector = canonical_vector(
            prime, state["pivots"], state["free_coordinate"])
        if state["pivots"] is None:
            state["pivots"] = pivots
            state["free_coordinate"] = free
            state["pivot_hash"] = sha256(
                ",".join(map(str, pivots)).encode()).hexdigest()
        inverse = pow(modulus, -1, prime)
        all_coordinates = set(residues) | set(vector)
        for coordinate in all_coordinates:
            old = residues.get(coordinate, 0)
            new = vector.get(coordinate, 0)
            residues[coordinate] = old + modulus*((new-old)*inverse % prime)
        modulus *= prime
        used.add(prime)
        state.update({"modulus": str(modulus), "primes": sorted(used),
                      "residues": {str(k): str(v) for k, v in residues.items()},
                      "last_mod_pairing": pairing,
                      "support_size": len(vector)})
        write_checkpoint(args.checkpoint, state)
        completed += 1
        reconstructed = {i: rational_reconstruct(value, modulus)
                         for i, value in residues.items()}
        failures = sum(value is None for value in reconstructed.values())
        max_height = max((max(abs(value.numerator), value.denominator)
                          for value in reconstructed.values() if value),
                         default=0)
        print({"prime": prime, "prime_count": len(used),
               "modulus_bits": modulus.bit_length(),
               "pivot_hash": state["pivot_hash"], "free": free,
               "support": len(vector), "reconstruction_failures": failures,
               "max_reconstructed_height": max_height}, flush=True)
        if not failures:
            candidate = {i: value for i, value in reconstructed.items() if value}
            try:
                exact_pairing = exact_verify(candidate)
            except AssertionError as error:
                print({"exact_verification": False, "first_failure": str(error)},
                      flush=True)
            else:
                state["exact_verified"] = True
                state["exact_pairing"] = str(exact_pairing)
                state["rational_vector"] = {
                    str(i): str(value) for i, value in candidate.items()}
                write_checkpoint(args.checkpoint, state)
                print({"exact_verification": True,
                       "pairing": str(exact_pairing)}, flush=True)
                return
        prime = int(sp.nextprime(prime))


if __name__ == "__main__":
    main()
