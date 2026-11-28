"""Exact audits of the preconditioned two-window Toeplitz boundary matrix."""

import sympy as sp

from distributed_spectral_selector_matrix import U, selector_matrix


def polynomial_coefficients(matrix, maximum):
    return [matrix.applyfunc(lambda entry: sp.expand(entry).coeff(U, degree))
            for degree in range(maximum + 1)]


def boundary_data(A, B, q, target_color=0, target_derivative=0):
    K = A + 1
    color_window = B + 1
    n = (A + 1) * (B + 1)
    raw = selector_matrix(A, B, 2 * color_window, K)
    first = raw[:, :n]
    second = raw[:, n:]
    first_zero = first.subs(U, 0)
    second_zero = second.subs(U, 0)
    assert first_zero.det() != 0 and second_zero.det() != 0

    F = first * first_zero.inv()
    G = second * second_zero.inv()
    identity = sp.eye(n)
    assert F.subs(U, 0) == identity
    assert G.subs(U, 0) == identity

    F_coefficients = polynomial_coefficients(F, A)
    difference_coefficients = polynomial_coefficients(G - F, A)
    maximum = q + A

    # Coefficients of the left formal inverse P=F^{-1}.
    P = [identity]
    for degree in range(1, maximum + 1):
        coefficient = sp.zeros(n)
        for shift in range(1, min(A, degree) + 1):
            coefficient -= P[degree - shift] * F_coefficients[shift]
        P.append(sp.simplify(coefficient))

    # R=P(G-F), whose constant coefficient is zero.
    R = []
    for degree in range(maximum + 1):
        coefficient = sp.zeros(n)
        for shift in range(min(A, degree) + 1):
            coefficient += P[degree - shift] * difference_coefficients[shift]
        R.append(sp.simplify(coefficient))
    assert R[0] == sp.zeros(n)

    zero = sp.zeros(n)
    boundary = sp.Matrix.vstack(*[
        sp.Matrix.hstack(*[
            R[q + row - column]
            if 0 <= q + row - column <= maximum
            else zero
            for column in range(q + 1)
        ])
        for row in range(1, A + 1)
    ])

    target = sp.zeros(n, 1)
    target[target_color * (A + 1) + target_derivative, 0] = 1
    tail = sp.Matrix.vstack(*[P[q + row] * target for row in range(1, A + 1)])
    return {
        "F": F,
        "G": G,
        "P": P,
        "R": R,
        "boundary": boundary,
        "tail": tail,
    }


def boundary_audit(A, B, q, target_color=0, target_derivative=0):
    data = boundary_data(A, B, q, target_color, target_derivative)
    boundary = data["boundary"]
    tail = data["tail"]
    R = data["R"]
    maximum = q + A
    n = (A + 1) * (B + 1)
    rank = boundary.rank()
    augmented_rank = boundary.row_join(tail).rank()

    transfer_support = []
    for degree in range(1, min(2, maximum) + 1):
        differences = []
        off_color = 0
        for output in range(n):
            output_color, output_derivative = divmod(output, A + 1)
            for source in range(n):
                if not R[degree][output, source]:
                    continue
                source_color, source_derivative = divmod(source, A + 1)
                differences.append(output_derivative - source_derivative)
                off_color += output_color != source_color
        transfer_support.append(
            {
                "degree": degree,
                "minimum_derivative_shift": min(differences, default=None),
                "maximum_derivative_shift": max(differences, default=None),
                "nonzero_entries": len(differences),
                "off_color_entries": off_color,
                "violates_raise_by_two": sum(shift < 2 for shift in differences),
            }
        )
    result = {
        "parameters": (A, B, q),
        "boundary_shape": boundary.shape,
        "rank": rank,
        "nullity": boundary.cols - rank,
        "target_solvable": rank == augmented_rank,
        "square": boundary.rows == boundary.cols,
        "symmetric": boundary.rows == boundary.cols and boundary == boundary.T,
        "gram_rank": (boundary * boundary.T).rank(),
        "transfer_support": transfer_support,
    }
    print(result, flush=True)
    return result


if __name__ == "__main__":
    for parameters in ((1, 1, 0), (2, 1, 1), (3, 1, 1), (2, 2, 1)):
        boundary_audit(*parameters)
