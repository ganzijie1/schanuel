"""Exact audit of evaluation-compatible augmented null-homotopy."""

from math import comb, factorial

from sympy import Matrix, eye, zeros
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def principal_hasse_at_zero(cutoff: int, transverse_value: int = 1) -> Matrix:
    """J_h(x) at x=0 for theta=d/dx, allowing theta(x)=transverse_value."""

    return Matrix(
        cutoff + 1,
        cutoff + 1,
        lambda row, column: (
            comb(row, column) * transverse_value
            if row == column + 1
            else 0
        ),
    )


def delta_matrix(p: Matrix, r: Matrix, c: Matrix) -> Matrix:
    """Matrix of (X,Y) |-> P X + Y R, with column vectorization."""

    columns = []
    for column in range(c.cols):
        for row in range(p.cols):
            x = zeros(p.cols, c.cols)
            x[row, column] = 1
            columns.append(p * x)
    for column in range(r.rows):
        for row in range(p.rows):
            y = zeros(p.rows, r.rows)
            y[row, column] = 1
            columns.append(y * r)
    return Matrix.hstack(*[block.vec() for block in columns])


def image_member_over_field(a: Matrix, b: Matrix) -> bool:
    return a.rank() == a.row_join(b).rank()


def integer_image_member(a: Matrix, b: Matrix) -> bool:
    if not image_member_over_field(a, b):
        return False
    left = smith_normal_form(a, domain=ZZ)
    right = smith_normal_form(a.row_join(b), domain=ZZ)
    left_factors = [
        abs(left[i, i]) for i in range(min(left.shape)) if left[i, i]
    ]
    right_factors = [
        abs(right[i, i]) for i in range(min(right.shape)) if right[i, i]
    ]
    return left_factors == right_factors


# Transverse Hasse--Koszul specialization retains one kernel and cokernel.
for h in range(7):
    r_h = principal_hasse_at_zero(h)
    assert r_h.rank() == h
    assert len(r_h.nullspace()) == 1
    assert len(r_h.T.nullspace()) == 1
    smith = smith_normal_form(r_h, domain=ZZ)
    factors = [abs(smith[i, i]) for i in range(h + 1) if smith[i, i]]
    assert len(factors) == h
    product = 1
    for factor in factors:
        product *= factor
    assert product == factorial(h)

# First genuinely transverse case: f=x, theta=d/dx, z=0, Hasse cutoff one.
R = principal_hasse_at_zero(1)
assert R == Matrix([[0, 0], [1, 0]])
P = Matrix([[1], [0]])
C = Matrix([[0, 0], [0, 1]])
delta = delta_matrix(P, R, C)

# The class survives already over Q, hence no denominator can kill it.
assert not image_member_over_field(delta, C.vec())
assert not integer_image_member(delta, C.vec())
for denominator in range(1, 8):
    assert not image_member_over_field(delta, (denominator * C).vec())

# Constant/evaluation augmentation is not the source of the failure.
lambda_raw = Matrix([[1, 0]])
lambda_ext = Matrix([[0, 0]])
assert lambda_raw * C + lambda_ext * R == zeros(1, 2)
# Every admissible Y has zero first row; this constraint leaves the second
# row equation unchanged, where (0,1) is outside the row space of R.
assert Matrix([[0, 1]]) not in [Matrix([[a, 0]]) for a in range(-3, 4)]

# Positive control: supplying the missing endpoint arrow makes the reduced
# block invertible, hence produces a literal labelled contraction.
R_complete = eye(2)
delta_complete = delta_matrix(P, R_complete, C)
assert image_member_over_field(delta_complete, C.vec())
assert integer_image_member(delta_complete, C.vec())
Y_complete = C
assert Y_complete * R_complete == C
assert lambda_raw * Y_complete + lambda_ext == zeros(1, 2)

print("transverse_hasse_kernel_cokernel_h0_to_h6=PASS")
print("global_integral_regular_sequence_counterexample=PASS")
print("rational_nonsplitting_all_denominators=PASS")
print("constant_evaluation_augmentation_compatible=PASS")
print("complete_endpoint_positive_control=PASS")
print("actual_roy_coupling_emitted=False")
print("gate_i_closed=False")
