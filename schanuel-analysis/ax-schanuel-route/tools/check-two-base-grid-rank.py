"""Check the four-direction versus dependent two-direction grid ledger."""

from fractions import Fraction


def distinct_coefficients(N: int, q: int | None = None) -> int:
    """Count formal coefficients of 1 and alpha in a four-index box.

    With rho formal and independent, every tuple is distinct.  With
    rho=q rational, the node is (m0+q*m2)+(m1+q*m3)*alpha.
    """
    if q is None:
        return (N + 1) ** 4
    nodes = {
        (Fraction(m0 + q * m2), Fraction(m1 + q * m3))
        for m0 in range(N + 1)
        for m1 in range(N + 1)
        for m2 in range(N + 1)
        for m3 in range(N + 1)
    }
    return len(nodes)


for N in range(1, 8):
    assert distinct_coefficients(N) == (N + 1) ** 4
    for q in (1, 2, 3):
        count = distinct_coefficients(N, q)
        if N >= q - 1:
            exact = ((q + 1) * N + 1) ** 2
            assert count == exact
        assert count <= (4 * N + 1) ** 2

print("two-base grid-rank checks: PASS")
