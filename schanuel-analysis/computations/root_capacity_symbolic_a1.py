"""Complete symbolic principal-root audit for additive degree one."""

from itertools import combinations

import sympy as sp

from principal_borel_root_chart import additive_matrices_with_affine_nodes


def run():
    m0, t0, m1, t1 = sp.symbols("m0 t0 m1 t1")
    p0, p1 = sp.symbols("p0 p1")
    pieces = additive_matrices_with_affine_nodes(2, [(m0, t0), (m1, t1)])
    pencil = p0 * pieces[0] + p1 * pieces[1]
    nonzero = []
    occupancy = {}
    for columns in combinations(range(pencil.cols), pencil.rows):
        determinant = sp.Poly(pencil[:, columns].det(), p0, p1)
        coefficient = sp.factor(determinant.coeff_monomial(p0**2 * p1**2))
        if coefficient == 0:
            continue
        nonzero.append(coefficient)
        counts = tuple(
            sum(column // 4 == node for column in columns) for node in range(2)
        )
        occupancy[counts] = occupancy.get(counts, 0) + 1
    common = nonzero[0]
    for coefficient in nonzero[1:]:
        common = sp.gcd(common, coefficient)
    result = {
        "charts": sp.binomial(pencil.cols, pencil.rows),
        "nonzero_root_charts": len(nonzero),
        "occupancy": occupancy,
        "gcd": sp.factor(common),
        "all_divisible_by_m_difference_squared": all(
            sp.rem(
                sp.Poly(coefficient, m0),
                sp.Poly((m0 - m1) ** 2, m0),
            ).is_zero
            for coefficient in nonzero
        ),
    }
    print(result, flush=True)
    return result


if __name__ == "__main__":
    run()
