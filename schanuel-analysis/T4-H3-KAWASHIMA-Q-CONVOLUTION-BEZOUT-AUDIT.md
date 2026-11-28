# Kawashima whole-row q-convolution Bezout audit

Date: 2026-11-28

This note tests the full endpoint-normalized `k=1` Kawashima row, not only
its scalar endpoint grade.  Every assertion below is separated into an
all-`s` proof, a finite exact computation, or an open statement.

```text
ENDPOINT_NORMALIZED_WHOLE_ROW_MODEL:                 PROVED
LAST_CHANNEL_TOP_COEFFICIENT:                        -q^s/(s-1)!  PROVED
PURE_Q_FINITE_DIFFERENCE_COMMON_DEGREE_DROP:          IMPOSSIBLE  PROVED
NEW_ROOT_SKELETON_ADJACENT_TELESCOPING:              PROVED
ADJACENT_TELESCOPER_WHOLE_ROW_DEGREE_DROP:            IMPOSSIBLE  PROVED
ARBITRARY_AFFINE_Q_COMBINATION_TOP_BAND_S3_TO_S12:    IMPOSSIBLE  EXACT
ARBITRARY_AFFINE_Q_COMBINATION_TOP_BAND_ALL_S:        CONJECTURAL
BINOMIAL_EXTRAPOLATION_HEIGHT_IMPROVEMENT_S3_TO_S12:  NOT_OBSERVED
UNIFORM_SUBQUADRATIC_INTEGER_HEIGHT:                 OPEN
```

## 1. Whole-row coordinates

For `floor(s/2)<=q<s`, let

```text
U_(s,q,j)(t) = sum_(h=0)^q c_(s,q;h,j) (1+t)^h,
S_(s,q,j)(t) = t^(s-q) U_(s,q,j)(t).
```

The endpoint normalization is

```text
c_(s,q;q,0)=1,             c_(s,q;q,j)=0  (j>0).
```

Thus `S_(s,q,0)` has marked coefficient `1` at `t^s`, while all other
coordinates have degree at most `s-1`.  A constant combination has marked
endpoint one exactly when its `q`-weights sum to one.

All scans use the complete vector

```text
( [t^d]S_(s,q,j) : 0<=j<s, 0<=d<s ; marked t^s coefficient ).
```

No scalar-grade projection is made.

## 2. An all-s obstruction visible in one channel

Take the last logarithmic channel `j=s-1`.  Its Taylor index is `m=0`.
The coefficient of `t^(s-1)` can only come from the old root `h=q-1`.
At this root the constant analytic factor is

```text
-1/((q-1)!)^s.
```

Endpoint normalization multiplies by `(q!)^s`, and the divided derivative
contributes `1/(s-1)!`.  Therefore

```text
[t^(s-1)] S_(s,q,s-1)(t) = -q^s/(s-1)!.              (2.1)
```

For a forward difference of order `r`, (2.1) becomes

```text
-Delta^r(q^s)/(s-1)!.
```

For `q>=1` and `1<=r<=s`, this is nonzero: expanding `q^s` in falling
factorials gives a positive linear combination after applying `Delta^r`.
The admissible packet has fewer than `s+1` layers, hence every usable pure
finite difference retains a nonzero `t^(s-1)` coefficient in this channel.

Consequently, no binomial `q`-difference can lower the degree in all
nonendpoint channels simultaneously.  This is an all-`s` theorem, not a
finite-data inference.

## 3. What the adjacent telescoper actually cancels

The new-root part of channel zero is

```text
B_(s,q)(t)=t^(s-q)(1+t)^q.
```

It satisfies the exact fraction-free identity

```text
t B_(s,q+1) - (1+t) B_(s,q) = 0.                     (3.1)
```

So the natural adjacent operation

```text
R_(s,q,j)=t S_(s,q+1,j)-(1+t)S_(s,q,j)               (3.2)
```

does cancel both the degree-`s+1` endpoint and the whole new-root skeleton.
It does not lower the full row.  Applying (2.1) to the last channel gives

```text
[t^s]R_(s,q,s-1)
  = -((q+1)^s-q^s)/(s-1)! != 0.                      (3.3)
```

