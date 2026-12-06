# Cyclic frequency modules and exact chart homology

## 1. The full exponential-polynomial module

Let

```text
E=direct_sum_(v=0)^(B-1) exp(lambda_v z)K[z],      (1.1)
```

where the `lambda_v` are distinct.  As a module over the multiplication
ring `K[z]`, `E` is free of rank `B`.

For `h>=1`, put

```text
V_h=direct_sum_v exp(lambda_v z)K[z]_(<h).         (1.2)
```

It is stable under `D=partial_z`.

### THEOREM 1.1 -- CYCLIC PRIMARY THICKENING

As a `K[D]`-module,

```text
V_h is cyclic,
V_h isomorphic to K[D]/(P(D)^h),                  (1.3)
P(X)=product_v(X-lambda_v).                        (1.4)
```

### Proof

On the `v`-th summand, `D` is one Jordan block of size `h` with eigenvalue
`lambda_v`.  Hence the minimal polynomial on `V_h` is

```text
product_v(X-lambda_v)^h=P(X)^h.
```

Its degree is `Bh=dim V_h`.  Therefore the rational canonical form consists
of one companion block, which is equivalent to cyclicity and (1.3).

An explicit cyclic vector is obtained by summing nonzero multiples of the
top vectors `exp(lambda_vz)z^(h-1)` over all roots.

### COROLLARY 1.2

Every layerwise identity `P(D)^hT_h=0` is one cyclic recurrence chain, not
`B` unrelated relations.  The `B` frequency eigenlines are compressed into
the single characteristic polynomial `P^h`.

## 2. Homology of the chart matrix

Use the lower-chart matrix `J(s)` of note 72 and form the two-periodic
complex over `E tensor K[s]` with differential

```text
delta=zJ(s).                                       (2.1)
```

### THEOREM 2.1 -- EXACT CHART HOMOLOGY

In every homological parity,

```text
H(delta)
 =K[s](1,-s)^T tensor (E/zE).                     (2.2)
```

Its frequency factor is `B`-dimensional. The quotient has a canonical
constant-polynomial section

```text
E/zE -> E_B=span {exp(lambda_v z)},               (2.3)
```

and `P(D)` annihilates the image of that section.

### Proof

By Theorem 3.1 of note 72,

```text
ker J=im J=K[s](1,-s)^T.
```

Since `E` is free over the domain `K[z]`, multiplication by `z` is
injective.  Thus

```text
ker(zJ)=K[s](1,-s)^T tensor E,
im(zJ)=K[s](1,-s)^T tensor zE.
```

Their quotient is (2.2). Choosing the unique representatives of polynomial
degree zero gives (2.3), and those representatives are killed by `P(D)`.
The quotient itself is not a `K[D]`-module, because `D` does not preserve
`zE`; the normal-ordering correction in Section 3 is essential.

## 3. Polynomial thickening of chart homology

The inclusions

```text
V_h subset V_(h+1),
zV_h subset V_(h+1)                               (3.1)
```

have dimensions

```text
dim V_h=Bh,
dim(V_(h+1)/zV_h)=B.                              (3.2)
```

Thus each new polynomial layer adds exactly one copy of the simple
frequency packet.  The transition is not `K[D]`-linear; its failure is
exactly

```text
[P(D)^h,z]=hP'(D)P(D)^(h-1),                      (3.3)
```

the coupling already proved in notes 57 and 62.

### COROLLARY 3.1 -- ONE NEW CHART CHAIN PER LAYER

After normal ordering by (3.3), polynomial thickening introduces one new
cyclic `P^h` recurrence chain on each angular chart and no additional
frequency-primary homology.

This proves the local frequency part of `CHART-TOTAL-EXACTNESS`.

## 4. Generator ledger

There are two angular charts.  The cyclic homology calculation therefore
gives two baseline generators in every block after the first.  At the first
block, the two extremal generators on each chart give four chains.  The odd
Veronese shifts contribute one additional extremal class on each chart in
blocks `3,5,7,...`.

The resulting series is

```text
4x+2x^2/(1-x)+2x^3/(1-x^2)
 =(4x+2x^2)/(1-x^2).                              (4.1)
```

This recovers the proposed `4,2,4,2,...` ledger from exact local homology,
not from finite rank data.

## 5. Remaining global issue

The chart calculation proves that neither frequency splitting nor
non-extreme polynomial thickening creates extra local generators.  To turn
(4.1) into the global row-rank formula one must still verify that:

1. lower and upper cyclic generators glue by the reflection in note 62;
2. their overlap has no Cech `H^1` away from the cone vertex;
3. the vertex correction is exactly the parity Koszul module of note 64;
4. source saturation introduces only the `min(M^2,-)` truncation.

These are now gluing and finite-length questions; the local chart homology
and its frequency multiplicities are closed.
