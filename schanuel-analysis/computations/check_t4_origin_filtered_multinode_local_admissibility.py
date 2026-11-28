"""Exact checks for origin-filtered single- and multi-node local obstructions."""

from fractions import Fraction
from math import comb, gcd


PRIMES = (2, 3, 5, 7, 11, 13)


def falling(n: int, k: int) -> int:
    out = 1
    for r in range(k):
        out *= n - r
    return out


def evaluation_row(A: int, B: int, h: int, z: int, w: int) -> list[int]:
    """Row of (D^h P)(z,w), D=partial_Z+W partial_W."""
    row = []
    for j in range(B + 1):
        for i in range(A + 1):
            value = 0
            for k in range(min(h, i) + 1):
                value += (
                    comb(h, k)
                    * falling(i, k)
                    * z ** (i - k)
                    * j ** (h - k)
                )
            row.append(w**j * value)
    return row


def rank_mod_p(matrix: list[list[int]], prime: int) -> int:
    if not matrix:
        return 0
    a = [[x % prime for x in row] for row in matrix]
    rows, cols = len(a), len(a[0])
    rank = 0
    for col in range(cols):
        pivot = next((r for r in range(rank, rows) if a[r][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = pow(a[rank][col], -1, prime)
        a[rank] = [(inv * x) % prime for x in a[rank]]
        for r in range(rows):
            if r != rank and a[r][col]:
                scale = a[r][col]
                a[r] = [(x - scale * y) % prime for x, y in zip(a[r], a[rank])]
        rank += 1
        if rank == rows:
            break
    return rank


def universally_forced_at_origin(
    A: int, B: int, T: int, H: int, nodes: tuple[int, ...], prime: int
) -> bool:
    origin = [evaluation_row(A, B, h, 0, 1) for h in range(T)]
    outputs = [
        evaluation_row(A, B, h, 0, node)
        for node in nodes
        for h in range(H)
    ]
    return rank_mod_p(origin + outputs, prime) == rank_mod_p(origin, prime)


def common_difference_gcd(nodes: tuple[int, ...]) -> int:
    g = 0
    for node in nodes:
        g = gcd(g, abs(node - 1))
    return g


def check_row_collision() -> None:
    A, B, T, H = 3, 4, 7, 5
    for prime in PRIMES:
        for node in range(0, 16):
            if (node - 1) % prime == 0:
                for h in range(H):
                    lhs = evaluation_row(A, B, h, 0, node)
                    rhs = evaluation_row(A, B, h, 0, 1)
                    assert all((x - y) % prime == 0 for x, y in zip(lhs, rhs))


def check_integer_classification() -> None:
    cases = {
        (3,): 2,
        (6,): 5,
        (2,): 1,
        (2, 3): 1,
        (3, 6): 1,
        (6, 36): 5,
        (3, 9): 2,
    }
    for nodes, expected in cases.items():
        assert common_difference_gcd(nodes) == expected
        for prime in PRIMES:
            collision = all((node - 1) % prime == 0 for node in nodes)
            assert collision == (expected % prime == 0)


def check_exact_rank_criterion() -> None:
    # T<L is the nontrivial Hermite-Pade regime.  These checks show that in
    # representative finite windows the only forced origin-root primes are
    # exactly the common divisors of all node-1 values.
    windows = ((2, 3, 5, 3), (3, 4, 7, 4), (4, 4, 9, 5))
    node_sets = ((2,), (3,), (6,), (2, 3), (3, 6), (3, 9), (6, 36))
    for A, B, T, H in windows:
        assert T < (A + 1) * (B + 1)
        assert H <= T
        for nodes in node_sets:
            for prime in PRIMES:
                forced = universally_forced_at_origin(A, B, T, H, nodes, prime)
                predicted = all((node - 1) % prime == 0 for node in nodes)
                assert forced == predicted, (A, B, T, H, nodes, prime)


def check_quadratic_unit_examples() -> None:
    # In Z[sqrt(2)], Norm(a+b sqrt(2))=a^2-2b^2.
    norm = lambda a, b: a * a - 2 * b * b
    # alpha=2+sqrt(2): alpha-1=1+sqrt(2) is a unit.
    assert abs(norm(1, 1)) == 1
    # alpha=sqrt(2): alpha-1=-1+sqrt(2) is also a unit.
    assert abs(norm(-1, 1)) == 1
    # alpha=1+sqrt(2): alpha-1=sqrt(2) is nonunit.
    assert abs(norm(0, 1)) == 2


def check_roy_nodes_and_height_budget() -> None:
    roy_nodes = {(1, 0): 2, (0, 1): 3, (1, 1): 6}
    assert all(2**m * 3**n == value for (m, n), value in roy_nodes.items())
    assert common_difference_gcd((roy_nodes[(1, 0)], roy_nodes[(0, 1)])) == 1
    assert common_difference_gcd((roy_nodes[(0, 1)], roy_nodes[(1, 1)])) == 1

    # Fixed-node substitution and fixed-node evaluation are subcritical.
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    rho = Fraction(33, 50)
    u = Fraction(27, 20)
    assert max(t0, t1, rho) < u
    # A growing geometric node with m=N^sigma costs B*m.
    sigma_limit = u - t1
    assert sigma_limit == Fraction(3, 4)


def main() -> None:
    check_row_collision()
    check_integer_classification()
    check_exact_rank_criterion()
    check_quadratic_unit_examples()
    check_roy_nodes_and_height_budget()
    print("T4_ORIGIN_FILTERED_MULTINODE_LOCAL_ADMISSIBILITY=PASS")


if __name__ == "__main__":
    main()
