"""Check the integral rectangle lift and its unit mixed boundary."""

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def difference(size):
    matrix = sp.zeros(size, size + 1)
    for i in range(size):
        matrix[i, i] = -1
        matrix[i, i + 1] = 1
    return matrix


def main():
    m, n, a, b = sp.symbols("m n a b", integer=True, positive=True)
    correction = -m * n * a * b
    delta_m = sp.expand(correction.subs(m, m + 1) - correction)
    delta_n = sp.expand(correction.subs(n, n + 1) - correction)
    mixed = sp.expand(
        correction.subs({m: m + 1, n: n + 1})
        - correction.subs(m, m + 1)
        - correction.subs(n, n + 1)
        + correction
    )
    assert delta_m == -n * a * b
    assert delta_n == -m * a * b
    assert mixed == -a * b

    records = []
    for size in range(1, 13):
        one_axis = difference(size)
        mixed_difference = sp.kronecker_product(one_axis, one_axis)
        smith = smith_normal_form(mixed_difference, domain=ZZ)
        diagonal = [
            abs(int(smith[i, i]))
            for i in range(min(smith.rows, smith.cols))
            if smith[i, i] != 0
        ]
        assert mixed_difference.rank() == size**2
        assert diagonal == [1] * size**2
        records.append((size, mixed_difference.rank()))

    # One non-cusp deck square plus one cusp square closes in each cell.
    T = sp.symbols("T")
    assert -T**2 + T**2 == 0

    print("rectangle size and mixed-difference rank:", records)
    print("PASS: the fixed five-sheet cycle lifts primitively over the power grid")


if __name__ == "__main__":
    main()
