from fractions import Fraction as Q


def mm(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), Q(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def add(a, b):
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def sub(a, b):
    return [[a[i][j] - b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def eye(n):
    return [[Q(i == j) for j in range(n)] for i in range(n)]


def check_two_term(a, b):
    # C1 -> C0.  d0 has one contractible pair and one homology pair.
    d0 = [[Q(1), Q(0)], [Q(0), Q(0)]]
    delta = [[Q(0), Q(a)], [Q(b), Q(a*b)]]
    d = add(d0, delta)
    h = [[Q(1), Q(0)], [Q(0), Q(0)]]  # C0 -> C1
    i = [[Q(0)], [Q(1)]]
    p = [[Q(0), Q(1)]]

    # Sigma=(1+delta h)^(-1)delta; here delta h is square-zero after
    # conjugation by the explicit lower unipotent inverse.
    inv = [[Q(1), Q(0)], [-Q(b), Q(1)]]
    sigma = mm(inv, delta)

    i1 = sub(i, mm(h, mm(sigma, i)))
    p0 = sub(p, mm(p, mm(sigma, h)))
    dH = mm(p, mm(sigma, i))
    assert dH == [[Q(0)]]
    assert mm(d, i1) == [[Q(0)], [Q(0)]]
    assert mm(p0, d) == [[Q(0), Q(0)]]
    assert mm(p0, i) == [[Q(1)]]
    assert mm(p, i1) == [[Q(1)]]

    # The raw inclusion i is not a cycle when a != 0; i1 is corrected.
    if a:
        assert mm(d, i) != [[Q(0)], [Q(0)]]
    assert i1 == [[-Q(a)], [Q(1)]]
    assert p0 == [[-Q(b), Q(1)]]


if __name__ == "__main__":
    for a in range(-4, 5):
        for b in range(-4, 5):
            check_two_term(a, b)
    print("PASS: filtered perturbation corrects the leaking inclusion exactly")

