"""Low-memory checker for labelwise conormal controlled isogenies."""

from __future__ import annotations

from functools import reduce
from math import gcd

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def xgcd(a: int, b: int) -> tuple[int, int, int]:
    """Return positive d and x,y with xa+yb=d."""
    old_r, r = abs(a), abs(b)
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    x = old_s if a >= 0 else -old_s
    y = old_t if b >= 0 else -old_t
    assert x * a + y * b == old_r
    return old_r, x, y


def one_norm(matrix: sp.MatrixBase) -> sp.Expr:
    return max(
        sum(abs(matrix[row, column]) for row in range(matrix.rows))
        for column in range(matrix.cols)
    )


def controlled_completion(coefficients: tuple[int, ...]):
    """Return U with first row c, |det U|=content(c), and explicit bounds."""
    if not coefficients or all(value == 0 for value in coefficients):
        raise ValueError("the conormal coefficient row must be nonzero")
    content = reduce(gcd, (abs(value) for value in coefficients))
    primitive = tuple(value // content for value in coefficients)
    rank = len(primitive)
    height = max(1, *(abs(value) for value in primitive))

    q_matrix = sp.eye(rank)
    pivot = next(index for index, value in enumerate(primitive) if value)
    if pivot:
        q_matrix.col_swap(0, pivot)
    row = sp.Matrix([primitive]) * q_matrix
    if row[0] < 0:
        q_matrix[:, 0] = -q_matrix[:, 0]
        row = sp.Matrix([primitive]) * q_matrix

    for index in range(1, rank):
        a, b = int(row[0]), int(row[index])
        if b == 0:
            continue
        divisor, x, y = xgcd(a, b)
        step = sp.eye(rank)
        step[0, 0] = x
        step[0, index] = -b // divisor
        step[index, 0] = y
        step[index, index] = a // divisor
        assert step.det() == 1
        q_matrix = q_matrix * step
        row = row * step
        assert row[index] == 0 and row[0] == divisor

    assert row == sp.Matrix([[1] + [0] * (rank - 1)])
    primitive_completion = q_matrix.inv()
    assert primitive_completion[0, :] == sp.Matrix([primitive])
    assert abs(int(primitive_completion.det())) == 1
    scaling = sp.diag(content, *([1] * (rank - 1)))
    completion = scaling * primitive_completion
    inverse = completion.inv()
    assert completion[0, :] == sp.Matrix([coefficients])
    assert abs(int(completion.det())) == content
    inverse_denominator = reduce(
        lambda left, right: int(sp.ilcm(left, right)),
        (int(sp.denom(value)) for value in inverse),
        1,
    )
    assert inverse_denominator == content

    bound = (2 * height) ** max(0, rank - 1)
    assert one_norm(primitive_completion) <= bound
    assert one_norm(q_matrix) <= bound
    assert one_norm(completion) <= content * bound
    assert one_norm(inverse) <= bound
    return completion, inverse, content, height, bound


def smith_product(matrix: sp.MatrixBase) -> int:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    result = 1
    for index in range(min(normal.shape)):
        if normal[index, index]:
            result *= abs(int(normal[index, index]))
    return result


def constant_index(matrix: sp.MatrixBase, constant_row: int = 0) -> int:
    other = matrix[[row for row in range(matrix.rows) if row != constant_row], :]
    assert matrix.rank() == other.rank() + 1
    return smith_product(matrix) // smith_product(other)


def main() -> None:
    # Completion regression includes signs, zeros, rank one and the actual U6
    # coefficient row.  No large endpoint matrix is materialized.
    samples = (
        (3, -9, 0, 0, -3, 9),
        (-14,),
        (0, 6, -15, 9),
        (10, 20),
        (35, -14, 21, 0, 7),
    )
    for coefficients in samples:
        controlled_completion(coefficients)

    # Two-label all-window model with different role counts and contents.
    # Raw T2 columns are e0 and e0+e1; role expansion is labelwise rank one.
    phi = sp.Matrix([[1, 1], [0, 1]])
    coefficient_rows = ((6, -12, 18), (10, 20))
    blocks = [controlled_completion(row) for row in coefficient_rows]
    total_source = sum(len(row) for row in coefficient_rows)
    p_t2_stable = sp.zeros(phi.rows, total_source)
    p_actual = sp.zeros(phi.rows, total_source)
    offset = 0
    for label, row in enumerate(coefficient_rows):
        p_t2_stable[:, offset] = phi[:, label]
        for role, coefficient in enumerate(row):
            p_actual[:, offset + role] = coefficient * phi[:, label]
        offset += len(row)
    source_map = sp.diag(*[block[0] for block in blocks])
    source_inverse = sp.diag(*[block[1] for block in blocks])
    assert p_t2_stable * source_map == p_actual
    assert source_map * source_inverse == sp.eye(total_source)

    contents = [block[2] for block in blocks]
    common_denominator = reduce(
        lambda left, right: int(sp.ilcm(left, right)), contents, 1
    )
    assert contents == [6, 10] and common_denominator == 30
    assert reduce(
        lambda left, right: int(sp.ilcm(left, right)),
        (int(sp.denom(value)) for value in source_inverse),
        1,
    ) == 30
    assert abs(int(source_map.det())) == 60

    # T=I makes every target evaluation row compatible, not merely this test
    # row.  The displayed row verifies the column-value identity explicitly.
    evaluation = sp.Matrix([[2, 3]])
    assert evaluation * p_actual == evaluation * p_t2_stable * source_map

    e = sp.Matrix([1, 0])
    a_t2 = constant_index(p_t2_stable)
    a_actual = constant_index(p_actual)
    quotient_index = a_actual // a_t2
    assert (a_t2, a_actual, quotient_index) == (1, 6, 6)
    assert common_denominator % quotient_index == 0

    # Exact raw coefficient-metric pullback and quotient-index square law.
    gram_pull = source_map.T * source_map
    gram_pull_inverse = source_inverse * source_inverse.T
    assert p_actual * gram_pull_inverse * p_actual.T == p_t2_stable * p_t2_stable.T
    leverage_t2 = sp.factor((e.T * (p_t2_stable * p_t2_stable.T).inv() * e)[0])
    leverage_pull = sp.factor((e.T * (p_actual * gram_pull_inverse * p_actual.T).inv() * e)[0])
    assert leverage_t2 == leverage_pull == 1
    gram_t2_quotient = a_t2**2 * leverage_t2
    gram_actual_pullback = a_actual**2 * leverage_pull
    assert gram_actual_pullback == quotient_index**2 * gram_t2_quotient == 36

    # Repeating label blocks changes determinant multiplicatively but leaves
    # induced operator norms equal to the worst one-copy norm.
    max_forward = max(one_norm(block[0]) for block in blocks)
    max_inverse = max(one_norm(block[1]) for block in blocks)
    repeated = sp.diag(source_map, source_map, source_map)
    repeated_inverse = sp.diag(source_inverse, source_inverse, source_inverse)
    assert one_norm(repeated) == max_forward
    assert one_norm(repeated_inverse) == max_inverse

    print(
        {
            "general_nonzero_integer_row_completion": True,
            "completion_determinant": "content(c)",
            "inverse_denominator": "content(c)",
            "one_norm_bound": "content(c)*(2H)^(r-1) forward; (2H)^(r-1) inverse",
            "all_label_common_denominator": common_denominator,
            "transverse_determinant_product": 60,
            "rank_one_quotient_index": quotient_index,
            "quotient_index_divides_common_denominator": True,
            "evaluation_compatibility_for_every_target_row": True,
            "operator_norm_uses_max_not_product": True,
            "quotient_gram_index_square_law": True,
            "zero_coefficient_row_rejected": True,
            "height_condition": "log lcm(g_lambda)+max_lambda[log g_lambda+(r_lambda-1)log(2H_lambda)]=o(N^u)",
            "arbitrary_cross_label_coupling_claimed": False,
            "global_weighted_t2_metric_claimed": False,
        }
    )
    print("CONORMAL_CONTENT_CONTROLLED_ISOGENY=PASS")


if __name__ == "__main__":
    main()
