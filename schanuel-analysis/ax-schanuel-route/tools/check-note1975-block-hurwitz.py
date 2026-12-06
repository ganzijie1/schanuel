#!/usr/bin/env python3
"""Exact symbolic checks for Note 1975's d=4 block/Hurwitz identities."""

import sympy as sp
import runpy
from pathlib import Path


def check_hurwitz_minors_and_positive_block_certificate():
    C0, C1, C2, C3, C4 = sp.symbols("C0:5")
    hurwitz = sp.Matrix([
        [C3, C1, 0, 0],
        [C4, C2, C0, 0],
        [0, C3, C1, 0],
        [0, C4, C2, C0],
    ])
    assert hurwitz[:2, :2].det() == C3 * C2 - C4 * C1
    assert sp.expand(hurwitz[:3, :3].det()) == (
        C3 * C2 * C1 - C4 * C1 ** 2 - C3 ** 2 * C0)

    p, q, r, s = sp.symbols("p q r s")
    coefficients = [1, p + r, q + s + p*r, p*s + q*r, q*s]
    H2 = sp.expand(coefficients[3] * coefficients[2]
                   - coefficients[4] * coefficients[1])
    H3 = sp.expand(coefficients[3] * coefficients[2] * coefficients[1]
                   - coefficients[4] * coefficients[1] ** 2
                   - coefficients[3] ** 2)
    assert sp.expand(H2 - (p**2*r*s + p*q*r**2 + p*s**2 + q**2*r)) == 0
    assert sp.expand(H3 - p*r*((q-s)**2 + p**2*s + p*r*(q+s) + q*r**2)) == 0


def check_desnanot_jacobi_hankel_identity():
    # Generic numeric-polynomial audit avoids assuming the target signs.
    t = sp.symbols("t")
    moments = [
        2 + 3*t, -5 + 7*t, 11 + 13*t, -17 + 19*t,
        23 + 29*t, -31 + 37*t, 41 + 43*t,
    ]

    def D(order, shift):
        return sp.Matrix(order, order,
                         lambda i, j: moments[i + j + shift]).det()

    identity = sp.expand(D(4, 0) * D(2, 2)
                         - D(3, 0) * D(3, 2) + D(3, 1) ** 2)
    assert identity == 0


def check_positive_coefficients_do_not_imply_hurwitz():
    # All polynomial coefficients are positive, but the second Hurwitz
    # minor is negative.
    C0, C1, C2, C3, C4 = 1, 1, 1, 1, 100
    assert all(value > 0 for value in (C0, C1, C2, C3, C4))
    assert C3 * C2 - C4 * C1 == -99


def convolve(left, right):
    out = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        if x:
            for j, y in enumerate(right):
                if y:
                    out[i + j] += x * y
    return out


def subtract(*terms):
    """First polynomial minus all later ascending coefficient vectors."""
    out = list(terms[0])
    for term in terms[1:]:
        if len(out) < len(term):
            out.extend([0] * (len(term) - len(out)))
        for i, value in enumerate(term):
            out[i] -= value
    return out


def check_target_hurwitz_coefficient_evidence():
    neighbor = Path(__file__).with_name("check-note1974-adjacent-mixture-ray.py")
    mixture_determinant = runpy.run_path(str(neighbor))["mixture_determinant"]
    for n in range(4, 31):
        C = mixture_determinant(n, 4)
        H2 = subtract(convolve(C[3], C[2]), convolve(C[4], C[1]))
        H3 = subtract(convolve(convolve(C[3], C[2]), C[1]),
                      convolve(C[4], convolve(C[1], C[1])),
                      convolve(convolve(C[3], C[3]), C[0]))
        assert min(value for value in H2 if value) > 0
        assert min(value for value in H3 if value) > 0


if __name__ == "__main__":
    check_hurwitz_minors_and_positive_block_certificate()
    check_desnanot_jacobi_hankel_identity()
    check_positive_coefficients_do_not_imply_hurwitz()
    check_target_hurwitz_coefficient_evidence()
    print("Note 1975 block-Hurwitz audit: PASS")
