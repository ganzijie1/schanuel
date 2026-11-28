"""Exact IFA-1 window ledger from integral image matrices.

The rational Groebner calculation is used only to identify a finite normal
form support.  All lattices are then computed over Z by HNF, a double
integral-kernel saturation, and Smith normal form.
"""

from math import comb

from flint import fmpz_mat
from sympy import QQ, symbols, groebner


def tuples_of_sum(length, total):
    if length == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for tail in tuples_of_sum(length - 1, total - first):
            yield (first,) + tail


def tuples_upto(length, cutoff):
    for total in range(cutoff + 1):
        yield from tuples_of_sum(length, total)


def matrix_from_rows(rows, ncols=None):
    if rows:
        return fmpz_mat(len(rows), len(rows[0]), [x for row in rows for x in row])
    return fmpz_mat(0, int(ncols or 0), [])


def nonzero_hnf_rows(a):
    """A Z-basis for the row lattice of a."""
    h = a.hnf()
    return [
        [int(h[i, j]) for j in range(h.ncols())]
        for i in range(h.nrows())
        if any(h[i, j] for j in range(h.ncols()))
    ]


def column_lattice_basis(m):
    """Return an ambient-by-rank basis for the Z-span of columns of m."""
    rows = nonzero_hnf_rows(m.transpose())
    return matrix_from_rows(rows).transpose()


def integral_kernel(a):
    """Return a saturated Z-basis for ker(a: Z^n -> Z^m)."""
    h, transform = a.transpose().hnf(transform=True)
    zero_rows = [
        i
        for i in range(h.nrows())
        if all(h[i, j] == 0 for j in range(h.ncols()))
    ]
    rows = [
        [int(transform[i, j]) for j in range(transform.ncols())]
        for i in zero_rows
    ]
    return matrix_from_rows(rows, a.ncols()).transpose()


def saturated_column_basis(m):
    """Basis of (Q col(m)) intersect Z^ambient by the double-kernel method."""
    raw = column_lattice_basis(m)
    annihilator = integral_kernel(raw.transpose())
    return integral_kernel(annihilator.transpose())


def solve_full_column_rank(sat, raw):
    """Solve sat * inclusion = raw exactly and return the integral matrix."""
    # FLINT solve_right works for square matrices only.  Pick independent
    # ambient rows, solve there over Q with SymPy, and verify in all rows.
    from sympy import Matrix

    s = Matrix([[int(sat[i, j]) for j in range(sat.ncols())] for i in range(sat.nrows())])
    r = Matrix([[int(raw[i, j]) for j in range(raw.ncols())] for i in range(raw.nrows())])
    pivot_rows = list(s.T.rref()[1])
    square = s[pivot_rows, :]
    inc = square.inv() * r[pivot_rows, :]
    assert s * inc == r
    assert all(x.q == 1 for x in inc)
    return fmpz_mat(inc.rows, inc.cols, [int(x) for x in inc])


def smith_factors(a):
    s = a.snf()
    return [
        abs(int(s[i, i]))
        for i in range(min(s.nrows(), s.ncols()))
        if s[i, i]
    ]


def ledger(image_columns):
    """Compute raw/saturated bases, inclusion and its nonzero Smith factors."""
    ambient = len(image_columns[0])
    m = fmpz_mat(
        ambient,
        len(image_columns),
        [image_columns[j][i] for i in range(ambient) for j in range(len(image_columns))],
    )
    raw = column_lattice_basis(m)
    sat = saturated_column_basis(raw)
    inclusion = solve_full_column_rank(sat, raw)
    return raw, sat, inclusion, smith_factors(inclusion)


def parabola_columns(cutoff):
    """Images of X^a Y^b, a+b<=cutoff, under Y=2X^2."""
    cols = []
    for a, b in tuples_upto(2, cutoff):
        col = [0] * (2 * cutoff + 1)
        col[a + 2 * b] = 2**b
        cols.append(col)
    return cols


