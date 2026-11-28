# Integral node projectors from two additive shifts

## 1. The saturated three-point algebra

On the three nodes, use the integer-valued Newton basis

```text
1, M, binom(M,2).
```

It contains the three orthogonal idempotents

```text
e_2=binom(M,2),
e_1=M-2 binom(M,2),
e_0=1-M+binom(M,2).                                  (1)
```

Their values are the coordinate functions of nodes `2,1,0`, respectively.
Thus the saturated node algebra is already `Z^3`; the apparent division by
two in `binom(M,2)` is integral on the orbit lattice.

## 2. Additive realization

Let `S(A_i)=A_(i+1)` and `H(A)=L_V A+A K_partial`. Since multiplication by
`U=V^2-1` is unimodular on `Z[V]/(V^(2n))`, define

```text
nabla=L_U^(-1)(S-H).
```

The additive recurrence gives

```text
nabla(A_i)=A_i M,
binom(nabla,2)(A_i)=A_i binom(M,2).                   (2)
```

The second identity uses only `A_i,A_(i+1),A_(i+2)` and is integral. Applying
(1) to `nabla` therefore gives three explicit width-two projectors

```text
Pi_m(A_i)=A_i e_m(M),                                 (3)
```

which kill the columns at the other two nodes.

## 3. Reduction of the global obstruction

For every interior additive layer `i<=n-3`, all terms required by (3) remain
inside the coefficient range `0,...,n-1`. Hence the three curve nodes can be
separated integrally on every interior matrix layer by additive differences
of width two.

Only the last two additive layers lack enough upward shifts. The mixed
strictness problem is therefore not an unbounded node-coupling problem: it
reduces to a uniform two-layer boundary packet, together with induction on
the interior. The already proved pure highest-layer theorem handles one
face of this boundary packet; the remaining task is the mixed interaction
of levels `n-2` and `n-1`.

This is a substantially smaller target than the former all-layer mapping
cone. It also explains why three nodes, rather than the additive degree,
control the homological width.

Equation (3) is a matrix-module theorem, not yet the final exterior
strictness theorem. The left and right terms inside `H` act on individual
wedge factors; showing that their totalization is a strict Plucker chain map
is still required. What (3) proves is that this totalization has no interior
node obstruction and needs boundary data from only two additive layers.

Exact verification through `n=10` is included in
`computations/node_newton_mapping_cone.py`.
