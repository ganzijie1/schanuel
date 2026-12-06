"""Exact finite models for the primitive-component Katz Gram construction."""
import sympy as sp


for r in range(1, 8):
    width = r + 3
    # A full-row-rank rational model and a conjugation permutation.
    F = sp.Matrix([[sp.Integer((v + 1) ** i) for v in range(width)] for i in range(r)])
    J = sp.zeros(width)
    for v in range(width):
        J[v, width - 1 - v] = 1
    assert J.det() in (1, -1)
    assert J*J == sp.eye(width)

    # At a real model point conjugation can be represented by the identity
    # after choosing one vector from each paired real basis.
    positive_gram = F*F.T
    assert positive_gram.det() > 0

    # Abstract Newton/Katz transport: NF=DB implies N(FJF^t)N^t=D(BJB^t)D.
    N = sp.eye(r)
    for i in range(1, r):
        N[i, i - 1] = -i
    D = sp.diag(*[7**i * sp.factorial(i) for i in range(r)])
    B = D.inv()*N*F
    component_gram = F*J*F.T
    assert sp.simplify(N*component_gram*N.T - D*(B*J*B.T)*D) == sp.zeros(r)

    matched = component_gram.row_join(sp.zeros(r)).col_join(
        sp.eye(r).row_join(component_gram)
    )
    assert sp.factor(matched.det() - component_gram.det()**2) == 0

print("primitive-component Hermitian Gram and Katz transport: passed")
