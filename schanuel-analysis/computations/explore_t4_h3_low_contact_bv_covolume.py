"""Exact finite diagnostics for the low-contact confluent-jet BV covolume."""

from math import factorial, log

from flint import fmpz_mat


def log_integer(value: int) -> float:
    assert value > 0
    shift = max(0, value.bit_length() - 53)
    return log(value >> shift) + shift * log(2.0)


def jet_matrix(nodes: int, depth: int, order: int) -> fmpz_mat:
    rows = []
    for h in range(order):
        row = []
        for j in range(nodes):
            for r in range(depth):
                if h < r:
                    row.append(0)
                else:
                    row.append(factorial(h) // factorial(h - r) * j ** (h - r))
        rows.append(row)
    return fmpz_mat(rows)


def smith_content(matrix: fmpz_mat) -> int:
    smith = matrix.snf()
    content = 1
    for i in range(matrix.nrows()):
        diagonal = abs(int(smith[i, i]))
        assert diagonal
        content *= diagonal
    return content


def audit(nodes: int, depth: int, order: int) -> tuple[float, float, float]:
    matrix = jet_matrix(nodes, depth, order)
    assert matrix.rank() == order
    gram_determinant = int((matrix * matrix.transpose()).det())
    content = smith_content(matrix)
    log_saturated_covolume = 0.5 * log_integer(gram_determinant) - log_integer(content)
    dimension = nodes * depth
    average_kernel_log_bound = log_saturated_covolume / (dimension - order)
    quadratic_capacity = order * order / (2.0 * dimension)
    return log_saturated_covolume, average_kernel_log_bound, quadratic_capacity


print("m d N Q log_sat_covol avg_BV capacity avg_BV/capacity")
for nodes, depth in (
    (3, 3),
    (4, 4),
    (5, 5),
    (6, 6),
    (8, 8),
    (10, 10),
    (4, 6),
    (5, 7),
):
    dimension = nodes * depth
    for fraction in (0.1, 0.2, 0.3, 0.4):
        order = max(depth + 1, int(fraction * dimension))
        if order >= dimension:
            continue
        covolume, average, capacity = audit(nodes, depth, order)
        print(
            nodes,
            depth,
            order,
            dimension,
            f"{covolume:.8f}",
            f"{average:.8f}",
            f"{capacity:.8f}",
            f"{average/capacity:.8f}",
        )

print("LOW_CONTACT_BV_COVOLUME_DIAGNOSTIC: PASS")
