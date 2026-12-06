"""Count boundary and finite factors in the mixed frequency discriminant."""

from __future__ import annotations

import argparse
from math import factorial, prod


def check(b: int):
    nodes = [(u, v) for u in range(b) for v in range(b)]
    degree = 0
    order_zero = 0
    finite_nonzero = 0
    for left_index, (u, v) in enumerate(nodes):
        for up, vp in nodes[left_index + 1 :]:
            du = up - u
            dv = vp - v
            degree += int(du != 0)
            order_zero += int(dv == 0)
            finite_nonzero += int(du != 0 and dv != 0)

    expected_degree = b**3 * (b - 1) // 2
    expected_zero = b**2 * (b - 1) // 2
    expected_finite = b**2 * (b - 1) ** 2 // 2
    assert degree == expected_degree
    assert order_zero == expected_zero
    assert finite_nonzero == expected_finite
    assert degree == order_zero + finite_nonzero

    fixed_packet_vandermonde = prod(factorial(j) for j in range(1, b))
    direct_vandermonde = prod(
        vp - v for v in range(b) for vp in range(v + 1, b)
    )
    assert fixed_packet_vandermonde == direct_vandermonde
    return {
        "B": b,
        "mixed_degree_in_s2": degree,
        "order_at_s2_zero": order_zero,
        "finite_collision_factors": finite_nonzero,
        "fixed_v_packet_vandermonde": fixed_packet_vandermonde,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-b", type=int, default=8)
    args = parser.parse_args()
    for b in range(1, args.max_b + 1):
        print(check(b), flush=True)
    print("mixed-frequency discriminant counts passed")


if __name__ == "__main__":
    main()
