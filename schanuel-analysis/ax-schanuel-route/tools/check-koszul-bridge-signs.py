"""Exact symbolic checks for Note 1007's two-Koszul bridge."""

import sympy as sp


f1, f2, g1, g2 = sp.symbols("f1 f2 g1 g2")
a11, a12, a21, a22 = sp.symbols("a11 a12 a21 a22")


def add_term(out, state, coefficient):
    out[state] = sp.expand(out.get(state, 0) + coefficient)
    if out[state] == 0:
        del out[state]


def koszul_d(mask, values):
    """d(e_i1 wedge ... wedge e_ir), with increasing bit order."""
    out = {}
    position = 0
    for bit, value in enumerate(values):
        if mask & (1 << bit):
            sign = -1 if position % 2 else 1
            add_term(out, mask ^ (1 << bit), sign * value)
            position += 1
    return out


def total_d(state):
    left, right = state
    out = {}
    for new_left, coefficient in koszul_d(left, (f1, f2)).items():
        add_term(out, (new_left, right), coefficient)
    sign = -1 if left.bit_count() % 2 else 1
    for new_right, coefficient in koszul_d(right, (g1, g2)).items():
        add_term(out, (left, new_right), sign * coefficient)
    return out


def apply_d(linear_combination):
    out = {}
    for state, coefficient in linear_combination.items():
        for new_state, d_coefficient in total_d(state).items():
            add_term(out, new_state, coefficient * d_coefficient)
    return out


def check_totalization():
    for left in range(4):
        for right in range(4):
            first_boundary = apply_d({(left, right): 1})
            assert apply_d(first_boundary) == {}, (left, right, first_boundary)

    # e_x tensor E_u has boundary f1 E_u-g1 e_x.
    assert total_d((1, 1)) == {(0, 1): f1, (1, 0): -g1}


def target_d_degree_one(vector):
    eu, ev = vector
    return sp.expand(g1 * eu + g2 * ev)


def target_d_degree_two(coefficient):
    # Coordinates in the ordered basis (E_u,E_v).
    return (-sp.expand(g2 * coefficient), sp.expand(g1 * coefficient))


def check_comparison():
    phi_f1 = a11 * g1 + a12 * g2
    phi_f2 = a21 * g1 + a22 * g2
    assert sp.expand(target_d_degree_one((a11, a12)) - phi_f1) == 0
    assert sp.expand(target_d_degree_one((a21, a22)) - phi_f2) == 0

    determinant = a11 * a22 - a12 * a21
    left = target_d_degree_two(determinant)

    # F(f1 e_y-f2 e_x).
    right = (
        sp.expand(phi_f1 * a21 - phi_f2 * a11),
        sp.expand(phi_f1 * a22 - phi_f2 * a12),
    )
    assert tuple(sp.expand(x - y) for x, y in zip(left, right)) == (0, 0)


if __name__ == "__main__":
    check_totalization()
    check_comparison()
    print("Koszul bridge signs: exact symbolic verification passed")
