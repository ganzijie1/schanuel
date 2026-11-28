import sympy as sp


def theta(expr, x, y, z):
    return sp.diff(expr, x) + x * sp.diff(expr, y) + y * sp.diff(expr, z)


def theta_matrix(matrix, order, x, y, z):
    out = matrix
    for _ in range(order):
        out = out.applyfunc(lambda entry: sp.expand(theta(entry, x, y, z)))
    return out


def jet(matrix, height, x, y, z):
    rows, cols = matrix.shape
    out = sp.zeros(height * rows, height * cols)
    for r in range(height):
        for b in range(r + 1):
            block = sp.binomial(r, b) * theta_matrix(matrix, r - b, x, y, z)
            out[r * rows : (r + 1) * rows, b * cols : (b + 1) * cols] = block
    return out


def main():
    x, y, z = sp.symbols("x y z")

    # Hilbert--Burch: d1 is the cross product of the two columns of d2.
    d2 = sp.Matrix([[x, y], [y, z], [z, x]])
    d1 = sp.Matrix([[x * y - z**2, y * z - x**2, x * z - y**2]])
    assert (d1 * d2).applyfunc(sp.expand) == sp.zeros(1, 2)

    for height in range(1, 6):
        j1 = jet(d1, height, x, y, z)
        j2 = jet(d2, height, x, y, z)
        assert (j1 * j2).applyfunc(sp.expand) == sp.zeros(height, 2 * height)
        if height > 1:
            prev1 = jet(d1, height - 1, x, y, z)
            prev2 = jet(d2, height - 1, x, y, z)
            assert j1[: prev1.rows, : prev1.cols] == prev1
            assert j2[: prev2.rows, : prev2.cols] == prev2

    # The determinant line of one scalar differential repeats on the graded
    # jet filtration; derivative blocks are strictly lower triangular.
    f = x**2 + y + 1
    for height in range(1, 7):
        jf = jet(sp.Matrix([[f]]), height, x, y, z)
        assert sp.expand(jf.det() - f**height) == 0

    print("FIXED_GLOBAL_RESOLUTION_HASSE_DESCENT_CHECK: PASS")


if __name__ == "__main__":
    main()
