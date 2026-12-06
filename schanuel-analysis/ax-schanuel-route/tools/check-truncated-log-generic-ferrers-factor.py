from math import factorial, lcm

import sympy as sp


t, u = sp.symbols("t u")
x, y, lam = sp.symbols("x y lam")


def trunc_log(order):
    return sum(sp.Rational((-1)**(k+1), k)*t**k
               for k in range(1, order))


def entry(column, row, order, x_value=x, y_value=y, lam_value=lam):
    a, b = column
    s, beta = row
    if beta > a:
        return sp.Integer(0)
    expression = ((x_value + lam_value*trunc_log(order) + u)**a
                  * y_value**b * (1+t)**b)
    coefficient = sp.expand(expression).coeff(u, beta)
    return sp.expand(coefficient).coeff(t, s)


def matrix(columns, rows, order, **values):
    return sp.Matrix([[entry(column, row, order, **values)
                       for column in columns] for row in rows])


# Complete rectangle: exact fixed character and the known confluent constant.
rectangle = [(0, 0), (1, 0), (0, 1), (1, 1)]
consecutive = [(s, 0) for s in range(4)]
complete = matrix(rectangle, consecutive, 4)
complete_det = sp.factor(complete.det())
assert complete_det == y**2 * lam**2 / 12
expected_constant = sp.Rational(
    (factorial(0)*factorial(1))**2,  # additive factorials
    sp.prod(factorial(s) for s in range(4)))
assert expected_constant == sp.Rational(1, 12)


# A proper Ferrers set has the same factorization for arbitrary row choices.
ferrers = [(0, 0), (1, 0), (0, 1)]
ferrers_rows = [(0, 0), (1, 0), (2, 0)]
ferrers_det = sp.factor(matrix(ferrers, ferrers_rows, 4).det())
assert ferrers_det == y*lam/2


# Diagonal LCM clearing: exact denominator can be strictly smaller.
L4 = lcm(*range(1, 4))
complete_exponent = sum(a for a, _b in rectangle)
ferrers_exponent = sum(a for a, _b in ferrers)
assert L4 == 6 and complete_exponent == 2 and ferrers_exponent == 1
assert (L4**complete_exponent * expected_constant).q == 1
assert expected_constant.q == 12 < L4**complete_exponent
assert (L4**ferrers_exponent * sp.Rational(1, 2)).q == 1

# Sharp one-entry cases collectively force the full LCM.
denominators = []
for k in range(1, 8):
    value = entry((1, 0), (k, 0), 8, x_value=0,
                  y_value=1, lam_value=1)
    assert value == sp.Rational((-1)**(k+1), k)
    denominators.append(int(value.q))
forced_lcm = 1
for denominator in denominators:
    forced_lcm = lcm(forced_lcm, denominator)
assert forced_lcm == lcm(*range(1, 8))


# Below the tail order, truncated and exact-log entries agree.
for a in range(4):
    for b in range(3):
        for s in range(6):
            order = 6
            truncated = entry((a, b), (s, 0), order,
                              x_value=0, y_value=1, lam_value=1)
            exact_series = sp.series(
                sp.log(1+t)**a * (1+t)**b, t, 0, order).removeO()
            exact = sp.expand(exact_series).coeff(t, s)
            assert truncated == exact


# Too short a truncation can destroy full rectangular rank.
short_matrix = matrix(rectangle, consecutive, 2)
assert short_matrix.det() == 0
assert short_matrix.rank() == 3


# Without additive downward closure a moving x-dependent factor survives.
non_ferrers = [(1, 0), (0, 1)]
non_ferrers_rows = [(0, 0), (1, 0)]
moving = sp.factor(matrix(non_ferrers, non_ferrers_rows, 4).det())
assert moving == y*(x-lam)


# A nonlinear adjugate leaf term survives in a sparse Ferrers minor even
# though the complete initial Hasse block sees only its linear coefficient.
kappa = sp.symbols("kappa")
G4 = trunc_log(4)
nonlinear_shift = x + lam*G4 + kappa*G4**2 + u
nonlinear_columns = [sp.Integer(1), nonlinear_shift]
sparse_nonlinear = sp.Matrix([
    [sp.expand(column).coeff(u, 0).coeff(t, s)
     for column in nonlinear_columns]
    for s in [0, 2]
])
complete_initial = sp.Matrix([
    [sp.expand(column).coeff(u, 0).coeff(t, s)
     for column in nonlinear_columns]
    for s in [0, 1]
])
assert sp.expand(sparse_nonlinear.det() - (kappa - lam/2)) == 0
assert sp.expand(complete_initial.det() - lam) == 0


# Exact tail translation groups by terminal transverse index.
order = 4
tail_cutoff = 12
tail = sp.series(sp.log(1+t)-trunc_log(order),
                 t, 0, tail_cutoff).removeO()
c00, c10, c20, c01, c11 = sp.symbols("c00 c10 c20 c01 c11")
X, Y = sp.symbols("X Y")
polynomial = c00 + c10*X + c20*X**2 + c01*Y + c11*X*Y
truncated_expression = sp.expand(polynomial.subs({
    X: x + lam*trunc_log(order) + u,
    Y: y*(1+t),
}))
exact_expression = sp.expand(polynomial.subs({
    X: x + lam*(trunc_log(order)+tail) + u,
    Y: y*(1+t),
}))
u_degree = sp.Poly(polynomial, X, Y).degree(X)
grouped = {a: sp.expand(truncated_expression).coeff(u, a)
           for a in range(u_degree+1)}
for beta in range(u_degree+1):
    translated = sum(sp.binomial(a, beta) * (lam*tail)**(a-beta)
                     * grouped[a] for a in range(beta, u_degree+1))
    lhs = sp.series(exact_expression.coeff(u, beta),
                    t, 0, tail_cutoff).removeO()
    rhs = sp.series(translated, t, 0, tail_cutoff).removeO()
    assert sp.expand(lhs-rhs) == 0

# Every tail assignment restores the same total lambda exponent.
column_sum = 7
betas = [0, 1, 0]
for terminals in [(0, 1, 0), (1, 1, 2), (2, 2, 1)]:
    assert all(a >= b for a, b in zip(terminals, betas))
    minor_exponent = column_sum - sum(terminals)
    tail_exponent = sum(a-b for a, b in zip(terminals, betas))
    assert minor_exponent + tail_exponent == column_sum - sum(betas)


print({"complete_factor": str(complete_det),
       "ferrers_factor": str(ferrers_det),
       "complete_constant_denominator": int(expected_constant.q),
       "diagonal_lcm_bound": L4**complete_exponent,
       "forced_entry_lcm": forced_lcm,
       "short_truncation_rank": short_matrix.rank(),
       "non_ferrers_factor": str(moving),
       "nonlinear_sparse_factor": str(sp.factor(sparse_nonlinear.det())),
       "tail_order": order})
print("PASS: truncated-log Ferrers fixed-character and tail-grouping theorem")
