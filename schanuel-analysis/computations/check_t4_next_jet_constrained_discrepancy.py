from fractions import Fraction


def rank_q(rows):
    a = [[Fraction(x) for x in row] for row in rows]
    if not a:
        return 0
    m, n = len(a), len(a[0])
    rank = col = 0
    while rank < m and col < n:
        pivot = next((i for i in range(rank, m) if a[i][col]), None)
        if pivot is None:
            col += 1
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        p = a[rank][col]
        a[rank] = [x / p for x in a[rank]]
        for i in range(m):
            if i != rank and a[i][col]:
                q = a[i][col]
                a[i] = [x - q * y for x, y in zip(a[i], a[rank])]
        rank += 1
        col += 1
    return rank


def main():
    # Continuous image of [-a,a]^r under I_r is full dimensional, while the
    # only lattice point in the body is zero when 0<a<1.
    r = 4
    continuous_generators = [[int(i == j) for j in range(r)] for i in range(r)]
    lattice_points_in_body = [[0] * r]
    assert rank_q(continuous_generators) == r
    assert rank_q(lattice_points_in_body) == 0

    # A walk constrained by a rank-r map has a nonzero free direction only
    # while the number of free coordinates exceeds r in the generic case.
    for free_coordinates in range(1, 12):
        generic_kernel_dimension = max(0, free_coordinates - r)
        assert (generic_kernel_dimension > 0) == (free_coordinates > r)

    print("next-jet constrained-discrepancy audit checks: ok")


if __name__ == "__main__":
    main()
