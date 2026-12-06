import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            out[i + j] += u * v
    return out


def companion_product(xs, ys):
    n = len(xs)
    f, g = [1], [1]
    for x in xs:
        f = mul(f, [-x, 1])
    for y in ys:
        g = mul(g, [1, -y])

    a = sp.zeros(n)
    for k in range(n):
        col = [0] * k + g
        for degree in range(len(col) - 1, n - 1, -1):
            lead = col[degree]
            for j, coefficient in enumerate(f):
                col[degree - n + j] -= lead * coefficient
        a[:, k] = sp.Matrix(col[:n])
    return a


def smith_factors(a):
    d = smith_normal_form(a, domain=ZZ)
    return [abs(int(d[i, i])) for i in range(d.rows)]


def vandermonde(nodes):
    return sp.prod(
        abs(nodes[j] - nodes[i])
        for i in range(len(nodes))
        for j in range(i + 1, len(nodes))
    )


def main():
    a = companion_product([2, 3, 4, 5], [101, 201, 301, 401])
    factors = smith_factors(a)
    assert sp.prod(factors[:-2]) == 21
    assert vandermonde([2, 3, 4, 5]) == 12

    xs, ys = [102, 51, 34], [1, 2, 3]
    a = companion_product(xs, ys)
    factors = smith_factors(a)
    assert factors == [101, 505, 21015976858800]
    assert all(int(entry) % 101 == 0 for entry in a)
    assert vandermonde(ys) == 2

    # Verify the Newton-basis bidiagonal coefficients in (2377.2).
    t = sp.symbols("t")
    for r in range(0, 7):
        nr = sp.prod(t - 2**i for i in range(1, r + 1))
        nr1 = nr * (t - 2 ** (r + 1))
        for j in range(1, 7):
            lhs = sp.expand((1 - 3**j * t) * nr)
            rhs = sp.expand((1 - 2 ** (r + 1) * 3**j) * nr - 3**j * nr1)
            assert lhs == rhs

    print("note 2377 checks passed")


if __name__ == "__main__":
    main()
