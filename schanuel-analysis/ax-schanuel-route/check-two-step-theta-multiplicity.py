"""Verify the two-step theta multiplicity recurrence through level ten."""

import importlib.util

import sympy as sp


spec = importlib.util.spec_from_file_location(
    "transition", "check-level4-bernoulli-transition.py"
)
transition = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(transition)

X, Y = sp.symbols("X Y")
F = X * Y * (X - Y)
E4 = X**2 - X * Y + Y**2
Q = -2 * X**3 + 3 * X**2 * Y + 3 * X * Y**2 - 2 * Y**3


def eisenstein(index: int) -> sp.Expr:
    coefficients, _, _ = transition.global_polynomial(6 + 6 * index)
    degree = len(coefficients) - 1
    return sp.expand(sum(
        sp.Integer(value) * X**(degree - j) * Y**j
        for j, value in enumerate(coefficients)
    ))


def theta_space(level: int) -> list[sp.Expr]:
    return [sp.expand(Q**(level - j) * eisenstein(j))
            for j in range(level + 1)]


def free_module_piece(level: int) -> list[sp.Expr]:
    """Degree-level piece of Q[Q,F^2]G_6 plus Q[Q,F^2]G_12."""
    result = [
        sp.expand(Q**(level - 2 * b) * F**(2 * b) * eisenstein(0))
        for b in range(level // 2 + 1)
    ]
    if level >= 1:
        result.extend(
            sp.expand(Q**(level - 1 - 2 * b) * F**(2 * b) * eisenstein(1))
            for b in range((level - 1) // 2 + 1)
        )
    return result


def divide_cusp_intersection(space: list[sp.Expr]) -> list[sp.Expr]:
    """Return a basis of (space intersect (F))/F."""
    parameters = sp.symbols(f"c:{len(space)}")
    polynomial = sum(c * p for c, p in zip(parameters, space))
    boundary = sp.Matrix([
        [sp.expand(polynomial.subs({X: x, Y: y})).coeff(c)
         for c in parameters]
        for x, y in ((1, 0), (1, 1), (0, 1))
    ])
    return [sp.cancel(sum(vector[j] * space[j]
                          for j in range(len(space))) / F)
            for vector in boundary.nullspace()]


def coefficient_matrix(space: list[sp.Expr]) -> sp.Matrix:
    monomials = sorted(set().union(*[
        sp.Poly(p, X, Y).monoms() for p in space
    ]))
    return sp.Matrix([
        [sp.Poly(p, X, Y).coeff_monomial(monomial) for p in space]
        for monomial in monomials
    ])


def same_space(left: list[sp.Expr], right: list[sp.Expr]) -> bool:
    left_rank = coefficient_matrix(left).rank()
    right_rank = coefficient_matrix(right).rank()
    joined_rank = coefficient_matrix(left + right).rank()
    return left_rank == right_rank == joined_rank


# The degree-three theta isogeny exchanges the ramification and cusp cubics.
TX, TY = X + Y, 2 * X - Y
assert sp.expand(E4.subs({X: TX, Y: TY}, simultaneous=True) - 3 * E4) == 0
assert sp.expand(Q.subs({X: TX, Y: TY}, simultaneous=True) - 27 * F) == 0
assert sp.expand(F.subs({X: TX, Y: TY}, simultaneous=True) - Q) == 0
assert sp.expand(4 * E4**3 - Q**2 - 27 * F**2) == 0

# Explicit A2 covariant generators for h(X,Y)=(X-Y,-Y).
u1 = Y
u2 = -Y * (2 * X - Y)
assert sp.expand(eisenstein(0) - E4 * u1) == 0
assert sp.expand(eisenstein(1) - 230 * Q * eisenstein(0)
                 + 231 * E4**2 * u2) == 0

# The two parity chains are the two free covariant generators.
for level in range(11):
    assert same_space(theta_space(level), free_module_piece(level))

# D(V)=(V intersect (F))/F.  Exact rational linear algebra gives
# D^2(A_m)=A_(m-2), equivalently the saturated two-level return, through m=10.
for level in range(2, 11):
    first = divide_cusp_intersection(theta_space(level))
    second = divide_cusp_intersection(first)
    assert len(first) == level
    assert len(second) == level - 1
    assert same_space(second, theta_space(level - 2))

print("two-step theta multiplicity recurrence is saturated through level ten")
