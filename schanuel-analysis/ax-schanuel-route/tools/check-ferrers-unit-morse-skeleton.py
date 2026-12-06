#!/usr/bin/env python3
"""Check the unit triangular matching in every fixed-H Ferrers slice.

The zP and P' terms go to layer H-1, so the principal matching extends to
the full finite truncation by lower-triangular elimination.
"""


def mu(c: int, H: int) -> int:
    return min(H, max(H - c - 1, (H + c) // 2))


def r(c: int, H: int) -> int:
    return mu(c, H) + 1


def edge_exponents(c: int, H: int):
    r_new = r(c + 1, H)
    r_left = r(c, H)
    if H == 0:
        R = max(r_new, r_left)
        return R - r_new, R - r_left, None
    r_down = r(c, H - 1)
    R = max(r_new, r_left, r_down + 1)
    return R - r_new, R - r_left, R - 1 - r_down


def moving_vertex(H: int) -> int:
    assert H >= 4
    return H - 1 - 2 * ((H - 1) // 3)


def check_slice(L: int, H: int):
    u_uncapped = moving_vertex(H)
    u = min(L - 1, u_uncapped)
    used_edges = {0}
    matched_vertices = {0}

    # Edge 0 pivots on vertex 0 with its L coefficient -1.
    assert edge_exponents(0, H)[1] == 0

    # To the left of u, pivot on the L coefficient of edge e=v.
    for v in range(1, u):
        e = v
        a_new, a_left, _ = edge_exponents(e, H)
        assert a_left == 0, (L, H, u, "left", v, edge_exponents(e, H))
        used_edges.add(e)
        matched_vertices.add(v)

    # To the right of u, pivot on the N coefficient of edge e=v-1.
    for v in range(u + 1, L):
        e = v - 1
        a_new, a_left, _ = edge_exponents(e, H)
        assert a_new == 0, (L, H, u, "right", v, edge_exponents(e, H))
        used_edges.add(e)
        matched_vertices.add(v)

    assert matched_vertices == set(range(L)) - {u}
    assert used_edges == set(range(L - 1))

    # Propagating edge 0 through the left unit pivots gives P^A at v=u.
    A = sum(edge_exponents(e, H)[0] for e in range(u))
    k = (H - 1) // 3
    assert A == min(k, L - 1), (L, H, u, A, k)
    return u, A


def check_low_slice(L: int, H: int):
    assert 0 <= H <= 3
    # Every N coefficient is a unit, so edges c pivot vertices c+1.
    for c in range(L - 1):
        assert edge_exponents(c, H)[0] == 0
    return 0


if __name__ == "__main__":
    checked = 0
    corners = []
    for L in range(2, 25):
        for H in range(4):
            assert check_low_slice(L, H) == 0
            checked += 1
        for H in range(4, 12 * L + 1):
            u, A = check_slice(L, H)
            checked += 1
            if H % 3 == 1 and (H - 1) // 3 < L:
                corners.append((L, H, u, A))
                assert u == (H - 1) // 3
    print({"checked_slices": checked, "corner_samples": corners[:12]})
    print("PASS: unit Ferrers matching and residual P-power are exact")
