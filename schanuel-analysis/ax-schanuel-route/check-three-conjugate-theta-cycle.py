"""Verify the three-conjugate theta cycle in Note 381."""

from math import gcd
import importlib.util


spec = importlib.util.spec_from_file_location(
    "transition", "check-level4-bernoulli-transition.py"
)
transition = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(transition)


# Cusp values at (1,0), (1,1), and (0,1).
d0 = (2, 1, -1)   # 2X-Y
d1 = (1, 2, 1)    # X+Y
d2 = (-1, 1, 2)   # 2Y-X
dq = tuple(d0[i] * d1[i] * d2[i] for i in range(3))
assert dq == (-2, 2, -2)

epsilon0 = (0, 1, -1)
epsilon1 = (0, 1, 1)


def diagonal_action(diagonal: tuple[int, int, int],
                    vector: tuple[int, int, int]) -> tuple[int, int, int]:
    return tuple(diagonal[i] * vector[i] for i in range(3))


assert diagonal_action(dq, epsilon0) == tuple(2 * x for x in epsilon1)
assert diagonal_action(dq, epsilon1) == tuple(2 * x for x in epsilon0)

# Q=-2X^3+3X^2Y+3XY^2-2Y^3.
q_coefficients = [-2, 3, 3, -2]
assert gcd(gcd(abs(q_coefficients[0]), abs(q_coefficients[1])),
           gcd(abs(q_coefficients[2]), abs(q_coefficients[3]))) == 1


def multiply_homogeneous(a: list[int], b: list[int]) -> list[int]:
    result = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            result[i + j] += ai * bj
    return result


def quotient_to_cusp_values(coordinates: tuple[int, int, int]) -> tuple[int, int, int]:
    u, v, w = coordinates
    return u, u + v + w, w


for weight in range(6, 76, 2):
    source, source_boundary, source_n = transition.global_polynomial(weight)
    target, target_boundary, target_n = transition.global_polynomial(weight + 6)

    source_values = quotient_to_cusp_values(source_boundary)
    target_values = quotient_to_cusp_values(target_boundary)
    source_primitive = tuple(value // source_n for value in source_values)
    target_primitive = tuple(value // target_n for value in target_values)

    assert diagonal_action(dq, source_primitive) == tuple(
        2 * value for value in target_primitive
    )

    q_source = multiply_homogeneous(q_coefficients, source)
    difference = [
        target_n * q_source[j] - 2 * source_n * target[j]
        for j in range(len(target))
    ]
    transition.divide_by_cusp(difference)

print("three conjugate stages give SNF (2,2,2) and act by 2 on target lines")
