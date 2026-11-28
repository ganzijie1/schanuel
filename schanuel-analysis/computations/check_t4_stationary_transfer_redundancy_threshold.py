"""Exact checks for the stationary-transfer redundancy-threshold audit."""

from __future__ import annotations

from itertools import product
from math import ceil, factorial

from flint import fmpz_mat


def v2(number: int) -> int:
    result = 0
    while number and number % 2 == 0:
        result += 1
        number //= 2
    return result


def F(number: int) -> int:
    return sum(v2(factorial(i)) for i in range(number))


def explicit_minor_gain(q: int, odd_window: int, s: int) -> int:
    assert odd_window >= 3 and odd_window % 2 == 1
    old_distance = sum(
        v2(b - a)
        for a in range(odd_window)
        for b in range(a + 1, odd_window)
    )
    loads = [q - s] + [q] * (odd_window - 1) + [s]
    new_distance = sum(
        loads[a] * loads[b] * v2(b - a)
        for a in range(odd_window + 1)
        for b in range(a + 1, odd_window + 1)
    )
    assert new_distance == q * q * old_distance
    return F(q) - F(q - s) - F(s)


def jet_matrix(q: int, window: int, order: int) -> fmpz_mat:
    return fmpz_mat(
        [
            [
                0
                if h < i
                else factorial(h) // factorial(h - i) * j ** (h - i)
                for j in range(window)
                for i in range(q)
            ]
            for h in range(order)
        ]
    )


def column_basis(q: int, window: int, order: int) -> fmpz_mat:
    hnf = jet_matrix(q, window, order).transpose().hnf()
    return fmpz_mat(
        [[hnf[i, j] for j in range(order)] for i in range(order)]
    )


def endpoint_delta(q: int, window: int, order: int) -> int:
    old = column_basis(q, window, order)
    new = column_basis(q, window + 1, order)
    coordinates = new.transpose().solve(old.transpose())
    inclusion = fmpz_mat(
        [[int(coordinates[j, i]) for j in range(order)] for i in range(order)]
    )
    assert all(
        coordinates[j, i].denominator == 1
        for i in range(order)
        for j in range(order)
    )
    smith = inclusion.snf()
    return max(v2(abs(int(smith[i, i]))) for i in range(order))


def index_v2(q: int, window: int, order: int) -> int:
    basis = column_basis(q, window, order)
    return sum(v2(abs(int(basis[i, i]))) for i in range(order))


def initial_load_energy(loads: tuple[int, ...]) -> int:
    return sum(F(load) for load in loads) + sum(
        v2(b - a) * loads[a] * loads[b]
        for a in range(len(loads))
        for b in range(a + 1, len(loads))
    )


def check_linear_family() -> None:
    expected = (2, 5, 7, 11, 14, 17, 18, 23, 26, 29, 31)
    actual = []
    for q in range(2, 13):
        gain = explicit_minor_gain(q, 5, q // 2)
        delta = endpoint_delta(q, 5, 5 * q)
        assert delta >= ceil(gain / q)
        actual.append(delta)
    assert tuple(actual) == expected


def check_additive_boundary_screen() -> None:
    checked = 0
    for order in range(3, 41):
        for window in range(2, order):
            q = order + 1 - window
            assert endpoint_delta(q, window, order) == 0
            checked += 1
    assert checked == 741


def check_threefold_redundancy_screen() -> None:
    # This only records finite evidence for the conjectural active-range
    # lemma; it is deliberately small enough to remain a low-memory check.
    checked = 0
    for order in range(6, 41):
        for window in range(2, min(order, 13)):
            q = min(order, 3 * ceil(order / window))
            assert endpoint_delta(q, window, order) == 0
            checked += 1
    assert checked == 357

    # Larger selected cases quoted in the report.  Equality of the two index
    # valuations is exactly oddness of the endpoint quotient.
    for window in (5, 6, 8, 10, 12, 15):
        order = 60
        q = 3 * ceil(order / window)
        assert index_v2(q, window, order) == index_v2(
            q, window + 1, order
        )


def check_noninitial_minor_obstruction() -> None:
    q, window, order = 2, 5, 9
    matrix = jet_matrix(q, window, order)
    best_initial = min(
        initial_load_energy(loads)
        for loads in product(range(q + 1), repeat=window)
        if sum(loads) == order
    )
    assert best_initial == 14

    columns = (0, 1, 2, 3, 4, 5, 6, 7, 9)
    minor = fmpz_mat(
        [[matrix[row, column] for column in columns] for row in range(order)]
    )
    determinant = abs(int(minor.det()))
    assert determinant == (2**13) * 6075
    assert index_v2(q, window, order) == 13
    assert index_v2(q, window, order) < best_initial


if __name__ == "__main__":
    check_linear_family()
    check_additive_boundary_screen()
    check_threefold_redundancy_screen()
    check_noninitial_minor_obstruction()
    print("stationary-transfer redundancy checks: ok")
