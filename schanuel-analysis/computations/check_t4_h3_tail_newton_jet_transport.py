from math import comb, factorial


def falling(n, r):
    if r < 0 or n < r:
        return 0
    return factorial(n) // factorial(n - r)


def jet(h, j, r):
    if h < r:
        return 0
    if j == 0:
        return factorial(r) if h == r else 0
    return falling(h, r) * j ** (h - r)


def shifted_jet(q, j_minus_one, b):
    if q < b:
        return 0
    if j_minus_one == 0:
        return factorial(b) if q == b else 0
    return falling(q, b) * j_minus_one ** (q - b)


def product_derivative(m, j, a):
    # d^a(j^m), including the boundary j=0 without negative powers.
    return jet(m, j, a)


checked = 0
for d in range(1, 9):
    # Signed Pascal Newton transform is lower unitriangular.
    pascal = [[0] * d for _ in range(d)]
    for q in range(d):
        for u in range(q + 1):
            pascal[q][u] = (-1) ** (q - u) * comb(q, u)
    det = 1
    for q in range(d):
        det *= pascal[q][q]
    assert det == 1

    for m in range(0, 8):
        for j in range(0, 9):
            T = [[0] * d for _ in range(d)]
            for b in range(d):
                for r in range(b, d):
                    T[b][r] = comb(r, b) * product_derivative(m, j, r - b)

            for q in range(d):
                for r in range(d):
                    lhs = sum(
                        (-1) ** (q - u) * comb(q, u) * jet(m + u, j, r)
                        for u in range(q + 1)
                    )
                    rhs = sum(shifted_jet(q, j - 1, b) * T[b][r]
                              for b in range(d))
                    assert lhs == rhs, (d, m, j, q, r, lhs, rhs)
                    checked += 1

            if j != 0:
                triangular_det = 1
                for r in range(d):
                    triangular_det *= T[r][r]
                assert triangular_det == j ** (m * d)

print("TAIL_NEWTON_JET_TRANSPORT_CHECK: PASS")
print(f"exact_entries_checked: {checked}")
print("CROSS_NODE_MARKED_SATURATION_BOUND=OPEN")
