"""Check the centre-stable closure theorem and finite one-step leakage ranks."""

from __future__ import annotations

from math import factorial

from flint import nmod_mat


PRIME = 1_000_003


def central_order(degree: int) -> list[int]:
    d = degree // 2
    if degree % 2 == 0:
        return [d] + [x for j in range(1, d + 1) for x in (d - j, d + j)]
    return [x for j in range(d + 1) for x in (d - j, d + 1 + j)]


def ceil_two_thirds(degree: int) -> int:
    target = degree * degree
    value = max(0, round(degree ** (2 / 3)))
    while value > 0 and (value - 1) ** 3 >= target:
        value -= 1
    while value**3 < target:
        value += 1
    return value


def data(degree: int):
    sigma = central_order(degree)
    rows = [(q, v) for v, s in enumerate(sigma)
            for q in range((s + 1) * (degree - s + 1))]
    columns = [(s, k, i) for s in range(degree + 1)
               for k in range(s + 1) for i in range(degree - s + 1)]
    h = ceil_two_thirds(degree) + 1
    threshold = (degree + 2) ** 2 // 4 - h
    low = [(q, v) for q, v in rows if q + v < threshold]
    return rows, columns, low, threshold


def threshold(degree: int) -> int:
    return (degree + 2) ** 2 // 4 - (ceil_two_thirds(degree) + 1)


def falling(q: int, i: int) -> int:
    return factorial(q) // factorial(q - i) if q >= i else 0


def stacked_rank(degree: int, modes: tuple[str, ...]) -> tuple[int, int, int]:
    _rows, columns, low, _threshold = data(degree)
    matrix = nmod_mat(len(modes) * len(low), len(columns), PRIME)
    for block, mode in enumerate(modes):
        for rr, (q, v) in enumerate(low):
            row = block * len(low) + rr
            for cc, (s, k, i) in enumerate(columns):
                if mode == "identity":
                    value = s**v * falling(q, i) * k ** (q - i) if q >= i else 0
                elif mode == "translate_one":
                    # Sum_e B(...,e) binom(i,e), simplified by Leibniz.
                    value = sum(
                        s**v * falling(q, e) * k ** (q - e)
                        * factorial(i) // factorial(e) // factorial(i - e)
                        for e in range(min(i, q) + 1)
                    )
                elif mode == "infinitesimal":
                    value = (
                        i * s**v * falling(q, i - 1) * k ** (q - i + 1)
                        if i >= 1 and q >= i - 1 else 0
                    )
                else:
                    raise ValueError(mode)
                if value:
                    matrix[row, cc] = value % PRIME
    return len(columns), len(low), matrix.rank()


def check_triangular_interpolation(maximum_degree: int = 8) -> None:
    # At node (k,s), put r=s-k.  The basis (K)_a(S-K)_b is triangular.
    for degree in range(maximum_degree + 1):
        pairs = [(a, b) for a in range(degree + 1)
                 for b in range(degree + 1 - a)]
        nodes = [(k, s) for s in range(degree + 1) for k in range(s + 1)]
        matrix = nmod_mat(len(nodes), len(pairs), PRIME)
        for row, (k, s) in enumerate(nodes):
            r = s - k
            for column, (a, b) in enumerate(pairs):
                if k >= a and r >= b:
                    value = falling(k, a) * falling(r, b)
                    matrix[row, column] = value % PRIME
        assert matrix.rank() == len(nodes)


def main() -> None:
    # The all-degree proof uses this inequality plus triangular interpolation.
    for degree in range(4, 10_001):
        assert threshold(degree) >= degree + 1

    check_triangular_interpolation()

    print("D total high one_step_gain infinitesimal_gain")
    for degree in range(2, 13):
        total, low, one_rank = stacked_rank(
            degree, ("identity", "translate_one")
        )
        _total, _low, infinitesimal_rank = stacked_rank(
            degree, ("identity", "infinitesimal")
        )
        high = total - low
        print(degree, total, high, one_rank - low, infinitesimal_rank - low)
        if degree >= 5:
            assert one_rank == total
        if degree >= 6:
            assert infinitesimal_rank == total

    print("PASS: stable low closure is all for D>=4; finite leakage ranks audited")


if __name__ == "__main__":
    main()
