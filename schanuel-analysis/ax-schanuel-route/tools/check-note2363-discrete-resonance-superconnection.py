"""Check the discrete Taylor/commutator data of the resonance multiplier."""

import sympy as sp


def difference(size):
    matrix = sp.zeros(size, size + 1)
    for i in range(size):
        matrix[i, i] = -1
        matrix[i, i + 1] = 1
    return matrix


def right_endpoint(size):
    matrix = sp.zeros(size, size + 1)
    for i in range(size):
        matrix[i, i + 1] = 1
    return matrix


def main():
    x, y, q, r = sp.symbols("x y q r")
    w00 = x * y - 1
    w10 = q * x * y - 1
    w01 = x * r * y - 1
    w11 = q * x * r * y - 1
    dx = sp.expand(w10 - w00)
    dy = sp.expand(w01 - w00)
    mixed = sp.expand(w11 - w10 - w01 + w00)
    assert sp.expand(dx - (q - 1) * x * y) == 0
    assert sp.expand(dy - (r - 1) * x * y) == 0
    assert sp.expand(mixed - (q - 1) * (r - 1) * x * y) == 0

    # Finite one-axis commutator: Delta M_W - M_left Delta = M_DeltaW S_right.
    for base, size in ((2, 5), (3, 4)):
        nodes = [base**i for i in range(1, size + 2)]
        parameter = 11
        weights = [node * parameter - 1 for node in nodes]
        delta = difference(size)
        shift = right_endpoint(size)
        left_weights = sp.diag(*weights[:-1])
        weight_operator = sp.diag(*weights)
        edge_difference = sp.diag(*(weights[i + 1] - weights[i] for i in range(size)))
        assert delta * weight_operator - left_weights * delta == edge_difference * shift

    # The two first differences have the same mixed boundary.
    for m in range(1, 6):
        for n in range(1, 6):
            w = lambda i, j: 2**i * 3**j - 1
            dx0 = w(m + 1, n) - w(m, n)
            dx1 = w(m + 1, n + 1) - w(m, n + 1)
            dy0 = w(m, n + 1) - w(m, n)
            dy1 = w(m + 1, n + 1) - w(m + 1, n)
            assert dx1 - dx0 == dy1 - dy0
            assert dx1 - dx0 == 2 * 2**m * 3**n

    print("symbolic long-step mixed difference = (q-1)(r-1)xy")
    print("finite commutator identity checked on base-2 and base-3 axes")
    print("cubical edge compatibility checked on a 5-by-5 exponent range")
    print("PASS: resonance multiplication has an exact two-edge plus mixed-curvature lift")


if __name__ == "__main__":
    main()
