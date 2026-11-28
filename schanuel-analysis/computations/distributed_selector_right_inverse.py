"""Low-memory exact audits for distributed-selector polynomial right inverses."""

from math import comb, factorial

from flint import fmpq, fmpq_mat, fmpz_mat


def coefficient_entry(color, derivative, node, jet, u_degree):
    jet_derivative = derivative - u_degree
    if u_degree > derivative or jet_derivative > jet:
        return 0
    falling = factorial(jet) // factorial(jet - jet_derivative)
    return (
        2 ** (node * color)
        * comb(derivative, u_degree)
        * node**u_degree
        * falling
        * color ** (jet - jet_derivative)
    )


def linearized_matrix(A, B, L, K, multiplier_degree):
    rows = []
    for output_degree in range(multiplier_degree + A + 1):
        for color in range(B + 1):
            for derivative in range(A + 1):
                row = []
                for input_degree in range(multiplier_degree + 1):
                    u_degree = output_degree - input_degree
                    for node in range(L):
                        for jet in range(K):
                            row.append(
                                coefficient_entry(
                                    color, derivative, node, jet, u_degree
                                )
                                if 0 <= u_degree <= A
                                else 0
                            )
                rows.append(row)
    return rows


def target_vector(A, B, multiplier_degree, color, derivative):
    length = (multiplier_degree + A + 1) * (B + 1) * (A + 1)
    target = [0] * length
    target[color * (A + 1) + derivative] = 1
    return target


def is_solvable(rows, target):
    matrix = fmpz_mat(rows)
    augmented = fmpz_mat(
        [row + [target[index]] for index, row in enumerate(rows)]
    )
    return augmented.rank() == matrix.rank(), matrix.rank()


def minimum_degree(A, B, L, K, color, derivative, maximum=12):
    for degree in range(maximum + 1):
        rows = linearized_matrix(A, B, L, K, degree)
        target = target_vector(A, B, degree, color, derivative)
        solvable, rank = is_solvable(rows, target)
        if solvable:
            result = {
                "A": A,
                "B": B,
                "L": L,
                "K": K,
                "minimum_degree": degree,
                "rank": rank,
            }
            print(result, flush=True)
            return degree
    raise ArithmeticError("degree search did not find a polynomial right inverse")


def exact_minimum_norm(A, B, L, K, degree, color, derivative):
    rows = linearized_matrix(A, B, L, K, degree)
    target = target_vector(A, B, degree, color, derivative)
    augmented = fmpq_mat(
        [row + [target[index]] for index, row in enumerate(rows)]
    )
    reduced, rank = augmented.rref()
    variable_count = len(rows[0])
    pivots = [
        next(column for column in range(variable_count) if reduced[row, column])
        for row in range(rank)
    ]
    free = [column for column in range(variable_count) if column not in pivots]
    particular = [fmpq(0) for _ in range(variable_count)]
    for row, pivot in enumerate(pivots):
        particular[pivot] = reduced[row, variable_count]
    kernel = []
    for free_column in free:
        vector = [fmpq(0) for _ in range(variable_count)]
        vector[free_column] = 1
        for row, pivot in enumerate(pivots):
            vector[pivot] = -reduced[row, free_column]
        kernel.append(vector)

    def dot(left, right):
        return sum((a * b for a, b in zip(left, right)), fmpq(0))

    if kernel:
        gram = fmpq_mat([[dot(left, right) for right in kernel] for left in kernel])
        rhs = fmpq_mat([[-dot(vector, particular)] for vector in kernel])
        parameters = gram.solve(rhs)
        solution = [
            particular[index]
            + sum(
                (
                    parameters[basis, 0] * kernel[basis][index]
                    for basis in range(len(kernel))
                ),
                fmpq(0),
            )
            for index in range(variable_count)
        ]
    else:
        solution = particular
    result = {
        "A": A,
        "B": B,
        "L": L,
        "K": K,
        "degree": degree,
        "free_dimension": len(kernel),
        "l1": sum(float(abs(value)) for value in solution),
        "l2": sum(float(value * value) for value in solution) ** 0.5,
        "max_abs": max(float(abs(value)) for value in solution),
        "max_denominator_bits": max(
            (int(value.q).bit_length() for value in solution if value), default=0
        ),
    }
    print(result, flush=True)
    return result


if __name__ == "__main__":
    parameters = (3, 2, 4)
    for node_count in (4, 5, 6, 7):
        minimum_degree(
            parameters[0],
            parameters[1],
            node_count,
            parameters[2],
            color=2,
            derivative=3,
        )
    exact_minimum_norm(3, 2, 6, 4, 1, color=2, derivative=3)
