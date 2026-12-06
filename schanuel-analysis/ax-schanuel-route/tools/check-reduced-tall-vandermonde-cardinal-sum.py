"""Exact audits for Note 1789's determinant-free cardinal sums."""

import importlib.util
from fractions import Fraction
from itertools import combinations, product
from math import factorial
from pathlib import Path

import sympy as s


def load(name):
    source = Path(__file__).with_name(name)
    spec = importlib.util.spec_from_file_location(name, source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def cardinal(m, h, x):
    value = s.Integer(1)
    for j in range(m + 1):
        if j != h:
            value *= s.Rational(1, h - j) * (x - j)
    return s.expand(value)


def vandermonde(nodes):
    return s.prod(nodes[j] - nodes[i]
                  for i in range(len(nodes))
                  for j in range(i + 1, len(nodes)))


def elementary(nodes, degree):
    if degree == 0:
        return s.Integer(1)
    return sum(s.prod(nodes[i] for i in choice)
               for choice in combinations(range(len(nodes)), degree))


def finite_coefficient(m, k, r, q, b):
    """The selection--cardinal--Vandermonde sum for [u^k z^r]A."""
    columns = tuple(range(1, m))
    total = s.Integer(0)
    for selected in combinations(columns, k):
        selected = set(selected)
        for image in product(range(m + 1), repeat=k):
            phi = dict(zip(sorted(selected), image))
            nodes, weight = [], s.Integer(1)
            for a in columns:
                if a in selected:
                    h = phi[a]
                    nodes.append(q + h)
                    weight *= cardinal(m, h, a - q) * b**h
                else:
                    nodes.append(s.Integer(a))
                    weight *= b**a
            total += (weight * vandermonde(nodes)
                      * elementary(nodes, m - 1 - r))
    return s.expand((-1)**(k + m - 1 - r) * total)


def candidate(n, bb):
    answer = []
    for r in range(n):
        polynomial = s.Integer(0)
        for k in range(r + 1):
            coefficient = s.Rational(
                factorial(n + 1)**2 * factorial(n - 1 - r)
                * factorial(n + 2),
                factorial(n - 1) * factorial(n + 1 - r)
                * factorial(r - k) * factorial(n + 2 - k)
                * factorial(n + 1 - r + k) * factorial(k))
            polynomial += coefficient * bb**k
        answer.append((-1)**r * polynomial)
    return s.Matrix(answer)


if __name__ == "__main__":
    evaluator = load("check-phi-sharp-degree-profile.py")

    # The negative-node interpolation remainder is a finite binomial sum.
    b = s.symbols("b")
    for m in range(3, 10):
        for ss in range(1, 8):
            interpolation = sum(cardinal(m, h, -ss) * b**h
                                for h in range(m + 1))
            closed = s.binomial(ss + m, m) * s.hyper(
                [-m, ss], [ss + 1], b)
            assert s.expand_func(closed).expand() == s.expand(interpolation)
            remainder = (1 - b**ss * interpolation
                         - (1-b)**(m+1) * sum(
                             s.binomial(m+j, m) * b**j
                             for j in range(ss)))
            assert s.expand(remainder) == 0

    # Exact filtered interpolation error used in Note 1798.  If x=a-d,
    # the t-th component of b^(-d)B_a has no e=(b-1) coefficient below
    # m+1-t, and its first coefficient is the interpolation-error product.
    for m in range(3, 10):
        d = m - 2
        for a in range(1, m-2):
            x = a-d
            nodal_product = s.prod(x-h for h in range(m+1))
            for t in range(m):
                first = m+1-t
                def error_coefficient(j):
                    return (s.binomial(x, j) * a**t
                            - sum(cardinal(m, h, x) * s.binomial(h, j)
                                  * (d+h)**t for h in range(m+1)))
                assert all(s.simplify(error_coefficient(j)) == 0
                           for j in range(first))
                assert s.simplify(error_coefficient(first)
                                  - nodal_product/s.factorial(first)) == 0

    # Universal b=1 specialization.  Cardinal reproduction makes every
    # R_q(a)=v(a), so A(z,u;q)=(1-u)^(m-1)G_m(z).  The only nonzero B0
    # entry is then the last row at node 0; H1 is identically zero.  The
    # candidate has zero node-0 coordinate, hence U=Y=0.  We audit the
    # closed polynomial formula without computing any additional q-jets.
    z, u = s.symbols("z u")
    for m in range(3, 10):
        n = m - 3
        fixed_vandermonde = s.prod(
            j-i for i in range(1, m) for j in range(i+1, m))
        G = s.expand(fixed_vandermonde
                     * s.prod(z-a for a in range(1, m)))
        determinant = s.expand((1-u)**(m-1) * G)
        for ell in range(m-1):
            assert s.diff(determinant, u, ell).subs(u, 1) == 0
        terminal = s.expand(s.diff(determinant, u, m-1).subs(u, 1))
        assert terminal == (-1)**(m-1) * factorial(m-1) * G
        nodes = [m-2, m-1] + list(range(n+1))
        evaluations = [s.expand(terminal.subs(z, node)) for node in nodes]
        assert evaluations[:2] == [0, 0]
        assert evaluations[2] != 0
        assert evaluations[3:] == [0] * n
        W_at_one = s.Matrix([0] + list(candidate(n, s.Integer(1))))
        D_at_one = s.zeros(n+1)
        D_at_one[n, 0] = evaluations[2]
        assert D_at_one * W_at_one == s.zeros(n+1, 1)

    # Compare the determinant-free sum with the independent fast evaluator.
    # Rational q tests derivatives' underlying polynomial, not just collisions.
    for m in range(2, 6):
        for qq, bb in ((Fraction(2, 3), 2), (Fraction(5, 2), 3)):
            raw = evaluator.coefficient_matrix(m, qq, bb)
            for r in range(m):
                for k in range(m):
                    actual = finite_coefficient(
                        m, k, r, s.Rational(qq.numerator, qq.denominator),
                        s.Integer(bb))
                    assert actual == s.Rational(
                        raw[r][k].numerator, raw[r][k].denominator)

    # The explicit wedge U ^ Y vanishes at exact anchors.  This checks the
    # final identity in its reduced-tall form without using D^{-1}.
    note1772 = load("check-cofactor-basis-primitive-ratio.py")
    fast = note1772.load_fast_evaluator()
    for bb, largest in ((2, 4), (3, 6), (4, 4)):
        for n in range(1, largest + 1):
            m = n + 3
            d = m - 2
            degrees = [[0 if k == 0 else
                        k * (2*m + 1 - 2*k)
                        - max(0, r+k-m+1)
                        for r in range(m)] for k in range(m)]
            largest_degree = max(max(row) for row in degrees)
            samples = [fast.coefficient_matrix(m, d+j, bb)
                       for j in range(largest_degree + 1)]
            weights = {}
            from sympy.calculus.finite_diff import finite_diff_weights

            def jet(k, r, order):
                key = degrees[k][r], order
                if key not in weights:
                    derivative = finite_diff_weights(
                        order, list(range(key[0]+1)), 0)[order][-1]
                    weights[key] = [s.Rational(x, factorial(order))
                                    for x in derivative]
                return sum(weights[key][j]
                           * s.Rational(samples[j][r][k].numerator,
                                        samples[j][r][k].denominator)
                           for j in range(key[0]+1))

            H0, H1 = s.zeros(m), s.zeros(m)
            for ell in range(m):
                p = max(2-ell, 0)
                for r in range(m):
                    for k in range(ell, m):
                        multiplier = (factorial(k)//factorial(k-ell)
                                      * bb**(d*(k-ell)))
                        H0[ell, r] += multiplier * jet(k, r, p)
                        H1[ell, r] += multiplier * jet(k, r, p+1)
            order = [d, d+1] + list(range(d))
            Q = s.Matrix([[node**r for node in order]
                          for r in range(m)])
            B0, B1 = H0*Q, H1*Q
            A, D = B0[:2, :2], B0[2:, 2:]
            Y = B1[2:, :2] * A.adjugate()[:, 0]
            W = s.Matrix([0] + list(candidate(n, s.Integer(bb))))
            U = D * W
            assert all(s.expand(U[j]*Y[0] - U[0]*Y[j]) == 0
                       for j in range(1, n+1))
            assert U != s.zeros(n+1, 1) and Y != s.zeros(n+1, 1)

    print("PASS: finite sums, b=1 all-size formula audit, and wedge through n=6")
    print("OPEN: prove the displayed wedge identity for every n and symbolic b")
