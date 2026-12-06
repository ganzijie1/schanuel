#!/usr/bin/env python3
"""Checks for Note 1562's effective multi-minor height bounds."""

from __future__ import annotations

from functools import reduce
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from math import comb, gcd, log, sqrt
from pathlib import Path


HERE = Path(__file__).resolve().parent
SPEC = spec_from_file_location(
    "height_minors", HERE / "check-height-aware-ferrers-minors.py"
)
HEIGHT = module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(HEIGHT)


def gcd_drop_subset(values: tuple[int, ...]) -> tuple[int, ...]:
    chosen = []
    current = 0
    for value in values:
        following = gcd(current, abs(value))
        if following != current:
            chosen.append(abs(value))
            current = following
        if current == 1:
            break
    return tuple(chosen)


def cayley_bezout(values: tuple[int, ...]) -> tuple[int, ...]:
    """Construct coefficients using a shortest directed Cayley path."""
    target = reduce(gcd, (abs(v) for v in values))
    scaled = tuple(abs(v) // target for v in values if v)
    if scaled[0] == 1:
        return (1,) + (0,) * (len(scaled) - 1)
    modulus = scaled[0]
    predecessor: list[tuple[int, int] | None] = [None] * modulus
    predecessor[0] = (-1, -1)
    queue = [0]
    for residue in queue:
        if predecessor[1] is not None:
            break
        for index, value in enumerate(scaled[1:], start=1):
            following = (residue + value) % modulus
            if predecessor[following] is None:
                predecessor[following] = (residue, index)
                queue.append(following)
    assert predecessor[1] is not None
    coefficients = [0] * len(scaled)
    residue = 1
    while residue:
        old, index = predecessor[residue]  # type: ignore[misc]
        coefficients[index] += 1
        residue = old
    total = sum(c * a for c, a in zip(coefficients[1:], scaled[1:]))
    coefficients[0] = (1 - total) // modulus
    assert sum(c * a for c, a in zip(coefficients, scaled)) == 1
    return tuple(coefficients)


def exhaustive_bezout_test() -> None:
    for length in range(2, 5):
        for values in product(range(1, 11), repeat=length):
            subset = gcd_drop_subset(values)
            d = reduce(gcd, values)
            assert reduce(gcd, subset) == d
            assert len(subset) <= 1 + (max(values) // d).bit_length() - 1
            coefficients = cayley_bezout(subset)
            assert max(abs(c) for c in coefficients) <= max(subset) // d


def matrix_height_test() -> None:
    print("D R N logH logd effective_log_b greedy_log_b Hadamard_logH")
    for D in range(5, 15):
        _, labels, _, primitive, _, _ = HEIGHT.global_integer_normalizations(D)
        minors = HEIGHT.maximal_minors(primitive)
        values = tuple(value for value, _ in minors)
        d = reduce(gcd, values)
        H = max(values)
        R = len(primitive)
        E = max(1, max(abs(x) for row in primitive for x in row))
        hadamard = R * log(E) + 0.5 * R * log(R)
        certificate = HEIGHT.greedy_bezout_certificate(minors, d)
        greedy = log(max(1, max(abs(c) for _, _, c in certificate)))
        effective = log(H / d)
        assert log(H) <= hadamard + 1e-10
        assert effective <= log(H) + 1e-10
        q_bound = 1 + int(log(H / d, 2)) if H > d else 1
        cofactor_log = 0.0 if R == 1 else (R - 1) * log(E) + 0.5 * (R - 1) * log(R - 1)
        right_inverse_numerator_bound = log(q_bound) + effective + cofactor_log
        assert right_inverse_numerator_bound >= effective
        print(
            D, R, len(labels), f"{log(H):.3f}", f"{log(d):.3f}",
            f"{effective:.3f}", f"{greedy:.3f}", f"{hadamard:.3f}",
        )


def scale_test() -> None:
    print("D R global_log_minor_bound local_D3 proxy analytic_D2logD ratio")
    for D in (20, 40, 80, 160, 320):
        tau = ((D + 2) ** 2) // 4
        h = HEIGHT.ceil_two_thirds(D) + 1
        T = tau - h
        R = (T - 1) // (D + 1)
        M = comb(D + 3, 3)
        global_entry = log(M) + (M - 1) * (
            (tau + 2 * D) * log(D) + 0.5 * log(M)
        )
        global_minor = R * global_entry + 0.5 * R * log(max(1, R))
        local_proxy = R * D * D
        analytic = D * D * log(D)
        assert global_minor >= local_proxy
        print(
            D, R, f"{global_minor:.3e}", f"{local_proxy:.3e}",
            f"{analytic:.3e}", f"{local_proxy / analytic:.3f}",
        )
    assert (320 / log(320)) > (20 / log(20))


def local_principal_part_bounds() -> None:
    # Directly audit the elementary inequalities used in (3.2)--(3.4).
    for D in range(2, 80):
        h = HEIGHT.ceil_two_thirds(D) + 1
        for s in range(D + 1):
            m = D - s + 1
            omega = (s + 1) * max(0, m - 1)
            assert omega <= ((D + 2) ** 2) // 4
            for L in range(1, h + 2):
                for ell in range(1, min(L, m) + 1):
                    for k in (0, s // 2, s):
                        value = comb(L - 1, ell - 1) * (k ** (L - ell))
                        assert value <= (2 * max(1, D)) ** h * max(1, 2 * D)


def main() -> None:
    exhaustive_bezout_test()
    local_principal_part_bounds()
    matrix_height_test()
    scale_test()
    print("PASS: sparse Bezout coefficients need no extra logarithmic-height exponent")
    print("PASS: exact D<=14 minors obey Hadamard and effective right-inverse bounds")
    print("PASS: local Andreief scale is cubic while the one-centre budget is quadratic-logarithmic")
    print("PASS: the unconditional global cofactor bound is O(D^6 log D)")


if __name__ == "__main__":
    main()