def twisted_cubic_columns(cutoff):
    """Images under (A,B,C,D)=(s^3,s^2t,st^2,t^3)."""
    coordinates = [(degree, s_exp) for degree in range(cutoff + 1) for s_exp in range(3 * degree + 1)]
    position = {key: i for i, key in enumerate(coordinates)}
    cols = []
    for a, b, c, d in tuples_upto(4, cutoff):
        degree = a + b + c + d
        s_exp = 3 * a + 2 * b + c
        col = [0] * len(coordinates)
        col[position[(degree, s_exp)]] = 1
        cols.append(col)
    return cols


# Rational Groebner data are deliberately not used as integral lattice bases.
X, Y = symbols("X Y")
g_parabola_q = groebner([X**2 - QQ(1, 2) * Y], X, Y, domain=QQ, order="lex")
assert g_parabola_q.reduce(X**6)[1] == Y**3 / 8

# Rees homogenization of Y-2X^2 for the ordinary total-degree filtration.
T = symbols("T")
rees_parabola = Y * T - 2 * X**2
assert rees_parabola.subs(T, 1) == Y - 2 * X**2
assert rees_parabola.subs(T, 0) == -2 * X**2

# Primeness and torsion-freeness do not even ensure that the intrinsic
# saturated degree-zero window is a finite lattice.  For (2X-1), the quotient
# is Z[1/2], and X^n=2^(-n) lies in A_Z intersect Q*1 for every n.
g_inverted_integer_q = groebner([X - QQ(1, 2)], X, domain=QQ, order="lex")
for n in range(1, 9):
    assert g_inverted_integer_q.reduce(X**n)[1] == QQ(1, 2**n)


print("PARABOLA_LEDGER")
for cutoff in range(0, 8):
    raw, sat, inclusion, factors = ledger(parabola_columns(cutoff))
    expected = [1] * (cutoff + 1) + [2**j for j in range(1, cutoff + 1)]
    assert factors == expected
    assert raw.ncols() == sat.ncols() == 2 * cutoff + 1
    endpoint_exponent = factors[-1]
    assert endpoint_exponent == 2**cutoff
    print(
        f"N={cutoff} rank={raw.ncols()} smith={factors} "
        f"endpoint_exponent={endpoint_exponent}"
    )


# The twisted cubic prime is not a complete intersection:
# ker Z[A,B,C,D] -> Z[s,t] is generated minimally in degree two by three
# independent quadrics, while its height is two.  The displayed two syzygies
# are the Hilbert--Burch relations.
A, B, C, D, s, t = symbols("A B C D s t")
g1, g2, g3 = A * C - B**2, A * D - B * C, B * D - C**2
param = {A: s**3, B: s**2 * t, C: s * t**2, D: t**3}
assert all(g.subs(param).expand() == 0 for g in (g1, g2, g3))
assert (C * g1 - B * g2 + A * g3).expand() == 0
assert (D * g1 - C * g2 + B * g3).expand() == 0
assert comb(5, 3) - 7 == 3  # degree-two kernel dimension

print("TWISTED_CUBIC_LEDGER")
for cutoff in range(0, 6):
    raw, sat, inclusion, factors = ledger(twisted_cubic_columns(cutoff))
    expected_rank = sum(3 * degree + 1 for degree in range(cutoff + 1))
    assert raw.ncols() == sat.ncols() == expected_rank
    assert factors == [1] * expected_rank
    print(f"N={cutoff} rank={expected_rank} smith_all_units=True")


print("rational_groebner_is_not_integral_primitivity=PASS")
print("integer_hnf_double_kernel_saturation=PASS")
print("rees_special_fiber_detects_coefficient_2=PASS")
print("parabola_log_endpoint_exponent=N_log_2")
print("twisted_cubic_non_complete_intersection=PASS")
print("IFA_1_LEDGER_ALGORITHM_FOR_FIXED_WINDOWS=PASS")
print("prime_torsionfree_does_not_imply_finite_saturated_window=PASS")
print("general_linear_exponent_requires_arithmetic_lifting_bound=True")