Thus (3.1) merely transfers the top term from the marked channel to an old-
root channel.  The root-dependent adjacent kernel in the local recurrence
cannot be replaced by this common scalar telescoper without paying a
full-degree residual.

This does not rule out a matrix-valued or root-adapted fraction-free
recurrence.  It rules out the simplest scalar `t/(1+t)` recurrence as the
missing whole-row height mechanism.

## 4. Arbitrary affine combinations: exact finite rank test

For a packet of `n=s-floor(s/2)` layers, form the `n x n` matrix

```text
M_(ell,q)=[t^(s-1)]S_(s,q,s-n+ell),
0<=ell<n,  floor(s/2)<=q<s.                           (4.1)
```

If `M` is nonsingular, weights that kill the top nonendpoint degree in all
channels must all be zero.  They therefore cannot also sum to one.

Exact rational determinants of (4.1) are nonzero for every `3<=s<=12`.
Hence in this range even arbitrary rational weights, using every admissible
layer, cannot kill a single common top band.  Any shorter support is also
impossible because it is a subset of independent columns.

The structural form of this determinant is useful.  Up to nonzero row and
column factors and a common unit lower-triangular coefficient transform, it
is

```text
det( [z^m] product_(a=q0)^(q-1) (1-z/a)^(-s) )
    _(q=q0,...,q0+n-1; m=0,...,n-1).                 (4.2)
```

Equivalently its entries are complete homogeneous functions of nested
positive alphabets, each new layer adjoining `s` copies of `1/q`.
Strict positivity of (4.2) for all `s,q0,n` would prove the arbitrary-affine
obstruction uniformly.  A planar-network/flagged-Schur proof is plausible,
but is not supplied here; the all-`s` statement is therefore marked
conjectural.

## 5. Exact low-memory scan

`best single` is the smallest primitive whole-row height bit length among
the layers.  `best extrap` is the smallest bit length among consecutive
Lagrange/binomial extrapolations with endpoint sum one.  The scan did not
optimize over every rational affine weight, because Section 4 shows that no
such weight can produce the requested common degree drop.

| `s` | layers | max common band, `Delta^r` | max common band, affine binomial | best single bits | best extrap bits |
|---:|---:|---:|---:|---:|---:|
| 3 | 2 | 0 | 0 | 2 | 5 |
| 4 | 2 | 0 | 0 | 10 | 15 |
| 5 | 3 | 0 | 0 | 13 | 20 |
| 6 | 3 | 0 | 0 | 26 | 37 |
| 7 | 4 | 0 | 0 | 30 | 47 |
| 8 | 4 | 0 | 0 | 53 | 74 |
| 9 | 5 | 0 | 0 | 59 | 82 |
| 10 | 5 | 0 | 0 | 94 | 123 |
| 11 | 6 | 0 | 0 | 101 | 138 |
| 12 | 6 | 0 | 0 | 126 | 166 |

Every adjacent residual (3.2) has degree exactly `s`, as predicted by
(3.3).  Its primitive height is also larger than the best input height in
every scanned case.  This height observation is finite evidence only.

## 6. Consequence for the Bezout program

Constant `q`-convolution and the obvious scalar adjacent telescoper are not
the missing prime-full whole-row Bezout mechanism.  Both encounter an
explicit last-channel obstruction before denominator estimates matter.

The viable next objects are narrower:

1. a channel-mixing matrix recurrence, rather than one scalar multiplier;
2. root-adapted fraction-free convolution using the exact kernels
   `K_(s,q,h;r)` before the binomial transform;
3. a combination that targets integer height directly without requiring a
   common degree drop; or
4. proof of (4.2), which would close the constant-affine route negatively
   for all `s` and prevent further work on that branch.

None of the results above supplies `log H_s=o(s^2)`.

## 7. Reproduction

```powershell
python computations/check_t4_h3_kawashima_q_convolution.py
```

The checker uses exact `Fraction`/SymPy rational arithmetic, holds only the
current `s` packet in memory, verifies (2.1) and (3.3) symbolically at every
scanned index, freezes the reported height data, and checks the determinants
in (4.1) exactly.
