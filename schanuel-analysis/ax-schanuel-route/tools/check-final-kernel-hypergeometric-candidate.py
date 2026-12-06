"""Exact audits for Note 1787's terminating hypergeometric candidate."""

import importlib.util
from math import factorial
from pathlib import Path

import sympy as s


def load(name):
    source = Path(__file__).with_name(name)
    spec = importlib.util.spec_from_file_location(name, source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def coefficient(n, r, k):
    return s.Rational(
        factorial(n + 1)**2 * factorial(n - 1 - r) * factorial(n + 2),
        factorial(n - 1) * factorial(n + 1 - r) * factorial(r - k)
        * factorial(n + 2 - k) * factorial(n + 1 - r + k)
        * factorial(k),
    )


def candidate(n, bb):
    return s.Matrix([
        (-1)**r * sum(coefficient(n, r, k) * bb**k
                       for k in range(r + 1))
        for r in range(n)
    ])


if __name__ == "__main__":
    layer = load("check-second-layer-orthogonal-cancellation.py")
    note1772 = load("check-cofactor-basis-primitive-ratio.py")
    note1778 = load("check-unimodular-shift-smith-layer.py")
    evaluator = note1772.load_fast_evaluator()

    # The factorial formula, its two coefficient ratios, and the
    # differential ladder are exact rational identities.
    b = s.symbols("b")
    for n in range(2, 31):
        Q = factorial(n + 2)**6
        polynomials = []
        for r in range(n):
            P = sum(coefficient(n, r, k) * b**k for k in range(r + 1))
            polynomials.append(s.Poly(P, b))
            assert all((Q * value).q == 1 for value in
                       polynomials[-1].all_coeffs())
            assert polynomials[-1].LC() == (
                s.binomial(n + 1, r)**2 / s.binomial(n - 1, r)
                * s.Rational(n + 2, n + 2 - r))
            for k in range(1, r + 1):
                assert coefficient(n, r, k) / coefficient(n, r, k - 1) \
                    == s.Rational((r-k+1)*(n+3-k),
                                  k*(n+1-r+k))
        theta = lambda expression: b * s.diff(expression, b)
        for r in range(n - 1):
            left = ((n-1-r)
                    * ((r+1)*polynomials[r+1].as_expr()
                       - theta(polynomials[r+1].as_expr())))
            right = ((n+1-r)
                     * ((n+1-r)*polynomials[r].as_expr()
                        + theta(polynomials[r].as_expr())))
            assert s.expand(left - right) == 0

    # Independent local jets.  The largest packet is run at b=3; two
    # extra anchors audit that the polynomial dependence is genuine.
    solutions = {}
    for bb, largest in ((2, 4), (3, 6), (4, 4)):
        for n in range(1, largest + 1):
            z = layer.local_collision_solution(evaluator, n + 3, bb)
            relative = s.Matrix([entry / z[1] for entry in z[1:, :]])
            assert relative == candidate(n, s.Integer(bb))
            solutions[bb, n] = z

    expected_bits = {
        2: (5, 23),
        3: (10, 31),
        4: (14, 45),
        5: (21, 65),
        6: (26, 87),
    }
    for n in range(2, 7):
        z = solutions[3, n]
        _, lower, rhs = layer.first_layer(
            note1772, note1778, evaluator, n, s.Integer(3), z)
        _, v = layer.normalized_integer_rhs(rhs)
        g = layer.gcd_list(v)
        vprimitive = v.applyfunc(lambda x: int(x) // g)
        w = layer.primitive_integer_vector(lower.inv() * v)
        Lw = lower * s.Matrix(w)
        pivot = next(i for i in range(n) if vprimitive[i])
        cc = int(Lw[pivot]) // int(vprimitive[pivot])
        assert Lw == cc * vprimitive
        observed = (max(abs(x).bit_length() for x in w),
                    abs(cc).bit_length())
        assert observed == expected_bits[n]
        print("n=", n, "h2(w),h2(c)=", observed)

    print("PASS: terminating hypergeometric final-kernel candidate through n=6")
    print("CONDITIONAL: deriving the candidate from all-n cardinal columns remains open")
