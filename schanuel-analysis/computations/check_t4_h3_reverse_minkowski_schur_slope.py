"""Tiny exact checks for the projected Schur--slope reduction."""

from fractions import Fraction
from itertools import product


def matmul(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def transpose(a):
    return [list(col) for col in zip(*a)]


def det2(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def main() -> None:
    # A=(1,1,1), so P=I-(1/3)11^t and ker_Z(A) is primitive.
    one_third = Fraction(1, 3)
    p = [
        [Fraction(int(i == j), 1) - one_third for j in range(3)]
        for i in range(3)
    ]
    assert matmul(p, p) == p
    assert transpose(p) == p

    kernel_basis = [[1, -1, 0], [0, 1, -1]]
    projected_generators = []
    for z in product(range(-1, 2), repeat=3):
        projected_generators.append(tuple(row[0] for row in matmul(p, [[v] for v in z])))

    # Every projected integer vector pairs integrally with the kernel basis.
    for xi in projected_generators:
        assert all(dot(xi, lam).denominator == 1 for lam in kernel_basis)

    # z1=e1, z2=e2 project to a basis of Lambda^*.  Its covolume squared is
    # exactly det(Z^t P Z)=1/3.
    z = [[1, 0], [0, 1], [0, 0]]
    gram = matmul(transpose(z), matmul(p, z))
    assert gram == [[Fraction(2, 3), Fraction(-1, 3)],
                    [Fraction(-1, 3), Fraction(2, 3)]]
    assert det2(gram) == Fraction(1, 3)

    # Replacing the first basis vector by twice itself creates an index-two
    # sublattice, so the squared covolume grows by 2^2.
    z_index_two = [[2, 0], [0, 1], [0, 0]]
    gram_index_two = matmul(transpose(z_index_two), matmul(p, z_index_two))
    assert det2(gram_index_two) == 4 * det2(gram)

    print("PASS: reverse-Minkowski projected Schur-slope exact checks")


if __name__ == "__main__":
    main()
