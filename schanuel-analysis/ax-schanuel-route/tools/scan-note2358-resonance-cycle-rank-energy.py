"""Scan the unlifted p-primary cycle-rank energy of the exponent grid."""

import math

import sympy as sp


def cycle_rank(edges):
    parent = {}

    def find(vertex):
        parent.setdefault(vertex, vertex)
        if parent[vertex] != vertex:
            parent[vertex] = find(parent[vertex])
        return parent[vertex]

    def union(left, right):
        left, right = find(left), find(right)
        if left != right:
            parent[right] = left

    vertices = set()
    for m, n in edges:
        left, right = ("m", m), ("n", n)
        vertices.update((left, right))
        union(left, right)
    components = len({find(vertex) for vertex in vertices})
    return len(edges) - len(vertices) + components


def energy(size):
    prime_edges = {}
    for m in range(1, size + 1):
        power_two = 2**m
        for n in range(1, size + 1):
            power_three = 3**n
            for prime in sp.factorint(power_two * power_three - 1):
                if power_two % prime in (1, prime - 1):
                    continue
                if power_three % prime in (1, prime - 1):
                    continue
                prime_edges.setdefault(int(prime), []).append((m, n))
    ranks = {prime: cycle_rank(edges) for prime, edges in prime_edges.items()}
    return sum(rank * math.log(prime) for prime, rank in ranks.items()), ranks


def main():
    deficit_constant = math.log(6) / 6
    records = []
    for size in (6, 8, 10, 12, 15, 18):
        value, ranks = energy(size)
        active = sum(rank > 0 for rank in ranks.values())
        normalized = value / size**3
        records.append((size, active, normalized, normalized / deficit_constant))
    assert all(record[3] < 0.1 for record in records)

    print("M, primes with cycles, cycle energy/M^3, fraction of Cauchy deficit")
    for record in records:
        print(*record)
    print("PASS (finite scan): the unlifted resonance graph retains far too little p-primary energy")


if __name__ == "__main__":
    main()
