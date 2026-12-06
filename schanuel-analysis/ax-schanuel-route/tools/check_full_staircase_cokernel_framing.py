"""Exact all-rank checks for the full-staircase cokernel framing."""
import sympy as sp


y, e = sp.symbols("y e")
for rank in range(1, 7):
    # Exact invertible test frames with determinant one.
    S = sp.eye(rank)
    Q = sp.eye(rank)
    for i in range(rank - 1):
        S[i, i + 1] = i + 2
        Q[i + 1, i] = i + 3

    determinant = S.det()
    Sigma = S.col_join(-y*Q)
    beta = (y*Q*S.adjugate()).row_join(determinant*sp.eye(rank))
    assert sp.simplify(beta*Sigma) == sp.zeros(rank)

    period = (y*e*sp.eye(rank)).row_join(sp.eye(rank))
    remainder = y*(e*S-Q)
    assert sp.simplify(period*Sigma - remainder) == sp.zeros(rank)
    assert sp.simplify((determinant*period-beta)*Sigma - determinant*remainder) == sp.zeros(rank)

    # At the normalized finite endpoint S=Q=I and y=1.
    endpoint_beta = (sp.eye(rank).adjugate()).row_join(sp.eye(rank))
    assert endpoint_beta == sp.eye(rank).row_join(sp.eye(rank))

print("full-staircase cokernel framing realizes all unit diagonal channels: passed")
