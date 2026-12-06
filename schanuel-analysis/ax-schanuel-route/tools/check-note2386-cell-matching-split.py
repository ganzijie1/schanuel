import itertools
import math

import sympy as sp


def valuation(number, prime):
    answer = 0
    while number % prime == 0:
        number //= prime
        answer += 1
    return answer


def maximum_matching_size(edges, size):
    best = 0
    edge_list = list(edges)
    for count in range(1, min(size, len(edge_list)) + 1):
        for chosen in itertools.combinations(edge_list, count):
            if (
                len({i for i, _ in chosen}) == count
                and len({j for _, j in chosen}) == count
            ):
                best = count
    return best


def main():
    for a in range(1, 30):
        for b in range(1, 30):
            assert a * b - min(a, b) <= math.comb(a, 2) + math.comb(b, 2)

    for size in range(3, 8):
        primes = set()
        heights = {}
        for i in range(1, size + 1):
            for j in range(1, size + 1):
                for prime, exponent in sp.factorint(2**i * 3**j - 1).items():
                    prime = int(prime)
                    primes.add(prime)
                    heights[i, j, prime] = int(exponent)

        d2 = math.prod((2**d - 1) ** (size - d) for d in range(1, size))
        d3 = math.prod((3**d - 1) ** (size - d) for d in range(1, size))

        for prime in primes:
            max_height = max(
                heights.get((i, j, prime), 0)
                for i in range(1, size + 1)
                for j in range(1, size + 1)
            )
            collision_sum = 0
            for level in range(1, max_height + 1):
                edges = {
                    (i, j)
                    for i in range(1, size + 1)
                    for j in range(1, size + 1)
                    if heights.get((i, j, prime), 0) >= level
                }
                matching = maximum_matching_size(edges, size)
                collision_sum += len(edges) - matching
                assert max(len(edges) - 2, 0) <= (
                    len(edges) - matching
                ) + max(matching - 2, 0)
            assert collision_sum <= valuation(d2 * d3, prime)

    print("note 2386 checks passed")


if __name__ == "__main__":
    main()
