"""Verify the weight transition and telescoping identity in Note 378."""

from math import gcd
import importlib.util


spec = importlib.util.spec_from_file_location(
    "tower", "compute-level4-eisenstein-tower.py"
)
tower = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(tower)


def global_polynomial(weight: int) -> tuple[list[int], tuple[int, int, int], int]:
    coefficients, _ = tower.quotient_coordinates(weight)
    exponent, _, coordinates = tower.global_theta_lattice_audit(weight)
    scaled = [
        coefficient * 2**exponent // 16**j
        for j, coefficient in enumerate(coefficients)
    ]
    content = 0
    for value in coordinates:
        content = gcd(content, abs(value))
    return scaled, coordinates, content


def multiply_by_l(coefficients: list[int]) -> list[int]:
    """Multiply a homogeneous polynomial by L=2X-Y."""
    result = [0] * (len(coefficients) + 1)
    for j, coefficient in enumerate(coefficients):
        result[j] += 2 * coefficient
        result[j + 1] -= coefficient
    return result


def boundary_action(coordinates: tuple[int, int, int]) -> tuple[int, int, int]:
    u, v, w = coordinates
    return 2 * u, -u + v + 2 * w, -w


def divide_by_cusp(coefficients: list[int]) -> list[int]:
    """Divide by F=XY(X-Y), asserting exact homogeneous divisibility."""
    assert coefficients[0] == 0 and coefficients[-1] == 0
    quotient = []
    running = 0
    for j in range(1, len(coefficients) - 2):
        running += coefficients[j]
        quotient.append(running)
    # F*sum h_j X^(d-j)Y^j has final interior coefficient -h_last.
    assert coefficients[-2] == -running
    return quotient


for weight in range(6, 80, 2):
    source, source_boundary, source_content = global_polynomial(weight)
    target, target_boundary, target_content = global_polynomial(weight + 2)

    source_primitive = tuple(value // source_content for value in source_boundary)
    target_primitive = tuple(value // target_content for value in target_boundary)
    assert boundary_action(source_primitive) == target_primitive

    difference = [
        target_content * value - source_content * target[j]
        for j, value in enumerate(multiply_by_l(source))
    ]
    divide_by_cusp(difference)

# Record the exact first square.
g8, _, n8 = global_polynomial(8)
g10, _, n10 = global_polynomial(10)
assert (n8, n10) == (17, 31)
difference = [
    n10 * value - n8 * g10[j]
    for j, value in enumerate(multiply_by_l(g8))
]
quotient = divide_by_cusp(difference)
assert difference == [0, 231, -462, 1092, -861, 0]
assert quotient == [231, -231, 861]

print("all adjacent transitions through weight 80 telescope exactly")
