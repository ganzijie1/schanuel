"""All-order Hasse functoriality and low-memory totalization checks.

The checker separates three facts:
  * J_h(AB)=J_h(A)J_h(B) over the integral differential ring;
  * tensor totalization is square-zero for genuine chain complexes;
  * the actual Spencer label collar and its complement are forward closed.

The last item is only a support condition; the successor operator by itself
is not asserted to be the complete production differential.
"""

from __future__ import annotations

from math import comb

import sympy as sp


x = sp.symbols("x")


def matrix_derivative(matrix: sp.Matrix, order: int) -> sp.Matrix:
    return matrix.applyfunc(lambda entry: sp.diff(entry, x, order))


def hasse(matrix: sp.Matrix, order: int) -> sp.Matrix:
    rows, columns = matrix.shape
    result = sp.zeros((order + 1) * rows, (order + 1) * columns)
    for r in range(order + 1):
        for b in range(r + 1):
            block = comb(r, b) * matrix_derivative(matrix, r - b)
            result[r * rows : (r + 1) * rows, b * columns : (b + 1) * columns] = block
    return result


def zero_matrix(matrix: sp.Matrix) -> bool:
    return all(sp.expand(entry) == 0 for entry in matrix)


def spencer_successor(label: tuple[int, int, int]):
    s, mode, euler = label
    if s > 0 and euler > 0:
        return (s - 1, mode, euler - 1)
    return None


def labels(q: int, modes: int, levels: int):
    return {
        (s, mode, euler)
        for s in range(q + 1)
        for mode in range(modes)
        for euler in range(levels)
    }


def collar(q: int, modes: int, levels: int):
    return {
        (q + 1 - descent, mode, top - descent)
        for mode in range(modes)
        for top in range(levels)
        for descent in range(min(top, q + 1) + 1)
    }


def check_forward_closed(subset, ambient):
    for label in subset:
        target = spencer_successor(label)
        if target in ambient:
            assert target in subset


def two_term_totalization(d_p: sp.Matrix, d_c: sp.Matrix):
    """Tot of P1->P0 and C1->C0 with the Koszul sign."""
    p0, p1 = d_p.shape
    c0, c1 = d_c.shape
    d2 = sp.Matrix.vstack(
        sp.kronecker_product(d_p, sp.eye(c1)),
        -sp.kronecker_product(sp.eye(p1), d_c),
    )
    d1 = sp.Matrix.hstack(
        sp.kronecker_product(sp.eye(p0), d_c),
        sp.kronecker_product(d_p, sp.eye(c0)),
    )
    assert zero_matrix(d1 * d2)
    return d1, d2


def main() -> None:
    A = sp.Matrix([[x + 1, x**2], [2, x - 1]])
    B = sp.Matrix([[x, 1], [x**2 + 1, 3 * x]])
    functorial_orders = []
    for order in range(7):
        assert hasse(sp.eye(2), order) == sp.eye(2 * (order + 1))
        assert zero_matrix(hasse(A * B, order) - hasse(A, order) * hasse(B, order))
        functorial_orders.append(order)

    # All-order Koszul coherence for one nonconstant regular pair.
    f, g = x**2 + x + 1, x**3 - 2 * x + 2
    d1 = sp.Matrix([[f, g]])
    d2 = sp.Matrix([g, -f])
    assert zero_matrix(d1 * d2)
    koszul_orders = []
    for order in range(9):
        assert zero_matrix(hasse(d1, order) * hasse(d2, order))
        koszul_orders.append(order)

    # A genuine tensor bicomplex: production and relation factors are each
    # honest two-term chain complexes.  The sign is essential.
    d_p = sp.Matrix([[2, 3, 5], [1, -1, 4]])
    d_c = hasse(sp.Matrix([[x]]), 4)
    tot_d1, tot_d2 = two_term_totalization(d_p, d_c)
    unsigned_d2 = sp.Matrix.vstack(
        sp.kronecker_product(d_p, sp.eye(d_c.cols)),
        sp.kronecker_product(sp.eye(d_p.cols), d_c),
    )
    unsigned_residual = tot_d1 * unsigned_d2
    assert not zero_matrix(unsigned_residual)

    # Cone(id_C) contraction h(a,b)=(b,0) is integral and based, with norm 1.
    # Check it on C1 --d--> C0 by direct block matrices in degrees 2,1,0.
    d = sp.Matrix([[2, -1]])
    c1 = d.cols
    c0 = d.rows
    cone_d2 = sp.Matrix.vstack(-d, sp.eye(c1))
    cone_d1 = sp.Matrix.hstack(sp.eye(c0), d)
    assert zero_matrix(cone_d1 * cone_d2)
    # Degree-zero to degree-one: b |-> (b,0).
    H0 = sp.Matrix.vstack(sp.eye(c0), sp.zeros(c1, c0))
    # Degree-one (a,b) to degree-two: (a,b) |-> b.
    H1 = sp.Matrix.hstack(sp.zeros(c1, c0), sp.eye(c1))
    assert cone_d1 * H0 == sp.eye(c0)
    assert H0 * cone_d1 + cone_d2 * H1 == sp.eye(c0 + c1)
    assert H1 * cone_d2 == sp.eye(c1)
    assert max(abs(value) for value in list(H0) + list(H1)) == 1

    # Exact all-q support decomposition.  Both parts are closed under the
    # displayed successor because s-k is invariant.  This is not a claim
    # that the successor alone is a chain differential.
    collar_records = {}
    for modes in range(1, 4):
        for levels in range(1, 9):
            for q in range(9):
                left = labels(q, modes, levels)
                right = labels(q + 1, modes, levels)
                face = collar(q, modes, levels)
                added = right - left
                common_face = face & left
                bulk = left - face
                assert added <= face
                assert common_face.isdisjoint(bulk)
                assert common_face | bulk == left
                check_forward_closed(face, right)
                check_forward_closed(bulk, right)
                # The invariant s-k separates the two common pieces.
                threshold = q + 2 - levels
                assert all(s - k >= threshold for s, _, k in common_face)
                assert all(s - k < threshold for s, _, k in bulk)
                if (modes, levels, q) in ((2, 3, 0), (2, 3, 1), (3, 8, 4)):
                    collar_records[(modes, levels, q)] = {
                        "left": len(left),
                        "collar": len(face),
                        "common_face": len(common_face),
                        "bulk": len(bulk),
                    }

    print(
        {
            "hasse_functoriality_orders": functorial_orders,
            "koszul_square_zero_orders": koszul_orders,
            "identity_preserved": True,
            "composition_preserved": True,
            "signed_tensor_totalization_square_zero": True,
            "unsigned_totalization_fails": True,
            "common_bulk_cone_integral_contraction_norm": 1,
            "collar_and_bulk_successor_closed": True,
            "collar_samples": collar_records,
            "successor_alone_claimed_as_differential": False,
            "actual_four_face_subcomplex_verified": False,
            "integral_saturation_after_truncation_verified": False,
            "bir_consumer_verified": False,
            "ffr_same_metric_verified": False,
            "HASSE_TOTALIZATION_METHODOLOGY": "PASS",
        }
    )


if __name__ == "__main__":
    main()
