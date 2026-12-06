import itertools
from math import comb, factorial

import sympy as sp


def compositions_leq(k, degree):
    return [a for a in itertools.product(range(degree + 1), repeat=k)
            if sum(a) <= degree]


def shell(k, degree):
    return [a for a in itertools.product(range(degree + 1), repeat=k)
            if sum(a) == degree]


def leq(alpha, beta):
    return all(a <= b for a, b in zip(alpha, beta))


def entry(alpha, beta, variables):
    if not leq(alpha, beta):
        return sp.Integer(0)
    answer = sp.Integer(1)
    for a, b, z in zip(alpha, beta, variables):
        answer *= comb(b, a) * z ** (b - a)
    return sp.expand(answer)


# Cramer coordinate and all Schur paths.
A, B, C, D, E, F = sp.symbols("A B C D E F")
U = sp.Matrix([[1, A, B, C], [0, 1, D, E],
               [0, 0, 1, F], [0, 0, 0, 1]])
leading = U.extract([0, 1, 2], [0, 1, 2])
outside = U.extract([0, 1, 2], [3])
cramer = sp.expand((leading.inv() * outside)[0])
paths = C - A * E - B * F + A * D * F
assert sp.expand(cramer - paths) == 0
replaced = sp.Matrix.hstack(outside, leading[:, 1], leading[:, 2])
assert sp.expand(replaced.det() - cramer * leading.det()) == 0
assert sp.expand(cramer - C) != 0

# Sorting the new column crosses exactly the retained pivots strictly
# between the removed and added indices.
slot_a1 = sp.Matrix.hstack(leading[:, 0], outside, leading[:, 2])
sorted_a1 = sp.Matrix.hstack(leading[:, 0], leading[:, 2], outside)
crossings_a1 = len([i for i in [0, 2] if 1 < i < 3])
assert sorted_a1.det() == (-1)**crossings_a1 * slot_a1.det()


# Rank-compatible entries make every path homogeneous of the rank gap.
t = sp.symbols("t")
ranked = sp.expand(cramer.subs({A: 2*t, B: 3*t**2, C: 5*t**3,
                               D: 7*t, E: 11*t**2, F: 13*t}))
assert sp.Poly(ranked, t).degree() == 3


# Exact Ferrers formula and direct-predecessor linearity.
ferrers_cases = 0
linear_cases = 0
for k in range(1, 4):
    variables = sp.symbols("z0:" + str(k))
    for degree in range(4):
        ideal = compositions_leq(k, degree)
        border = shell(k, degree + 1)
        block = sp.Matrix([[entry(a, b, variables) for b in ideal]
                           for a in ideal])
        inverse = block.subs({z: -z for z in variables})
        assert inverse * block == sp.eye(len(ideal))
        positions = {a: i for i, a in enumerate(ideal)}
        for beta in border:
            column = sp.Matrix([entry(a, beta, variables) for a in ideal])
            eliminated = inverse * column
            for alpha in ideal:
                observed = sp.expand(eliminated[positions[alpha]])
                if leq(alpha, beta):
                    gap = sum(b-a for a, b in zip(alpha, beta))
                    expected = (-1)**(gap+1) * entry(alpha, beta, variables)
                else:
                    expected = 0
                assert sp.expand(observed - expected) == 0
                ferrers_cases += 1
            for coordinate, exponent in enumerate(beta):
                if exponent:
                    predecessor = list(beta)
                    predecessor[coordinate] -= 1
                    predecessor = tuple(predecessor)
                    observed = sp.expand(eliminated[positions[predecessor]])
                    assert observed == exponent * variables[coordinate]
                    linear_cases += 1


# Nonminimal border: the omitted intermediate shell changes the answer.
z = sp.symbols("z")
small_block = sp.Matrix([[1, z], [0, 1]])
nonminimal_column = sp.Matrix([z**3, 3*z**2])
nonminimal = small_block.subs(z, -z) * nonminimal_column
assert nonminimal == sp.Matrix([-2*z**3, 3*z**2])
assert nonminimal[0] != z**3


# The group law alone does not match degree to an unrelated filtration.
jordan_degrees = []
for m in range(2, 8):
    nilpotent = sp.zeros(m + 1)
    for i in range(m):
        nilpotent[i, i + 1] = 1
    translation = sp.zeros(m + 1)
    for power in range(m + 1):
        translation += t**power * nilpotent**power / factorial(power)
    block = translation[:m, :m]
    outside = translation[:m, m]
    endpoint = sp.expand((block.inv() * outside)[0])
    assert sp.Poly(endpoint, t).degree() == m
    assert endpoint == (-1)**(m+1) * t**m / factorial(m)
    jordan_degrees.append(m)


print({"schur_paths": str(paths),
       "ranked_degree": sp.Poly(ranked, t).degree(),
       "ferrers_coefficients_checked": ferrers_cases,
       "linear_border_minors_checked": linear_cases,
       "nonminimal_eliminated": list(nonminimal),
       "jordan_endpoint_degrees": jordan_degrees})
print("PASS: one-pivot Schur formula and Ferrers linear-border theorem")
