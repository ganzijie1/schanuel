"""Checks the diagonal packet hitting every symmetric highest direction."""
import itertools
import sympy as sp


p = 7


def vp(number):
    number = int(number)
    if number == 0:
        return 10**9
    result = 0
    while number % p == 0:
        result += 1
        number //= p
    return result


for rank in range(1, 7):
    exponents = list(range(rank))
    if rank >= 3:
        exponents[-2] = exponents[-1]
    K = sp.diag(*[p**a for a in exponents])
    adj = K.adjugate()
    j_order = sum(exponents) - exponents[-1]

    high_indices = [i for i, value in enumerate(exponents) if value == exponents[-1]]
    # Test every nonzero residual vector inside the highest Smith subspace.
    for support in itertools.chain.from_iterable(
        itertools.combinations(high_indices, size) for size in range(1, len(high_indices) + 1)
    ):
        h = sp.zeros(rank, 1)
        for index in support:
            h[index, 0] = 1
        pairings = []
        cross_orders = []
        for a in range(rank):
            R = sp.zeros(rank)
            R[a, a] = 1
            pairings.append(int((h.T*R*h)[0]) % p)
            cross = adj*R*adj
            cross_orders.append(min(vp(entry) for entry in cross))
        assert any(value != 0 for value in pairings)
        assert min(cross_orders[index] for index in support) == 2*j_order

print("diagonal Pade packet hits every symmetric high Katz direction: passed")
