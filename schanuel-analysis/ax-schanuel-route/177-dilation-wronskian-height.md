# Exact dilation height of the radial Wronskian

## 1. Dilation equivariance

For a positive integer `k`, let

```text
[k](x_i,y_i)=(k x_i,y_i^k).                    (1.1)
```

The algebraic radial field commutes with pullback:

```text
R([k]^*f)=[k]^*(Rf).                            (1.2)
```

At the generic point of `[k]W`, the radial Appell functions are

```text
(k x)^a (y^k)^nu (1+u)^d
 exp(k(nu dot x)u).                            (1.3)
```

The symmetric torus factors still cancel in the determinant.

## 2. Exact determinant scaling

Use the notation

```text
B=(2L+1)^m,       D=mL,       R_L=B(D+1).       (2.1)
```

The chosen-monomial factor scales by

```text
k^E_mon,       E_mon=B D(D+1)/2,               (2.2)
```

and the frequency discriminant scales by

```text
k^E_disc,      E_disc=binom(B,2)(D+1)^2.        (2.3)
```

### THEOREM 2.1 -- DILATION-WRONSKIAN SCALING

The saturated radial Wronskian at center `[k]W` is the center-one
Wronskian multiplied by

```text
k^(R_L(R_L-1)/2).                               (2.4)
```

### Proof

Equations (2.2)--(2.3) follow by scaling each additive monomial and each
frequency difference by `k`.  The slope identity of note 176 gives

```text
E_mon+E_disc=R_L(R_L-1)/2.                     (2.5)
```

QED.

Therefore the logarithmic center cost per determinant rank is exactly

```text
(R_L-1)/2 log k=O_m(T log k)                   (2.6)
```

when the radial packet is at its saturated order `T asymp R_L`.

## 3. Row normalization does not remove the cost

Replacing the local parameter `u` by `v=ku` removes `k` from the
frequencies, but row `q` is then divided by `k^q`.  The product over
`q=0,...,R_L-1` is exactly the inverse of (2.4).  Thus the factor can be
moved between the geometric determinant and the arithmetic jet lattice,
but cannot be omitted from the height ledger.

This explains why monomial pullback alone sees only `O(L log k)`, while the
full confluent jet determinant has the larger average derivative-order
cost `O(T log k)`.

## 4. Multicenter height ledger

For centers `1<=k<=N`, the average center contribution per target rank is

```text
O(T log N).                                     (4.1)
```

After adding the quotient-model and divided-power costs, the corrected
per-rank bound is

```text
O_W(NL+T log N+T log(L+T+1)+L log N).          (4.2)
```

In the scale of note 45,

```text
L=N^(m+1),       T asymp L N^(1/m),             (4.3)
```

the new term satisfies

```text
T log N/(NT)=log N/N ->0.                       (4.4)
```

Hence it does not destroy the strict multicenter analytic surplus, but it
must be present in every correct Siegel-lemma estimate.

## 5. Remaining multicenter issue

Formula (2.4) treats each irreducible center separately.  It does not prove
that the schemes `[k]W` are pairwise distinct or that their projective
closures meet with controlled Tor length.

### TARGET DILATION-COLLISION STRATIFICATION

Separate the center set into equivalence classes of coincident dilation
images and prove that either:

1. distinct classes have generic Chinese-remainder decomposition and all
   intersections contribute lower-dimensional Hilbert terms; or
2. a repeated image produces a radial/dynamical invariant algebraic
   obstruction of dimension at most `m`, excluded by note 157.

This collision target, rather than the one-center Wronskian height, is now
partially closed by note 179: distinct positive centers never have
coincident images.  The remaining issue is the quantitative degree and
height of their proper lower-dimensional intersections.

Note 180 observes that these proper intersections do not enter the kernel
upper bound or the direct-sum height estimate.  They are therefore removed
from the critical auxiliary-function path; only the anchor alternatives
remain.
