# Exponential-polynomial Casoratian interface

## 1. Why the spectral ratio enters only structurally

For spectral degree one, write `P(Z,W)=P_0(Z)+W P_1(Z)`. Since
`D=partial_Z+W partial_W`,

```text
D^k P = partial_Z^k P_0
       + W (partial_Z+1)^k P_1.                         (1)
```

At node `m`, with `W=b q^m` and `Z=mU+V`, every coefficient in the node
packet is therefore a linear combination of exponential-polynomial sequences

```text
m^r,       q^m m^s.                                    (2)
```

Their discrete Wronskians are confluent Vandermonde determinants. The first
two three-node blocks are

```text
det(1,m,q^m)_(m=0,1,2)       = (q-1)^2,
det(1,q^m,m q^m)_(m=0,1,2)   = q(q-1)^2.                (3)
```

Thus every fraction-free node interpolation step is invertible after
localizing at `q(q-1)`. Higher spectral degree replaces the two eigenvalues
`1,q` by `1,q,...,q^B`; its Casoratian contributes only the expected
Euler--Vandermonde factors `q^i-q^j` and factorials.

## 2. Layer behavior seen exactly

View each orbit column as a linear operator from the coefficient space to the
curve-output space and take the span of these operators.

For `A=1`, the operator spaces at `q=2,3,-1` all have dimension 12 and their
pairwise joint spans still have dimension 12. Hence they are the same operator
space; the spectral ratio can be removed by a localized column change in the
base layer.

For `A=2`, each space has dimension 18, while the joint span of two distinct
ratios has dimension 24. Their intersection therefore has dimension 12,
numerically matching the preceding layer. Exact support analysis shows that
this intersection is **not** the old layer: it still acts on the highest
inputs and outputs. The six-direction induction can therefore exist only in
the associated graded of the additive-degree filtration, not in the raw
operator space. See `OPERATOR-SPACE-MAPPING-CONE-BARRIER.md`.

## 3. Precise mapping-cone target

Let `gr E_A(q)` be the associated-graded orbit-column module for the additive
degree filtration. The desired structural statement is an exact sequence
after localization:

```text
0 -> gr E_(A-1)(q) -> gr E_A(q) -> Q_A(q) -> 0,        (4)
```

where `Q_A(q)` is a six-generator top-layer packet and its node transition
matrices are built from the Casoratians in (3). On exterior powers, (4) must
induce the four combinatorial branches

```text
C = 1 + 2 z C^2 + z C^3 + z^2 C^4.                    (5)
```

If the induced exterior mapping cone is strict, induction on (5) proves that
the Plucker coefficient map is onto the nested-tail flag module over
`Z[q,q^(-1),(q-1)^(-1)]`.

This formulation identifies the remaining work sharply: construct the
exterior mapping cone and show that its four diagonal blocks are precisely
the four terms of (5). The arithmetic invertibility of each node block is
already explained by the confluent Vandermonde formulas, so no
coefficient-dependent denominator can enter.
