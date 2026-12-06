"""Exact audits for Note 1784: the second orthogonal Smith layer.

The collision jet is recovered locally from exact equally spaced values; no
symbolic q-polynomial is constructed.  All arithmetic below is over Z or Q.
"""

import importlib.util
from fractions import Fraction
from functools import reduce
from math import factorial, gcd
from pathlib import Path

import sympy as s
from sympy.calculus.finite_diff import finite_diff_weights


def load_checker(name):
    source = Path(__file__).with_name(name)
    spec = importlib.util.spec_from_file_location(name, source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def gcd_list(values):
    return reduce(gcd, (abs(int(x)) for x in values), 0)


def xgcd(a, b):
    """Return positive g and x,y with ax+by=g."""
    old_r, r = int(a), int(b)
    old_s, ss, old_t, tt = 1, 0, 0, 1
    while r:
        quotient = old_r // r
        old_r, r = r, old_r - quotient * r
        old_s, ss = ss, old_s - quotient * ss
        old_t, tt = tt, old_t - quotient * tt
    if old_r < 0:
        old_r, old_s, old_t = -old_r, -old_s, -old_t
    return old_r, old_s, old_t


def row_completion(row):
    """Return V unimodular with row*V=(gcd(row),0,...,0)."""
    row = [int(x) for x in row]
    size = len(row)
    V = s.eye(size)
    current = s.Matrix([row])
    for column in range(1, size):
        aa, bb = int(current[0, 0]), int(current[0, column])
        gg, xx, yy = xgcd(aa, bb)
        Q = s.eye(size)
        Q[0, 0], Q[column, 0] = xx, yy
        Q[0, column], Q[column, column] = -bb // gg, aa // gg
        V = V * Q
        current = current * Q
    assert abs(int(current[0, 0])) == gcd_list(row)
    if current[0, 0] < 0:
        sign = s.eye(size)
        sign[0, 0] = -1
        V = V * sign
        current = current * sign
    assert current == s.Matrix([[gcd_list(row)] + [0] * (size - 1)])
    assert abs(int(V.det())) == 1
    return V


def normalized_integer_rhs(rhs):
    q = s.ilcm(*[int(s.denom(x)) for x in rhs])
    v = (q * rhs).applyfunc(int)
    common = gcd_list([q] + list(v))
    return int(q // common), v.applyfunc(lambda x: int(x) // common)


def weighted_content(matrix, q, v):
    coordinates = [int(q) * int(matrix.det())]
    for column in range(matrix.cols):
        replaced = matrix.copy()
        replaced[:, column] = v
        coordinates.append(int(replaced.det()))
    return gcd_list(coordinates)


def taylor_weights(degree, order):
    nodes = list(range(degree + 1))
    derivative = finite_diff_weights(order, nodes, 0)[order][-1]
    return [Fraction(int(s.numer(x)), int(s.denom(x)) * factorial(order))
            for x in derivative]


def local_collision_solution(evaluator, m, bb):
    """Compute D^{-1}L_1A^{-1}e_0 from local q-jets at d=m-2."""
    d = m - 2
    degrees = [[0 if k == 0 else
                k * (2*m + 1 - 2*k) - max(0, r + k - m + 1)
                for r in range(m)] for k in range(m)]
    largest = max(max(row) for row in degrees)
    samples = [evaluator.coefficient_matrix(m, d + j, int(bb))
               for j in range(largest + 1)]
    weight_cache = {}

    def coefficient(k, r, order):
        degree = degrees[k][r]
        key = degree, order
        if key not in weight_cache:
            weight_cache[key] = taylor_weights(degree, order)
        return sum(weight_cache[key][j] * samples[j][r][k]
                   for j in range(degree + 1))

    H0, H1 = s.zeros(m), s.zeros(m)
    for ell in range(m):
        vanishing = max(2 - ell, 0)
        for r in range(m):
            for k in range(ell, m):
                multiplier = (factorial(k) // factorial(k - ell)
                              * int(bb)**(d * (k - ell)))
                H0[ell, r] += multiplier * s.Rational(
                    coefficient(k, r, vanishing).numerator,
                    coefficient(k, r, vanishing).denominator)
                H1[ell, r] += multiplier * s.Rational(
                    coefficient(k, r, vanishing + 1).numerator,
                    coefficient(k, r, vanishing + 1).denominator)

    order = [d, d + 1] + list(range(d))
    Q = s.Matrix([[node**r for node in order] for r in range(m)])
    B0, B1 = H0 * Q, H1 * Q
    A, D = B0[:2, :2], B0[2:, 2:]
    leakage = B1[2:, :2] * A.inv()[:, 0]
    return D.inv() * leakage


def first_layer(note1772, note1778, evaluator, n, bb, z):
    m, d = n + 3, n + 1
    _, G = note1772.full_lower_block(evaluator, m, bb)
    T, U, K = note1778.transforms(G, n, bb)
    E = s.Matrix([[node**degree for node in range(n + 1)]
                  for degree in range(n + 1)])
    W = s.diag(*[(node-d)*(node-d-1) for node in range(n + 1)])
    xprime = U.inv() * E * W * z
    rhs = K * xprime
    assert rhs[0] == 0

    content = gcd_list(K.row(0))
    primitive = [int(x) // content for x in K.row(0)]
    assert primitive[-1] == 1
    order = [n] + list(range(n))
    P = s.zeros(n + 1)
    for new, old in enumerate(order):
        P[old, new] = 1
    moved = K * P
    clear = s.eye(n + 1)
    moved_primitive = [int(x) // content for x in moved.row(0)]
    for column in range(1, n + 1):
        clear[0, column] = -moved_primitive[column]
    reduced = moved * clear
    assert reduced[0, :] == s.Matrix([[content] + [0] * n])
    return xprime, reduced[1:, 1:], rhs[1:, :]


def short_relation(v):
    """An exact LLL-short relation; enough for the finite audit."""
    size = v.rows
    pivot = next(i for i, value in enumerate(v) if value)
    permutation = [pivot] + [i for i in range(size) if i != pivot]
    vp = [int(v[i]) for i in permutation]
    rows = []
    for i in range(1, size):
        gg = gcd(abs(vp[0]), abs(vp[i]))
        row = [0] * size
        row[0], row[i] = vp[i] // gg, -vp[0] // gg
        rows.append(row)
    shortened = s.Matrix(rows).lll()
    relation_p = [int(x) for x in shortened.row(0)]
    relation = [0] * size
    for i, old in enumerate(permutation):
        relation[old] = relation_p[i]
    common = gcd_list(relation)
    relation = [x // common for x in relation]
    assert sum(relation[i] * int(v[i]) for i in range(size)) == 0
    return relation


def primitive_integer_vector(vector):
    denominator = s.ilcm(*[int(s.denom(x)) for x in vector])
    integral = [int(denominator * x) for x in vector]
    common = gcd_list(integral)
    integral = [x // common for x in integral]
    first = next(x for x in integral if x)
    return [-x for x in integral] if first < 0 else integral


if __name__ == "__main__":
    note1772 = load_checker("check-cofactor-basis-primitive-ratio.py")
    note1778 = load_checker("check-unimodular-shift-smith-layer.py")
    evaluator = note1772.load_fast_evaluator()
    bb = s.Integer(3)

    relative = {
        1: [0, 1],
        2: [0, -s.Rational(1, 45), 1],
        3: [0, s.Rational(1, 936), -s.Rational(19, 468), 1],
        4: [0, -s.Rational(1, 14050), s.Rational(23, 8430),
            -s.Rational(47, 843), 1],
        5: [0, s.Rational(1, 176625), -s.Rational(9, 39250),
            s.Rational(11, 2355), -s.Rational(2414, 35325), 1],
        6: [0, -s.Rational(1, 1989351), s.Rational(31, 1420965),
            -s.Rational(21, 45110), s.Rational(545, 81198),
            -s.Rational(3203, 40599), 1],
    }
    last = {
        1: -s.Rational(1, 995328),
        2: -s.Rational(25, 330225942528),
        3: -s.Rational(13, 246512345193381888),
        4: -s.Rational(1967, 5087798221017014024540258304),
        5: -s.Rational(
            157, 5469150269946696337819014714580008960),
        6: -s.Rational(
            4511, 225756912840051678809511253250310545310335631360000),
    }
    expected_denominator = {
        1: 2**11 * 3**5,
        2: 2**23 * 3**10,
        3: 2**35 * 3**16,
        4: 2**52 * 3**24 * 5,
        5: 2**68 * 3**33 * 5**3,
        6: 2**92 * 3**42 * 5**4 * 7,
    }
    expected_height = {1: 19, 2: 39, 3: 61, 4: 93, 5: 128, 6: 171}
    expected_layer_bits = {
        2: (7, 28, 5, 5),
        3: (13, 37, 22, 34),
        4: (21, 54, 37, 93),
        5: (26, 66, 64, 220),
        6: (34, 91, 88, 395),
    }

    for n in range(1, 7):
        local = local_collision_solution(evaluator, n + 3, bb)
        z = s.Matrix([entry * last[n] for entry in relative[n]])
        assert local == z
        xprime, lower, lower_rhs = first_layer(
            note1772, note1778, evaluator, n, bb, z)

        qx, vx = normalized_integer_rhs(xprime)
        assert qx == expected_denominator[n]
        assert max(abs(int(x)).bit_length() for x in [qx] + list(vx)) \
            == expected_height[n]

        if n == 1:
            continue
        q, v = normalized_integer_rhs(lower_rhs)
        lam = short_relation(v)
        row = s.Matrix([lam]) * lower
        C2 = gcd_list(row)
        primitive = [int(x) // C2 for x in row]
        V = row_completion(primitive)
        Vlam = row_completion(lam)
        U = Vlam.inv()
        assert list(U.row(0)) == lam
        block = U * lower * V
        transformed_rhs = U * v
        assert block[0, 0] == C2
        assert block[0, 1:] == s.zeros(1, n - 1)
        assert transformed_rhs[0] == 0
        lower2 = block[1:, 1:]
        v2 = transformed_rhs[1:, :]
        assert weighted_content(lower, q, v) == \
            abs(C2) * weighted_content(lower2, q, v2)

        # Collapse the full orthogonal lattice at once.  This verifies the
        # exact identity, while exposing that the last column is precisely
        # the primitive direction of lower^{-1}v.
        g = gcd_list(v)
        vprimitive = [int(x) // g for x in v]
        right_v = row_completion(vprimitive)
        row_order = list(range(1, n)) + [0]
        J = s.zeros(n)
        for new, old in enumerate(row_order):
            J[new, old] = 1
        Ufull = J * right_v.T
        assert Ufull * v == s.Matrix([0] * (n - 1) + [g])
        top = (Ufull * lower)[:n-1, :]
        kernel = primitive_integer_vector(top.nullspace()[0])
        kernel_completion = row_completion(kernel)
        Vfirst = kernel_completion.inv().T
        column_order = list(range(1, n)) + [0]
        P = s.zeros(n)
        for new, old in enumerate(column_order):
            P[old, new] = 1
        Vfull = Vfirst * P
        collapsed = Ufull * lower * Vfull
        assert collapsed[:n-1, n-1] == s.zeros(n - 1, 1)
        H = collapsed[:n-1, :n-1]
        cc = int(collapsed[n-1, n-1])
        detH = int(H.det())
        collapsed_v = Ufull * v
        coordinates = [q * int(collapsed.det())]
        for column in range(n):
            replaced = collapsed.copy()
            replaced[:, column] = collapsed_v
            coordinates.append(int(replaced.det()))
        assert coordinates[1:n] == [0] * (n - 1)
        assert coordinates[n] == detH * g
        assert coordinates[0] == q * detH * cc
        assert weighted_content(lower, q, v) == \
            abs(detH) * gcd(abs(q * cc), g)
        solution_direction = primitive_integer_vector(lower.inv() * v)
        assert kernel == solution_direction

        observed = (
            max(abs(x).bit_length() for x in lam),
            abs(C2).bit_length(),
            max(abs(x).bit_length() for x in primitive),
            max(abs(int(x)).bit_length() for x in V),
        )
        print("n=", n, "lambda=", lam, "C2=", C2,
              "second-layer bits=", observed)
        assert observed == expected_layer_bits[n]

    print("PASS: local jets, second cancellation, and simultaneous collapse through n=6")
