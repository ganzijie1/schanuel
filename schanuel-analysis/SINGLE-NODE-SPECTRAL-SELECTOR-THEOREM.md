# Single-node spectral-selector theorem

## 1. Origin-filtered polynomial

Write

```text
P(Z,W)=sum_(j=0)^B p_j(Z)W^j,       deg p_j<=A,
```

and suppose the first `T>A` invariant jets of `P` vanish at `(0,1)`.  The
origin condition is equivalently

```text
sum_j e^(jZ)p_j(Z)=O(Z^T).
```

In particular `p_0` is determined, through degree `A`, by the positive
spectral colors.  A nonzero `P` has at least one nonzero `p_j` with `j>=1`.

At a fixed translated node, put `z=mU+tV`, `w=2^m3^t`, and

```text
F_k(z)=(D^kP)(z,w),       D=partial_Z+W partial_W.
```

Let `E` denote forward shift in the jet index: `E F_k=F_(k+1)`.

## 2. Exact selector

For every `k>A`, the color-zero contribution has disappeared and

```text
F_k(z)=sum_(j=1)^B w^j (partial_z+j)^k p_j(z).          (1)
```

Let `J` be the largest index with `p_J!=0`, put `d=deg p_J`, and let `a` be
its leading coefficient.  Define

```text
Q_J(X)=(X-J)^d product_(ell=1)^(J-1)(X-ell)^(A+1).     (2)
```

Then, for every base index `k_0>A`,

```text
Q_J(E)F_(k_0)
 =w^J J^k_0 d! a ((J-1)!)^(A+1).                      (3)
```

### Proof

On spectral color `ell`, the operator `E-ell` acts as `partial_z`.
Consequently the factor `(E-ell)^(A+1)` kills `p_ell` for every `ell<J`.
There are no colors above `J`.  On color `J`, `(E-J)^d` differentiates
`p_J` to the constant `d!a`; every remaining factor then acts on that
constant by multiplication by `(J-ell)^(A+1)`.  Their product is
`((J-1)!)^(A+1)`.  Finally, the base shift already present in `F_(k_0)`
acts on the resulting constant by `J^k_0`.

Thus the fixed-polynomial point-value matrix always has an integral
certificate of the constant row.  This proves pointwise rank-one strictness
without a full Plucker flag, a curve multiplier, or more than one node,
provided sufficiently many consecutive jets are available.

## 3. Projective ratio

All roots of `Q_J` are positive integers, so its coefficient `l1` norm is

```text
||Q_J||_1
 =(J+1)^d product_(ell=1)^(J-1)(ell+1)^(A+1)
 =(J+1)^d (J!)^(A+1).                                 (4)
```

Taking the smallest allowed base `k_0=A+1`, equations (3) and (4) give the
exact cancellation

```text
||Q_J||_1/|Q_J(E)F_(k_0)|
 = (J+1)^d/(w^J d! |a|).                              (5)
```

The apparent spectral discriminant cost `A J log J` cancels completely.
After projectivizing the leading coefficient, the remaining archimedean
cost is at most

```text
O(A log(B+2)),                                         (6)
```

This is below the Roy smallness exponent because `t_0<u`.

## 4. The exact obstruction

The selector degree is

```text
R=d+(J-1)(A+1)<=AB+A.                                 (7)
```

A single retained node supplies only `K=N^kappa` consecutive jets, while
`AB=N^(t_0+t_1)` and `t_0+t_1>kappa`.  Hence (2) cannot be applied directly
inside one Roy node.

The early-node packet has

```text
L asymp AB/K,        LK asymp AB.                      (8)
```

so it has exactly the total capacity required by (7).  The remaining
analytic-algebraic lemma is now precise:

> **Distributed spectral-selector lemma.**  Realize the functional (3), or
> an adjacent primitive equivalent of it, from `L` translated blocks of `K`
> jets, with projective ratio bounded by (5) times one block-Hermite/curve
> structural factor.

This is weaker than full coefficient-flag generation.  It only transports
one scalar functional for the highest active spectral color of the fixed
`P`.

The joint restriction matrix that performs this transport is now explicit;
see `DISTRIBUTED-SPECTRAL-SELECTOR-MATRIX.md`.  Small exact models show that
one square chart has a nonconstant translation determinant, while one
adjacent node-block exchange produces a second chart coprime to the first.
This reduces the transport problem to a two-chart rank-one mapping cone.

## 5. Arithmetic interface

If the adjacent Smith index obeys the Hasse--Smith target

```text
log a(P)<=log(K!)+O_G(B^2 log(B+2)+L^2+h_entry),
```

then (5), the distributed selector, and the projective syzygy-ratio lemma
give a total logarithmic cost

```text
N^(kappa+o(1))+N^(t_0+o(1))=o(N^u).
```

Thus only two linked statements remain in this branch: distributed selector
transport and the one-copy local Smith bound.  The qualitative rank-one
strictness and the dangerous spectral-height cancellation are already exact.

`computations/single_node_spectral_selector.py` verifies (1)--(5) exactly in
small symbolic examples.
