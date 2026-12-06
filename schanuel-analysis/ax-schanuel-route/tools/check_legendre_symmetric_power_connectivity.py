import sympy as sp


def raising(k):
    # Basis X^(k-j)Y^j; X*d/dY lowers j.
    matrix = sp.zeros(k + 1)
    for j in range(1, k + 1):
        matrix[j - 1, j] = j
    return matrix


def lowering(k):
    # Y*d/dX raises j.
    matrix = sp.zeros(k + 1)
    for j in range(k):
        matrix[j + 1, j] = k - j
    return matrix


for degree in range(1, 13):
    e = raising(degree)
    f = lowering(degree)
    h = e * f - f * e
    assert h.rank() >= degree  # zero may occur only at the middle weight.
    # Repeated raising/lowering reaches every basis vector from each endpoint.
    left = sp.eye(degree + 1)[:, 0]
    right = sp.eye(degree + 1)[:, degree]
    from_left = sp.Matrix.hstack(*[(f**j) * left for j in range(degree + 1)])
    from_right = sp.Matrix.hstack(*[(e**j) * right for j in range(degree + 1)])
    assert from_left.rank() == degree + 1
    assert from_right.rank() == degree + 1

print("checked sl2 weight connectivity for Sym^k, 1 <= k <= 12")

