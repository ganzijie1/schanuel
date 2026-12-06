#!/usr/bin/env python3
"""Exact small-rank audit of Notes 216 and 225.

The script verifies the odd checkerboard multiplication determinants in
the pivot-normalized bases, forms det(A_0 tensor mu), and exhibits two
independent arithmetic obstructions which are invisible on associated
graded vector spaces and characteristic-zero fibres.
"""

from fractions import Fraction
from math import comb, log


def determinant(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    n = len(a)
    ans = Fraction(1)
    for j in range(n):
        pivot = next((i for i in range(j, n) if a[i][j]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            ans = -ans
        p = a[j][j]
        ans *= p
        for i in range(j + 1, n):
            q = a[i][j] / p
            for h in range(j + 1, n):
                a[i][h] -= q * a[j][h]
    return ans


def normalized_w_forms(L, parity):
    """Return top forms as dictionaries: s-exponent -> coefficient."""
    k = (L - 1) // 2
    if parity == 1:
        forms = [{0: Fraction(1)}]  # r^(L-1)
        for h in range(1, k + 1):
            # Divide by the pivot 2h, as in Note 216's normalized basis.
            forms.append(
                {
                    2 * h - 1: Fraction(1),
                    2 * h: Fraction(L - 2 * h, 2 * h),
                }
            )
        return forms
    forms = []
    for h in range(k):
        # Divide by the pivot 2h+1.
        forms.append(
            {
                2 * h: Fraction(1),
                2 * h + 1: Fraction(L - 2 * h - 1, 2 * h + 1),
            }
        )
    forms.append({2 * k: Fraction(1)})
    return forms


def multiplication_matrix(L, parity):
    forms = normalized_w_forms(L, parity)
    columns = []
    for form in forms:
        columns.append({a + 1: c for a, c in form.items()})  # multiply by s
        columns.append(dict(form))  # multiply by r
    return [
        [columns[j].get(i, Fraction(0)) for j in range(L + 1)]
        for i in range(L + 1)
    ]


def rational_height(q):
    q = Fraction(q)
    return log(max(abs(q.numerator), q.denominator)) if q else 0.0


print("L parity det(mu) predicted det(A0 tensor mu) height")
for L in (3, 5, 7, 9, 11):
    k = (L - 1) // 2
    for parity in (0, 1):
        det_mu = determinant(multiplication_matrix(L, parity))
        if parity == 0:
            predicted_abs = Fraction(1)
        else:
            predicted_abs = Fraction(comb(2 * k, k), 4**k) ** 2
        assert abs(det_mu) == predicted_abs
        # det(A tensor B)=det(A)^dim(B) det(B)^dim(A), det(A0)=2.
        det_normal = Fraction(2 ** (L + 1)) * det_mu**2
        print(
            L,
            parity,
            str(det_mu),
            str(predicted_abs),
            str(det_normal),
            f"{rational_height(det_normal):.6f}",
        )

# Give V=Qe0+Qe1 the increasing filtration F_0=<e0>, F_1=V.
# B_M preserves it and gr(B_M)=I, because e1 -> M e0+e1 has the same
# degree-one class as e1.  Nevertheless every displayed correction has
# logarithmic height log M.
for M in (2, 10**6, 10**30):
    B = [[1, M], [0, 1]]
    assert determinant(B) == 1
    print("same_gr_I", M, "det", determinant(B), "correction_height", log(M))

# A characteristic-zero fibre isomorphism does not see integral cokernel.
for m in (2, 101, 10**12 + 39):
    C = [[1, 0], [0, m]]
    assert determinant(C) == m
    print("Q_fibre_iso", m, "integral_cokernel_order", m, "log_index", log(m))

print("PASS: principal small-rank determinants hold; height/saturation do not follow.")
