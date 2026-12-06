"""Check the H-adic Hilbert flag for the full ordered-word simplex."""

from math import comb, log


def quotient_count(degree: int) -> int:
    """Dimension in degree <= degree of Q[t,A,B]/(quadratic H)."""
    if degree < 0:
        return 0
    return (degree + 1) ** 2


def flag_data(degree: int) -> tuple[int, int]:
    counts = [quotient_count(degree - 2 * order)
              for order in range(degree // 2 + 1)]
    dimension = sum(counts)
    weighted_order = sum(order * count
                         for order, count in enumerate(counts))
    return dimension, weighted_order


for degree in range(41):
    dimension, weighted_order = flag_data(degree)
    assert dimension == comb(degree + 3, 3)
    direct_order = sum(
        comb(degree - 2 * order + 3, 3)
        for order in range(1, degree // 2 + 1)
    )
    assert weighted_order == direct_order

# At lambda=-1/2, z=F^2/Q^2=9/100 and H'=2 log(864)/3.
local_factor = 3 * log(864) / 50
assert 0.405 < local_factor < 0.406

# The full simplex has cubic dimension and quartic cumulative H-order.
_, order_40 = flag_data(40)
assert 0.019 < order_40 / 40**4 < 0.023

print("ordered-word simplex has exact cubic Hilbert rank and quartic H-adic order")
