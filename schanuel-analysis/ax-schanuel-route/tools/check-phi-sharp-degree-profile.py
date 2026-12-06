"""Exact finite-m audit of the sharp q-degree formula for Phi_m.

The proof in Note 1738 that Delta_m divides Phi_m is an input.  For fixed
m and b, the elementary entry-degree bound below gives deg(Phi_m) <= D_m.
Consequently D_m-N_m+1 exact noncollision evaluations suffice to prove that
Phi_m/Delta_m is constant.  No floating point arithmetic is used.
"""

from fractions import Fraction
from itertools import permutations


def det_fraction(matrix):
    """Fraction-free determinant over Q."""
    n = len(matrix)
    if n == 0:
        return Fraction(1)
    a = [row[:] for row in matrix]
    sign = 1
    previous = Fraction(1)
    for k in range(n - 1):
        if a[k][k] == 0:
            pivot_row = next((i for i in range(k + 1, n) if a[i][k]), None)
            if pivot_row is None:
                return Fraction(0)
            a[k], a[pivot_row] = a[pivot_row], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j] = (a[i][j] * pivot - a[i][k] * a[k][j]) / previous
        previous = pivot
    return sign * a[-1][-1]


def inverse(matrix):
    n = len(matrix)
    a = [matrix[i][:] + [Fraction(i == j) for j in range(n)]
         for i in range(n)]
    for k in range(n):
        pivot_row = next(i for i in range(k, n) if a[i][k])
        a[k], a[pivot_row] = a[pivot_row], a[k]
        pivot = a[k][k]
        a[k] = [x / pivot for x in a[k]]
        for i in range(n):
            if i != k:
                multiplier = a[i][k]
                a[i] = [x - multiplier * y for x, y in zip(a[i], a[k])]
    return [row[n:] for row in a]


def coefficient_matrix(m, q, b):
    """Return ([z^r u^k] A(z,u))_{r,k} exactly."""
    q, b = Fraction(q), Fraction(b)
    if m == 1:
        return [[Fraction(1)]]

    # X has columns b^a v(a), while Y has columns R(a), 1 <= a < m.
    x = [[b**a * Fraction(a)**t for a in range(1, m)]
         for t in range(m)]
    y = [[Fraction(0) for _ in range(1, m)] for _ in range(m)]
    for column, a in enumerate(range(1, m)):
        for k in range(m + 1):
            lagrange = Fraction(1)
            for j in range(m + 1):
                if j != k:
                    lagrange *= Fraction(a - q - j, k - j)
            for t in range(m):
                y[t][column] += lagrange * b**k * (q + k)**t

    # det(X-uY) has u-degree at most m-1.  Recover its coefficients from
    # the m values u=0,...,m-1; this is much faster than permutation expansion.
    u_values = list(range(m))
    vandermonde = [[Fraction(u)**k for k in range(m)] for u in u_values]
    vandermonde_inverse = inverse(vandermonde)
    answer = []
    for omitted_row in range(m):
        rows = [t for t in range(m) if t != omitted_row]
        values = []
        for u in u_values:
            values.append(det_fraction([
                [x[t][a] - u * y[t][a] for a in range(m - 1)]
                for t in rows
            ]))
        polynomial = [
            sum(vandermonde_inverse[k][j] * values[j] for j in range(m))
            for k in range(m)
        ]
        cofactor_sign = -1 if (omitted_row + m - 1) % 2 else 1
        answer.append([cofactor_sign * value for value in polynomial])
    return answer


def phi(m, q, b):
    return det_fraction(coefficient_matrix(m, q, b))


def delta(m, q):
    q = Fraction(q)
    value = q ** (m * (m - 1) // 2)
    for d in range(1, m):
        exponent = (m - d + 1) * (m - d) // 2
        value *= (q*q - d*d) ** exponent
    return value


def sharp_degree(m):
    return m * (m - 1) * (2*m + 5) // 6


def entry_degree_bound(m, omitted_row, u_degree):
    """Degree from choosing u_degree entries of Y in the minor."""
    rows = [t for t in range(m) if t != omitted_row]
    return m * u_degree + sum(sorted(rows, reverse=True)[:u_degree])


def determinant_degree_bound(m):
    bounds = [[entry_degree_bound(m, r, k) for k in range(m)]
              for r in range(m)]
    return max(sum(bounds[r][p[r]] for r in range(m))
               for p in permutations(range(m)))


def polynomial_degree_from_values(values):
    """Degree from exact equally spaced values (or -1 for zero)."""
    if not any(values):
        return -1
    degree = 0
    differences = list(values)
    while len(differences) > 1:
        differences = [differences[i + 1] - differences[i]
                       for i in range(len(differences) - 1)]
        if any(differences):
            degree += 1
    return degree


def normalized_constant(m, b):
    q = Fraction(1, 2)
    b = Fraction(b)
    b_exponent = sum(a*a for a in range(1, m))
    bm1_exponent = m * (m*m - 1) // 3
    return phi(m, q, b) / (
        b**b_exponent * (b - 1)**bm1_exponent * delta(m, q)
    )


if __name__ == "__main__":
    expected_constants = [
        Fraction(1),
        -Fraction(1, 2),
        -Fraction(1, 72),
        Fraction(1, 124416),
        Fraction(1, 14929920000),
        -Fraction(1, 120932352000000000),
        -Fraction(1, 48018049696512000000000000),
    ]

    degree_profile = []
    for m in range(1, 8):
        b = Fraction(3)
        constant = normalized_constant(m, b)
        assert constant == expected_constants[m - 1]
        # Two additional b-values audit (but do not prove) the asserted
        # all-b normalization.
        assert normalized_constant(m, 2) == constant
        assert normalized_constant(m, 5) == constant

        raw_bound = determinant_degree_bound(m)
        target = sharp_degree(m)
        quotient_bound = raw_bound - target
        b_exponent = sum(a*a for a in range(1, m))
        bm1_exponent = m * (m*m - 1) // 3
        leading = constant * b**b_exponent * (b - 1)**bm1_exponent

        sampled_matrices = []
        for j in range(quotient_bound + 1):
            q = Fraction(2*j + 1, 2)
            matrix = coefficient_matrix(m, q, b)
            sampled_matrices.append(matrix)
            assert det_fraction(matrix) == leading * delta(m, q)

        # The entry profile is itself exact: the number of samples is enlarged
        # if necessary to exceed every elementary entry-degree bound.
        max_entry_bound = max(entry_degree_bound(m, r, k)
                              for r in range(m) for k in range(m))
        for j in range(len(sampled_matrices), max_entry_bound + 1):
            q = Fraction(2*j + 1, 2)
            sampled_matrices.append(coefficient_matrix(m, q, b))
        entry_profile = [
            [polynomial_degree_from_values(
                [matrix[r][k] for matrix in sampled_matrices[:
                    entry_degree_bound(m, r, k) + 1]])
             for k in range(m)]
            for r in range(m)
        ]
        predicted_entry_profile = [
            [0 if k == 0 else
             k * (2*m + 1 - 2*k) - max(0, r + k - m + 1)
             for k in range(m)]
            for r in range(m)
        ]
        assert entry_profile == predicted_entry_profile
        assert sum(k * (2*m + 1 - 2*k) for k in range(m)) == target

        degree_profile.append(target)
        print("m=", m,
              "entry degrees=", entry_profile,
              "raw/target=", (raw_bound, target),
              "C_m=", constant,
              "LC at b=3=", leading)

    assert degree_profile == [0, 3, 11, 26, 50, 85, 133]
    print("PASS: exact Phi_m q-degree profile through m=7")
