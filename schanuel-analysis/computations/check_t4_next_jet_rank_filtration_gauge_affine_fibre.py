#!/usr/bin/env python3
"""Low-memory exact checks for the next-jet filtration-gauge audit."""

from fractions import Fraction
from itertools import product
from math import floor, lgamma, log


def rank(rows):
    a = [[Fraction(x) for x in row] for row in rows]
    if not a:
        return 0
    m, n = len(a), len(a[0])
    pivot_row = 0
    for col in range(n):
        pivot = next((i for i in range(pivot_row, m) if a[i][col]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        scale = a[pivot_row][col]
        a[pivot_row] = [x / scale for x in a[pivot_row]]
        for i in range(m):
            if i != pivot_row and a[i][col]:
                scale = a[i][col]
                a[i] = [x - scale * y for x, y in zip(a[i], a[pivot_row])]
        pivot_row += 1
        if pivot_row == m:
            break
    return pivot_row


def nullspace(rows, ncols):
    a = [[Fraction(x) for x in row] for row in rows]
    pivot_cols = []
    pivot_row = 0
    for col in range(ncols):
        pivot = next((i for i in range(pivot_row, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        scale = a[pivot_row][col]
        a[pivot_row] = [x / scale for x in a[pivot_row]]
        for i in range(len(a)):
            if i != pivot_row and a[i][col]:
                scale = a[i][col]
                a[i] = [x - scale * y for x, y in zip(a[i], a[pivot_row])]
        pivot_cols.append(col)
        pivot_row += 1
    free_cols = [j for j in range(ncols) if j not in pivot_cols]
    basis = []
    for free in free_cols:
        vector = [Fraction(0) for _ in range(ncols)]
        vector[free] = 1
        for i, col in enumerate(pivot_cols):
            vector[col] = -a[i][free]
        basis.append(vector)
    return basis


def conservative_cauchy_collar():
    # It is enough to test the endpoint because log(k!)-k log R is
    # increasing once k>R.  No vector of length T is allocated.
    ratios = []
    for power in (3, 4, 5, 6, 7, 8):
        n = 10**power
        u = 2.0 * n ** (27.0 / 20.0)
        radius = 1.0 + n ** (33.0 / 50.0)
        t_cons = floor(u / (2.0 * log(u)))
        packet_r = floor(n ** (3.0 / 5.0))
        endpoint = t_cons + packet_r
        assert endpoint > radius
        cauchy_log_bound = lgamma(endpoint + 1) - endpoint * log(radius) - u
        assert cauchy_log_bound < 0
        ratios.append(packet_r * log(u) / u)
    assert all(later < earlier for earlier, later in zip(ratios, ratios[1:]))
    assert ratios[-1] < 0.01


def origin_row(a_degree, b_degree, derivative):
    row = []
    for i in range(a_degree + 1):
        for j in range(b_degree + 1):
            if i > derivative:
                row.append(0)
            else:
                falling = 1
                for h in range(i):
                    falling *= derivative - h
                row.append(falling * (j ** (derivative - i)))
    return row


def literal_zero_next_block():
    a_degree, b_degree, t_cons, packet_r = 3, 2, 5, 2
    ncols = (a_degree + 1) * (b_degree + 1)
    rows = [
        origin_row(a_degree, b_degree, k)
        for k in range(t_cons + packet_r)
    ]
    assert rank(rows) == t_cons + packet_r
    deeper_kernel = nullspace(rows, ncols)
    assert deeper_kernel
    next_rows = rows[t_cons : t_cons + packet_r]
    image = [
        [sum(row[j] * vector[j] for j in range(ncols)) for vector in deeper_kernel]
        for row in next_rows
    ]
    assert rank(image) == 0


def all_box_coordinate_colouring():
    length, colour_depth, jet_rank, x_max = 7, 3, 2, 2
    fibres = {}
    for point in product(range(x_max + 1), repeat=length):
        fibres.setdefault(point[:colour_depth], []).append(point)
    assert len(fibres) == (x_max + 1) ** colour_depth

    all_differences = []
    for points in fibres.values():
        assert len(points) == (x_max + 1) ** (length - colour_depth)
        base = points[0]
        differences = [
            [point[j] - base[j] for j in range(length)] for point in points[1:]
        ]
        assert rank(differences) == length - colour_depth
        all_differences.extend(differences)
    assert rank(all_differences) == length - colour_depth
    projected = [row[:jet_rank] for row in all_differences]
    assert rank(projected) == 0

    # Adding two certified cross-box edges creates the missing projected
    # rank; the affine-box theorem itself does not certify these edges.
    edge_differences = []
    origin = (0,) * length
    for coordinate in range(jet_rank):
        neighbour = list(origin)
        neighbour[coordinate] = 1
        edge_differences.append(
            [neighbour[j] - origin[j] for j in range(length)]
        )
    assert rank([row[:jet_rank] for row in edge_differences]) == jet_rank


def annihilator_identity():
    # Columns of S are short vectors in an ambient four-space.
    s_columns = [
        [1, 0, 0, 0],
        [0, 1, 0, 0],
        [0, 0, 1, 0],
    ]
    jet_rows = [
        [1, 0, 1, 0],
        [0, 1, 1, 0],
        [1, 1, 2, 0],  # sum of the first two on S
    ]
    jet_on_s = [
        [sum(row[j] * column[j] for j in range(4)) for column in s_columns]
        for row in jet_rows
    ]
    image_rank = rank(jet_on_s)
    dual_certificates = nullspace(
        [[jet_on_s[i][j] for i in range(3)] for j in range(3)], 3
    )
    assert image_rank == 2
    assert len(dual_certificates) == 3 - image_rank == 1


def continuous_integral_separation():
    # K=[-1/2,1/2]x[-M,M] has positive continuous x-width, but all
    # integral points in K have x=0.
    m = 100
    integral_points = [(0, y) for y in range(-m, m + 1)]
    assert rank([[x] for x, _ in integral_points]) == 0
    continuous_quotient_gram = Fraction(1, 4)
    assert continuous_quotient_gram > 0


def main():
    conservative_cauchy_collar()
    literal_zero_next_block()
    all_box_coordinate_colouring()
    annihilator_identity()
    continuous_integral_separation()
    print("conservative Cauchy collar through T+r: PASS")
    print("literal deeper-kernel next block has rank zero: PASS")
    print("all-box affine-fibre countermodel: PASS")
    print("dual annihilator dimension identity: PASS")
    print("cross-box edge-rank criterion: PASS")
    print("continuous/integral Christoffel separation: PASS")
    print("all low-memory checks: PASS")


if __name__ == "__main__":
    main()
