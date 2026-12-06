#!/usr/bin/env python3
"""Pairing-sequence recurrences for corrected central Pascal columns.

The finite Berlekamp--Massey recurrences below are certificates for the
displayed truncated sequences only.  They are not extrapolated beyond the
available h central columns.
"""

from __future__ import annotations

from importlib.util import module_from_spec, spec_from_file_location
from math import comb
from pathlib import Path

from flint import nmod_mat


PATH = Path(__file__).with_name("scan-central-pascal-resonances.py")
SPEC = spec_from_file_location("central_resonance_scan", PATH)
scan = module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(scan)


def berlekamp_massey(sequence: list[int], p: int) -> tuple[int, list[int]]:
    """Return L,C with s_n + sum_(i=1)^L C_i s_(n-i)=0."""
    C, B = [1], [1]
    L, shift, old_discrepancy = 0, 1, 1
    for n in range(len(sequence)):
        discrepancy = sequence[n] % p
        for i in range(1, L + 1):
            discrepancy = (discrepancy + C[i] * sequence[n - i]) % p
        if discrepancy == 0:
            shift += 1
            continue
        old_C = C[:]
        scale = discrepancy * pow(old_discrepancy, -1, p) % p
        if len(C) < len(B) + shift:
            C += [0] * (len(B) + shift - len(C))
        for j, value in enumerate(B):
            C[j + shift] = (C[j + shift] - scale * value) % p
        if 2 * L <= n:
            L = n + 1 - L
            B = old_C
            old_discrepancy = discrepancy
            shift = 1
        else:
            shift += 1
    return L, C[:L + 1]


def primitive_monomial_block(D: int, p: int) -> nmod_mat:
    """Primitive central monomial tail before the Pascal change."""
    h = scan.ceil_two_thirds(D) + 1
    T = scan.tau(D) - h
    p2 = p * p
    rows = scan.central_top_rows(D, h, p)
    forced_primes = [q for q in scan.primes_below(T) if q > D]
    out = []
    for r, top in enumerate(rows, 1):
        content = [q for q in forced_primes if q * r < T]
        row = []
        for value in reversed(top):  # K^T,...,K^(T+h-1)
            if p in content:
                assert value % p == 0
                value //= p
            row.append(value % p)
        other = 1
        for q in content:
            if q != p:
                other = other * (q % p) % p
        scale = pow(other, -1, p)
        out.append([value * scale % p for value in row])
    return nmod_mat(out, p)


def pairing_sequence(D: int, p: int) -> dict:
    record = scan.audit_case(D, p)
    pascal, h, T, _ = scan.primitive_pascal_block(D, p)
    monomial = primitive_monomial_block(D, p)
    lam = record["kernels"][0]
    a = [sum(lam[i] * int(pascal[i, j])
             for i in range(pascal.nrows())) % p
         for j in range(h)]
    b = [sum(lam[i] * int(monomial[i, j])
             for i in range(monomial.nrows())) % p
         for j in range(h)]

    # d_m is the pairing with K^T(K-1)^m.
    d = [sum(b[j] * (-1) ** (m - j) * comb(m, j)
             for j in range(m + 1)) % p
         for m in range(h)]
    # Note 1530's cardinal formula, now after the global Newton correction.
    reconstructed = [
        sum((-1) ** u * comb(T + u - 1, u) * d[ell + u]
            for u in range(h - ell)) % p
        for ell in range(h)
    ]
    assert reconstructed == a

    # Reversing converts the triangular formula to
    # A_rev(x)=(1+x)^(-T) D_rev(x) mod x^h.
    a_reverse = list(reversed(a))
    d_reverse = list(reversed(d))
    for degree in range(h):
        coefficient = sum(
            ((-1) ** u * comb(T + u - 1, u))
            * d_reverse[degree - u]
            for u in range(degree + 1)
        ) % p
        assert coefficient == a_reverse[degree]

    first_nonzero = next(i for i, value in enumerate(a) if value)
    order, connection = berlekamp_massey(a, p)
    assert order >= first_nonzero + 1
    assert connection[0] == 1 and connection[-1] % p
    return {
        "D": D, "p": p, "T": T, "R": pascal.nrows(), "h": h,
        "lambda": lam, "pairings": a, "first_nonzero": first_nonzero,
        "BM_order": order, "connection": connection,
    }


def main() -> None:
    expected = {
        (12, 29): (4, [1, 20, 10, 4, 22]),
        (21, 23): (7, [1, 19, 21, 0, 0, 0, 0, 15]),
        (40, 73): (12, [1, 23, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 23]),
    }
    for case, certificate in expected.items():
        record = pairing_sequence(*case)
        assert (record["BM_order"], record["connection"]) == certificate
        print(record)
    print("PASS: exact truncated generating identities and recurrence obstruction")


if __name__ == "__main__":
    main()
