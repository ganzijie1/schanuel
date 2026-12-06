#!/usr/bin/env python3
"""Finite-scale checks for Note 1695."""

import mpmath as mp

mp.mp.dps = 80


def grid(alpha, r):
    return sorted(mp.mpf(i) + mp.mpf(j) * alpha
                  for i in range(r) for j in range(r))


def min_block_span(values, k):
    return min(values[a + k - 1] - values[a]
               for a in range(len(values) - k + 1))


def check_block_scales():
    alphas = [(mp.sqrt(5) - 1) / 2, mp.root(2, 3) - 1]
    for alpha in alphas:
        for r in (8, 13, 21):
            values = grid(alpha, r)
            assert len(values) == r * r
            assert all(values[a] < values[a + 1]
                       for a in range(len(values) - 1))

            # The exact double-counting inequality behind (3.2).
            for k in (2, r, min(r * r // 3, 2 * r)):
                shift = k - 1
                total = sum(values[a + shift] - values[a]
                            for a in range(len(values) - shift))
                assert total <= shift * (values[-1] - values[0])

            # Edge order is square-root rather than a/r.
            edge = min(values[a] / mp.sqrt(a + 1)
                       for a in range(1, min(r * r // 4, 4 * r)))
            assert edge > mp.mpf("0.05")


def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def check_repeated_best_gap():
    alpha = (mp.sqrt(5) - 1) / 2
    for n in (8, 9, 10):
        p, q, q_next = fibonacci(n - 1), fibonacci(n), fibonacci(n + 1)
        r = (q + q_next) // 2
        assert q < r < q_next
        values = grid(alpha, r)
        gaps = [values[a + 1] - values[a] for a in range(len(values) - 1)]
        delta = abs(q * alpha - p)
        tolerance = mp.mpf("1e-60")
        repeated = sum(abs(gap - delta) < tolerance for gap in gaps)
        predicted = (r - p) * (r - q)
        assert repeated == predicted
        assert repeated > mp.mpf("0.05") * r * r
        assert delta * r > mp.mpf("0.2")
        assert delta * r < mp.mpf("2")


def check_hciz_proxy():
    alpha = (mp.sqrt(5) - 1) / 2
    previous_scaled = None
    for r in (10, 16, 24, 32):
        values = grid(alpha, r)
        d = r * r
        k = d // 2
        q = d - k
        # Rearrangement lower-bound proxy with w_a=q/a.
        energy = mp.fsum(values[a - 1] * q / a for a in range(1, k + 1))
        scaled = energy / (d ** mp.mpf("1.5"))
        assert scaled > mp.mpf("0.05")
        assert scaled < mp.mpf("10")
        assert energy / (d * d) < mp.mpf("3") / r
        previous_scaled = scaled
    assert previous_scaled is not None


def main():
    check_block_scales()
    check_repeated_best_gap()
    check_hciz_proxy()
    print("Note 1695 checks passed: grid spans, repeated gaps, and HCIZ scale.")


if __name__ == "__main__":
    main()
