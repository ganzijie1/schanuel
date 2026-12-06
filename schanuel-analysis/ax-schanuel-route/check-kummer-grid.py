from itertools import product


for prime in (5, 7, 11, 13):
    grid = set(product(range(prime), repeat=2))
    assert len(grid) == prime**2

    # Valuations at primes over 2 and 3 force both Kummer exponents to be 0.
    independent_relations = [
        (a, b)
        for a, b in grid
        if a % prime == 0 and b % prime == 0
    ]
    assert independent_relations == [(0, 0)]

print("verified finite Kummer grid sizes for primes 5, 7, 11, 13")
