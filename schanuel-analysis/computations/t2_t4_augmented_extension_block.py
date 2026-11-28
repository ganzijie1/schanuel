"""Exact regression for the T2--T4 augmented extension-block criterion."""

from sympy import Matrix, Rational, eye, zeros
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def block2(a, b, c, d):
    return a.row_join(b).col_join(c.row_join(d))


def max_col_sum(a):
    return max(sum(abs(a[i, j]) for i in range(a.rows)) for j in range(a.cols))


def delta_matrix(p, r, c_shape):
    """Matrix of (X,Y) -> P X + Y R after column vectorization."""
    yr, xc = p.rows, r.cols
    xr, yc = p.cols, r.rows
    assert c_shape == (yr, xc)
    cols = []
    for j in range(xc):
        for i in range(xr):
            x = zeros(xr, xc)
            x[i, j] = 1
            cols.append(p * x)
    for j in range(yc):
        for i in range(yr):
            y = zeros(yr, yc)
            y[i, j] = 1
            cols.append(y * r)
    # SymPy vec stacks columns.
    return Matrix.hstack(*[Matrix(m).vec() for m in cols])


def integer_image_member(a, b):
    """Exact membership test b in im_Z(a) via augmented Smith invariants."""
    rank_a = a.rank()
    aug = a.row_join(b)
    if aug.rank() != rank_a:
        return False
    s_a = smith_normal_form(a, domain=ZZ)
    s_aug = smith_normal_form(aug, domain=ZZ)
    inv_a = [abs(s_a[i, i]) for i in range(min(s_a.shape)) if s_a[i, i]]
    inv_aug = [abs(s_aug[i, i]) for i in range(min(s_aug.shape)) if s_aug[i, i]]
    return inv_a == inv_aug


# A nontrivial split extension.  The first raw target coordinate is constant.
P = Matrix([[1, 2], [0, 1]])
R = Matrix([[2, 0], [0, 3]])
X = Matrix([[1, -1], [2, 1]])
Y = Matrix([[0, 0], [1, -1]])  # first row zero: fixes constant/evaluation
C = P * X + Y * R
D = block2(P, C, zeros(R.rows, P.cols), R)
U = block2(eye(P.rows), -Y, zeros(R.rows, P.rows), eye(R.rows))
V = block2(eye(P.cols), -X, zeros(R.cols, P.cols), eye(R.cols))
Uinv = block2(eye(P.rows), Y, zeros(R.rows, P.rows), eye(R.rows))
Vinv = block2(eye(P.cols), X, zeros(R.cols, P.cols), eye(R.cols))
Diag = block2(P, zeros(P.rows, R.cols), zeros(R.rows, P.cols), R)

assert U * D * V == Diag
assert U * Uinv == eye(U.rows) and V * Vinv == eye(V.rows)
assert max_col_sum(U) <= 1 + max_col_sum(Y)
assert max_col_sum(Uinv) <= 1 + max_col_sum(Y)
assert max_col_sum(V) <= 1 + max_col_sum(X)
assert max_col_sum(Vinv) <= 1 + max_col_sum(X)

e = Matrix([1, 0, 0, 0])
lam = Matrix([[1, 0, 0, 0]])
assert U * e == e
assert lam * Uinv == lam

delta = delta_matrix(P, R, C.shape)
assert integer_image_member(delta, C.vec())

# Same diagonal Smith data, but a genuinely nonsplit integral extension.
P_bad = Matrix([[2]])
R_bad = Matrix([[2]])
C_bad = Matrix([[1]])
delta_bad = delta_matrix(P_bad, R_bad, C_bad.shape)
assert not integer_image_member(delta_bad, C_bad.vec())
assert integer_image_member(delta_bad, Matrix([[2]]).vec())
assert integer_image_member(delta_bad, (2 * C_bad).vec())

# The denominator-labelled shear compares the same RHS leverage without
# replacing the original integral certificate lattice.
D_bad = block2(P_bad, C_bad, zeros(1, 1), R_bad)
X_bad_q = Matrix([[Rational(1, 2)]])
V_bad_q = block2(eye(1), -X_bad_q, zeros(1, 1), eye(1))
assert D_bad * V_bad_q == block2(P_bad, zeros(1, 1), zeros(1, 1), R_bad)
rhs_bad = Matrix([1, 0])
z_diag = block2(P_bad, zeros(1, 1), zeros(1, 1), R_bad).inv() * rhs_bad
x_orig = V_bad_q * z_diag
assert D_bad * x_orig == rhs_bad
# On the integral constant preimage, both original and diagonal maps have
# positive image generator 2; it is not multiplied by the shear denominator.
assert D_bad * Matrix([1, 0]) == Matrix([2, 0])

# Labelled contraction of a rationally acyclic torsion endpoint.
R_tor = Matrix([[2, 0], [0, 3]])
D_fin = 6
h_labelled = D_fin * R_tor.inv()
assert all(entry.q == 1 for entry in h_labelled)
assert R_tor * h_labelled == D_fin * eye(2)
assert h_labelled * R_tor == D_fin * eye(2)
C_tor = Matrix([[1, 4], [2, -1]])
Y_tor = C_tor * h_labelled
assert Y_tor * R_tor == D_fin * C_tor

# Constructive D^L-labelled perturbation contraction: R0=2I, delta lowers
# a two-step filtration, so H=2I-delta and R H=H R=4I.
R0 = 2 * eye(2)
delta_lower = Matrix([[0, 0], [1, 0]])
R_pert = R0 + delta_lower
H_pert = 2 * eye(2) - delta_lower
assert R_pert * H_pert == 4 * eye(2)
assert H_pert * R_pert == 4 * eye(2)

print("split_identity=PASS")
print("augmentation=PASS")
print("bidirectional_1_norm_bound=PASS")
print("kronecker_integer_membership=PASS")
print("same_smith_nonsplit_counterexample=PASS")
print("denominator_labelled_split_D=2=PASS")
print("same_original_rank_one_generator=2=PASS")
print("D_fin_labelled_contraction=PASS")
print("constructive_D_power_perturbation_contraction=PASS")
print("actual_roy_extension_blocks_emitted=False")
