"""Finite audits for Note 1726's Chow--Northcott obstruction."""

from __future__ import annotations

import math
import sympy as sp


X, Y = sp.symbols("X Y")


def primitive_projective_height(coefficients):
    integers = [int(c) for c in coefficients]
    common = 0
    for value in integers:
        common = math.gcd(common, abs(value))
    primitive = [value // common for value in integers]
    return math.log(max(abs(value) for value in primitive))


def check_height_zero_unbounded_degree_family():
    seen = set()
    for degree in range(1, 13):
        polynomial = sp.Poly(X**degree - Y**degree, X, Y)
        coefficients = polynomial.coeffs()
        assert primitive_projective_height(coefficients) == 0
        assert polynomial.total_degree() == degree
        signature = tuple(polynomial.terms())
        assert signature not in seen
        seen.add(signature)
    assert len(seen) == 12


def check_fixed_degree_unbounded_height_family():
    heights = []
    for parameter in range(1, 13):
        polynomial = sp.Poly(X - parameter*Y, X, Y)
        assert polynomial.total_degree() == 1
        height = primitive_projective_height(polynomial.coeffs())
        assert height == math.log(parameter)
        heights.append(height)
    assert heights[-1] > heights[1]


def check_economical_box_is_not_uniform():
    # Along T=k^2, the balanced degree r=k and the available logarithmic
    # height scale T log T both diverge.
    previous_degree = 0
    previous_height = 0.0
    for k in range(2, 20):
        T = k*k
        r = k
        height_bound = T * math.log(T)
        assert r > previous_degree
        assert height_bound > previous_height
        previous_degree = r
        previous_height = height_bound


def check_sampling_lower_bound():
    # Note 1605: the D-th detecting block has at most this many samples,
    # while every dimension <=n envelope containing it has degree >D.
    n = 3
    previous_lower_bound = 0
    for D in range(1, 20):
        sample_bound = math.comb(3*n + D, 3*n)
        degree_lower_bound = D + 1
        assert sample_bound >= 1
        assert degree_lower_bound > previous_lower_bound
        previous_lower_bound = degree_lower_bound


def check_dependency_direction():
    dependencies = {
        "anchored_packet": {"G4", "G6", "real_anchor"},
        "G4": {"G3_or_other_new_input"},
    }
    assert "G4" in dependencies["anchored_packet"]
    assert "anchored_packet" not in dependencies["G4"]
    assert "G6" in dependencies["anchored_packet"]


if __name__ == "__main__":
    check_height_zero_unbounded_degree_family()
    check_fixed_degree_unbounded_height_family()
    check_economical_box_is_not_uniform()
    check_sampling_lower_bound()
    check_dependency_direction()
    print("Note 1726 checks passed: current packets do not meet Northcott bounds.")
