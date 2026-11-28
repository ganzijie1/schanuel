# Degree-filtration rank strata of the curve Macaulay matrix

## 1. The naive uniform-rank claim fails

Embedding every polynomial of additive degree at most `A` into one fixed
projective linear system makes every lower-degree polynomial vanish at the
boundary of that compactification. Thus affine basepoint-freeness does not
imply that the fixed maximal Macaulay matrix has constant rank on the whole
coefficient projective space.

This is visible in the exact quadratic model

```text
R=Z[U,V]/(V^2-U-1),
q_(m,k)=D^kP(mU+V,3*2^m),
m=0,1,2,
```

with multipliers `{1,V}`.

## 2. Exact structured rank law

`computations/degree_filtration_rank_scan.py` builds the symbolic matrix for
every ambient bound `1<=A<=5`. For each monomial specialization with actual
additive degree `d`, in either spectral component `W^0` or `W^1`, it proves

```text
rank M(P)=2(d+1),       rank B(P)=2d+1.                 (1)
```

The ambient matrix has shape

```text
(2A+2) x (6A+6),
```

so its rank really drops by two whenever the top additive coefficient pair
vanishes. Nevertheless the adjacent certificate rank difference remains
exactly one on every stratum.

## 3. Consequence for the kernel sheaf

The rank jumps are nested coordinate strata

```text
p_A(W)=0,
p_A(W)=p_(A-1)(W)=0,
...,
```

where `P=sum_i p_i(W)Z^i`. They are not arbitrary determinantal strata. The
special-fibre kernel directions are governed by the additive-degree
filtration, and each descent `d -> d-1` changes the target rank by a fixed
amount (two in the quadratic model; by the fixed curve degree in general).

This suggests a recursive mapping-cone construction:

1. use the leading coefficient vector `p_d(W)` to control the new boundary
   block at degree `d`;
2. identify the quotient complex with the degree-`d-1` Macaulay complex;
3. glue its certificate through the Koszul complex of the leading
   coefficients;
4. record only the elementary-modification anomaly at each layer.

If the transition matrices have polynomial size in `d,B,K`, multiplying the
layer anomalies costs `O(A log A)` plus one spectral/orbit factor, rather
than `A` times the full entry height. This is exactly the admissible scale.

## 4. Correct remaining theorem

The cover-existence problem is therefore neither a generic kernel-sheaf
flattening problem nor a constant-rank cofactor problem. It is a filtered
syzygy theorem:

> Construct an integral mapping-cone resolution compatible with additive
> degree, and prove that the adjacent determinant line changes at the
> `d -> d-1` boundary by logarithmic height `O(log d+B log(B+2))`, apart from
> the single global jet/orbit normalization cost.

Summing over `d<=A` would give `O(A log A+AB log(B+2))`; the latter must then
be reduced to the already isolated single spectral discriminant by the
spectral-annihilator or integer-valued basis. The quadratic exact ranks prove
the required filtration shape but not this transition-height theorem.

The rank law is not limited to monomials.
`computations/degree_rank_law_scan.py` verifies it for all 3280 primitive
vectors in `{-1,0,1}^8` at `A=3`, and for 2000 exact random vectors at each
of `A=4,5,6`, with no additional rank drop.
