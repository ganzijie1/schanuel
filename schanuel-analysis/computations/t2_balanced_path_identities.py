"""Exact checks for the barycentric and translation identities used in T2.

The checks are deliberately algebraic.  They do not estimate a singular
value and hence are not evidence for the still-open boundary inequality.
"""

import sympy as sp


t = sp.symbols("t")


def cardinal(nodes, target, variable):
    numerator = sp.prod(variable - node for index, node in enumerate(nodes)
                        if index != target)
    denominator = sp.prod(nodes[target] - node
                          for index, node in enumerate(nodes)
                          if index != target)
    return sp.cancel(numerator / denominator)


def translation_matrix(A, displacement):
    """Matrix of p(N) -> p(N+displacement) in the monomial basis."""
    return sp.Matrix(A + 1, A + 1, lambda row, column:
                     sp.binomial(column, row) * displacement**(column - row)
                     if row <= column else 0)


def check(B, A):
    nodes = [sp.Integer(2) ** j for j in range(B + 1)]
    weights = [sp.cancel(1 / sp.prod(nodes[j] - nodes[h]
                                     for h in range(B + 1) if h != j))
               for j in range(B + 1)]
    variable = sp.symbols("Y")
    cardinals = [cardinal(nodes, J, variable) for J in range(B + 1)]

    for j in range(B + 1):
        for J in range(B + 1):
            left = sp.cancel(
                weights[j] / weights[J]
                * cardinals[J].subs(variable, nodes[j] * (1 + t))
            )
            if j == J:
                right = sp.prod(
                    (nodes[j] * (1 + t) - nodes[h]) / (nodes[j] - nodes[h])
                    for h in range(B + 1) if h != j
                )
            else:
                right = (
                    nodes[j] * t / (nodes[j] - nodes[J])
                    * sp.prod(
                        (nodes[j] * (1 + t) - nodes[h])
                        / (nodes[j] - nodes[h])
                        for h in range(B + 1) if h not in (j, J)
                    )
                )
            assert sp.Poly(sp.cancel(left - right), t).is_zero

    for first in range(-B, B + 1):
        for second in range(-B, B + 1):
            assert (
                translation_matrix(A, first)
                * translation_matrix(A, second)
                == translation_matrix(A, first + second)
            )

    h = sp.Integer(B + 1)
    jet_weight = sp.diag(*[h**degree for degree in range(A + 1)])
    jet_weight_inverse = jet_weight.inv()
    scaled_translation_column_l1 = []
    for displacement in range(-B, B + 1):
        scaled = jet_weight * translation_matrix(A, displacement) * jet_weight_inverse
        scaled_translation_column_l1.append(max(
            sum(abs(scaled[row, column]) for row in range(A + 1))
            for column in range(A + 1)
        ))
    assert max(scaled_translation_column_l1, default=0) <= 2**A

    # This is the exact reciprocal-gap quantity entering the majorant proof.
    gap_sums = []
    for j in range(B + 1):
        gap_sums.append(sp.Add(*[
            abs(sp.cancel(nodes[j] / (nodes[j] - nodes[h])))
            for h in range(B + 1) if h != j
        ]))
    assert all(value <= B + 2 for value in gap_sums)
    return {
        "A": A,
        "B": B,
        "barycentric_factorization": True,
        "translation_group_law": True,
        "scaled_translation_max_column_l1": max(
            scaled_translation_column_l1, default=0
        ),
        "spectral_twist_log2_condition": B * (B + 1),
        "max_reciprocal_gap_sum": max(gap_sums, default=0),
    }


if __name__ == "__main__":
    for B in range(1, 7):
        print(check(B, 6), flush=True)
