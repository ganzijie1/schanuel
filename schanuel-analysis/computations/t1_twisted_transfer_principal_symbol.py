"""Exact audit of the invertible principal symbol of the two-window transfer.

The proof is in T1-MULTIGENERATOR-TWISTED-ZIGZAG.md.  This script only
checks the identities on a bounded grid and constructs the Euclidean-division
model of the color operator independently of the full selector matrix.
"""

import sympy as sp

from distributed_spectral_selector_matrix import U, selector_matrix


Y = sp.symbols("Y")


def euclidean_color_transfer(B: int) -> sp.Matrix:
    """Return Q in the value basis at eta_j=2^j."""
    c = B + 1
    nodes = [sp.Integer(2) ** j for j in range(c)]
    G = sp.prod(Y - eta for eta in nodes)
    inverse = sp.invert(Y**c, G)

    # Columns first use the monomial basis p=Y^k.  If
    # q=Y^(-c)p mod G and Y^c q-p=G s, then Qp at eta is
    # eta G'(eta)s(eta).
    monomial_columns = []
    for k in range(c):
        p = Y**k
        q = sp.rem(inverse * p, G, domain=sp.QQ)
        s, remainder = sp.div(Y**c * q - p, G, domain=sp.QQ)
        assert remainder == 0
        monomial_columns.append(
            sp.Matrix(
                [eta * sp.diff(G, Y).subs(Y, eta) * s.subs(Y, eta) for eta in nodes]
            )
        )
    monomial_map = sp.Matrix.hstack(*monomial_columns)
    vandermonde = sp.Matrix([[eta**k for k in range(c)] for eta in nodes])
    return sp.simplify(monomial_map * vandermonde.inv())


def audit(A: int, B: int) -> dict[str, object]:
    c = B + 1
    n = (A + 1) * c
    raw = selector_matrix(A, B, 2 * c, A + 1)
    first = raw[:, :n]
    second = raw[:, n:]
    F = sp.simplify(first * first.subs(U, 0).inv())
    G = sp.simplify(second * second.subs(U, 0).inv())
    transfer_one = sp.simplify((G - F).diff(U).subs(U, 0))
    Q = euclidean_color_transfer(B)

    assert Q.det() != 0
    nodes = [sp.Integer(2) ** j for j in range(c)]
    Gamma = sp.prod(Y - eta for eta in nodes)
    predicted_determinant = sp.prod(nodes) ** (1 - c) * sp.prod(
        sp.diff(Gamma, Y).subs(Y, eta) for eta in nodes
    )
    assert sp.factor(Q.det() - predicted_determinant) == 0
    for derivative in range(1, A + 1):
        rows = [color * (A + 1) + derivative for color in range(c)]
        columns = [color * (A + 1) + derivative - 1 for color in range(c)]
        assert transfer_one.extract(rows, columns) == Q
        # There are no blocks below the first superdiagonal in the jet flag.
        for input_derivative in range(derivative):
            if input_derivative == derivative - 1:
                continue
            other_columns = [
                color * (A + 1) + input_derivative for color in range(c)
            ]
            assert transfer_one.extract(rows, other_columns) == sp.zeros(c)

    assert transfer_one.rank() == A * c
    result = {
        "A": A,
        "B": B,
        "dimension": n,
        "principal_color_determinant": sp.factor(Q.det()),
        "first_transfer_rank": transfer_one.rank(),
        "expected_rank": A * c,
    }
    print(result, flush=True)
    return result


if __name__ == "__main__":
    for parameters in ((1, 1), (2, 1), (4, 1), (2, 2), (3, 2), (2, 3)):
        audit(*parameters)
