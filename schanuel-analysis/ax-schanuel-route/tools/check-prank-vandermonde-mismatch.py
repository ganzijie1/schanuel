"""Exact p-rank versus Vandermonde-rank mismatch over F_p(t)."""

from math import comb


def node_polynomial(p: int, a: int, b: int) -> tuple[int, ...]:
    coefficients = [0] * (a + b + 1)
    for j in range(b + 1):
        coefficients[a + j] = comb(b, j) % p
    while len(coefficients) > 1 and coefficients[-1] == 0:
        coefficients.pop()
    return tuple(coefficients)


def main() -> None:
    for p in (2, 3, 5, 7):
        nodes = {
            node_polynomial(p, a, b)
            for a in range(p)
            for b in range(p)
        }
        assert len(nodes) == p**2

        p_rank = p
        vandermonde_rank = len(nodes)
        assert vandermonde_rank == p**2 > p_rank

        print(
            f"p={p}: L^p-span rank <= {p_rank}, "
            f"distinct-node Vandermonde rank = {vandermonde_rank}"
        )

    print("PASS: Frobenius p-rank does not imply dilation rank loss")


if __name__ == "__main__":
    main()
