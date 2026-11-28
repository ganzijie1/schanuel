# Origin-filtered principal-root node lower bound

## 1. The first active Mahler level

Let

```text
E=K_(A,B,T),
F_h=E intersect {deg_Z<=h},
b=B+1.
```

The perfect-system rank formula gives

```text
dim F_h=max(0,(h+1)b-T).
```

Hence the first nonzero flag level is

```text
h_0=floor(T/b).                                      (1)
```

Choose, for every `h_0<=h<=A`, a flag-adapted vector `x_h` whose top
additive coefficient is supported in one fixed spectral colour.  Such a
chain exists over `Q` by the origin-jet block splitting theorem.

## 2. A forced target monomial

The degree-`2A+2` monomial

```text
R_* = x_(h_0)^(2(h_0+1))
      product_(h=h_0+1)^A x_h^2                    (2)
```

belongs to the Mahler flag ideal.  Indeed, below `h_0` every factor lies
outside `F_d`, while for `d>=h_0` exactly `2(A-d)` factors in (2) have level
greater than `d`.  Thus all nested-tail inequalities hold, with equality
from level `h_0` onward.

## 3. Uniqueness of the lowering pattern

Use the output basis

```text
1,V,U,VU,...,U^A,VU^A,
```

on a quadratic curve whose chosen infinity filtration has
`deg U=2`, `deg V=1`.  In any determinant term contributing to the
coefficient of (2), the `2(h_0+1)` copies of `x_(h_0)` must fill the output
rows of levels `0,...,h_0`.  The two copies of every `x_h`, `h>h_0`, are
therefore forced to fill the two rows of level `h` with additive lowering
zero.

This follows either from the nested dominance inequalities or by comparing
total levels.  The input-level sum exceeds the output-level sum by exactly
`h_0(h_0+1)`, which is the maximum lowering supplied by the copies of
`x_(h_0)` assigned to levels `0,...,h_0`.  No positive lowering remains for
the higher factors.

## 4. One zero-lowering direction per additive node

At a node

```text
Z=mU+tV,       W=2^m3^t,
```

the zero-lowering part of the `k`-th invariant jet on a fixed spectral
colour `j` is the scalar `j^k(2^m3^t)^j`.  For fixed `(m,t)` and parity
`epsilon`, all jet columns are therefore proportional on the forced high
rows.  Moreover the leading coefficient of

```text
(mU+tV)^h V^epsilon
```

in the level-`h` output row is `m^h`; the `t` coordinate is invisible there.

Consequently the high-row coefficient matrix for each parity factors through

```text
(m^h)_(h=h_0,...,A).
```

Its rank is at most the number of distinct `m` values.  Therefore:

> If the actual Roy chart determinants span the complete Mahler flag ideal,
> then the node set must contain at least
> `A-h_0+1` distinct additive `m` values.                     (3)

This is a characteristic-zero obstruction and is independent of the number
of `t` layers or invariant jets.

## 5. Agreement with every finite certificate

The lower bound (3) predicts:

```text
(A,B,T)    h_0    required distinct m
(2,2,4)      1             2
(3,1,4)      2             2
(4,1,5)      2             3
(3,2,6)      2             2
(3,2,7)      2             2
(4,2,10)     3             2
(5,1,8)      4             2
(6,1,10)     5             2
```

These are exactly the observed thresholds where they were distinguished;
in particular `(4,1,5)` has rank `803/812` with two nodes and `812/812`
with three.

## 6. Asymptotic consequence

At Roy scale,

```text
A=N^t0,
T=N^s0,
B=N^t1,
h_0=N^(s0-t1+o(1)).
```

The admissible region has `s0-t1<t0`, so

```text
A-h_0+1=N^(t0+o(1)).                                (4)
```

But the Roy box contains only `N^s1` distinct `m` values and `s1<t0` in the
usable region.  Hence complete actual-node equality with the full Mahler
flag ideal is asymptotically impossible.

The associated-graded block Hermite theorem remains correct, as do all
finite full-rank certificates.  What fails is the inference that its
`A/(B+1)` capacity controls every coefficient of the complete flag ideal.
The proof architecture must now target only the partial exterior module
needed for the adjacent rank-one certificate quotient, excluding the forced
principal-root coordinate (2).
