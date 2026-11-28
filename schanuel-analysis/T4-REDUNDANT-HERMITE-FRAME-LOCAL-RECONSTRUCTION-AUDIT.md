# T4 redundant Hermite frame and local reconstruction audit

Date: 2026-11-28

## 0. Verdict

For the literal ordinary-derivative matrix

```text
J[h;(i,j)]=(h)_i j^(h-i),
0<=h<T, 0<=i<m, 0<=j<W,
```

put `L_W=ker(J) intersect Z^(mW)`.  Two useful facts can be proved without
changing this lattice.

First, let

```text
r=ceil(T/m),       R=ceil((W+r)/2).
```

The left and right `R`-node windows cover all nodes and overlap in at least
`r` nodes.  Their overlap jet columns have rank `T`; consequently

```text
ker_Q(J_W)=ker_Q(J_left)+ker_Q(J_right).             (0.1)
```

Bombieri--Vaaler's product form of Siegel's lemma, applied separately to
the two literal window lattices, then gives integral vectors of infinity
norm at most

```text
H_N=exp(N/log N),                                   (0.2)
```

and hence Euclidean norm at most
`sqrt(mR)H_N=exp(N/log N+O(log N))`.  Their rational span `U_N` has

```text
codim_(ker J_W) U_N <= N^(17/10+o(1)).              (0.3)
```

Thus active redundancy really does produce a large stable integral frame:
it covers all but a lower-order fraction of the `N^(7/4+o(1))` kernel
directions.  This is stronger than merely producing one short Siegel
vector.  It is not yet enough for rank-one near-semistability, since a
nonzero quotient class may annihilate all of `U_N` and live entirely in the
exceptional `N^(17/10+o(1))`-dimensional state.

Second, the natural minimal-memory local reconstruction is strictly too
expensive.  On the cofinal balanced family

```text
T=mR-1,
```

the `R`-node local kernel has rank one.  Its unique primitive circuit has,
among its highest-derivative coordinates, exact ratios

```text
|c_(m-1,j)|/|c_(m-1,0)|=binom(R-1,j)^m.             (0.4)
```

Hence

```text
log ||c|| >= m((R-1)log 2-log R)=Omega(mR)=Omega(T). (0.5)
```

At the active scale `T=N^(27/20+o(1))`, this is not `o(N)`.  Therefore the
shortest-window Hermite circuit, the minimal-state convolutional parity
check, and its sliding translates cannot supply the desired integral
rational spanning family.  A successful frame theorem must use genuinely
larger-window redundancy and must also eliminate the exceptional space in
(0.3); ordinary local reconstruction alone does neither.

```text
TWO_OVERLAPPING_FULL_RANK_WINDOWS_SPAN_GLOBAL_KERNEL: PROVED
BV_SHORT_INTEGRAL_FRAME_INF_NORM:                     exp(N/log N)
BV_SHORT_FRAME_EXCEPTIONAL_DIMENSION_POWER:           17/10
BV_SHORT_FRAME_RATIONAL_SPAN_IS_FULL:                  FALSE
MINIMAL_BALANCED_WINDOW_CIRCUIT_HEIGHT:                exp(Omega(T))
MINIMAL_MEMORY_LOCAL_RECONSTRUCTION_IS_SUBCRITICAL:    FALSE
LARGER_WINDOW_EXCEPTIONAL_STATE_ELIMINATION:           OPEN
ACTIVE_RANK_ONE_NEAR_SEMISTABILITY:                    OPEN
SCHANUEL_PROVED:                                       FALSE
```

## 1. Exact two-window gluing

We use the following elementary lemma.  Let `A` be a matrix with column
sets `I` and `K`, assume `I union K` is the full set, and suppose the columns
in `I intersect K` span the full row space.  Then

```text
ker A=ker A_I+ker A_K                              (1.1)
```

after extending the two local kernels by zero.  Indeed, for `x in ker A`,
the image of its `I\K` part is the negative of the image of its `K\I`
part.  Lift that common image through the overlap columns and subtract/add
the lift on the two sides.  This splits `x` into the two local kernels.

For consecutive confluent jets, `r=ceil(T/m)` complete nodes contain at
least `T` columns.  Taking all derivative orders at the first `r-1` nodes
and the required initial derivative orders at the last node gives a square
confluent Vandermonde matrix.  Its determinant is

```text
prod_j prod_(i<q_j) i! * prod_(j<k)(k-j)^(q_j q_k), (1.2)
```

which is nonzero.  The overlap in (0.1) therefore has row rank `T`, so
(1.1) proves (0.1) over `Q`.  No cyclic replacement, Hasse normalization,
or unsaturated image lattice is used.

## 2. The large short subframe

For one `R`-node window put

```text
n=mR,        e=n-T,        C_R=covol(ker(J_R) intersect Z^n).
```

Bombieri--Vaaler gives `e` rationally independent integral solutions
`k_1,...,k_e` with

```text
prod_a ||k_a||_infinity <= C_R.                     (2.1)
```

The gcd of the maximal minors is already included in `C_R`; dropping it
would only weaken (2.1).  Since every nonzero integral vector has infinity
norm at least one, at most

```text
b_R=floor(log C_R/log H_N)                          (2.2)
```

of these vectors can have norm greater than `H_N`.  Thus the short vectors
span a subspace of codimension at most `b_R` in the local kernel.

For `j<R`, `h<T`, and `i<m`,

```text
|(h)_i j^(h-i)| <= T^m max(1,R)^T.
```

Hadamard applied to the `T` rows gives

```text
log C_R
 <=T[m log T+T log(max(1,R))+(1/2)log(mR)].         (2.3)
```

With the active exponents

```text
m=N^(6/5+o(1)),  W=N^(11/20+o(1)),
T=N^(27/20+o(1)), R=N^(11/20+o(1)),
```

the right side of (2.3) is `N^(27/10+o(1))`.  Since
`log H_N=N/log N=N^(1+o(1))`, (2.2) gives

```text
b_R <= N^(17/10+o(1)).                              (2.4)
```

Let `U_left,U_right` be the short subspaces.  Equation (1.1), followed by
the quotient map, gives the general codimension inequality

```text
codim_(ker J_W)(U_left+U_right)
 <=codim U_left+codim U_right<=2b_R.                (2.5)
```

This proves (0.3).  It also locates the exact remaining problem: one needs
an observability/Popov statement showing that the exceptional local states
from distinct windows cannot align, or a separate integral frame for their
global sum.  Dimension counting alone cannot assert this.

## 3. Exact minimal-window obstruction

Assume `T=mR-1` and use all ordinary derivative columns
`i=0,...,m-1` at the `R` nodes.  There are `T+1=mR` columns, so the kernel
is generated by the signed maximal minors.  Delete the highest derivative
column at node `j`.  Formula (1.2), with the multiplicity at `j` reduced
from `m` to `m-1`, gives a cofactor `c_(m-1,j)`.  Comparing it with the
cofactor at node zero cancels every derivative factorial and leaves

```text
abs(c_(m-1,j)/c_(m-1,0))
 =[(R-1)!/(j!(R-1-j)!)]^m.                          (3.1)
```

After division by the common content, the endpoint coordinate remains a
nonzero integer.  Therefore the primitive height is at least the maximum
ratio in (3.1).  The elementary central-binomial estimate

```text
binom(R-1,floor((R-1)/2))>=2^(R-1)/R
```

proves (0.5).

This obstruction is intrinsic to minimal support: the local kernel is one
dimensional, so no alternative integral basis or unimodular reduction can
shorten its primitive generator.  Forney/Popov minimal-basis language
organizes its sliding translates but does not change their projective
height.  Larger windows have positive excess dimension and are not refuted
by (0.5); Section 2 records exactly how much they already achieve.

## 4. Relation to the desired rank-one bound

If integral vectors of norm `exp(o(N))` rationally spanned the entire
literal kernel, then for each nonzero quotient class `y` one of them would
have a nonzero integral pairing with `y`, proving

```text
lambda_1(L_W^dual)>=exp(-o(N)).                      (4.1)
```

Because `log sigma=N^(19/20+o(1))=o(N)`, (4.1) is already sufficient for

```text
lambda_1(L_W^dual)>=sigma^(-1)exp(-o(N)).            (4.2)
```

The subframe in Section 2 proves this detection only outside the annihilator
of its exceptional state.  It must not be advertised as (4.1).  Conversely,
Section 3 proves that insisting on minimal-memory circuits cannot repair the
gap.  The next valid target is therefore:

```text
ExceptionalStateObservability:
  the exceptional spaces supplied by two or more overlapping redundant
  windows have zero global intersection in the quotient, with an integral
  reconstruction cost exp(o(N)).                    (4.3)
```

## 5. Sources and reproduction

The product form (2.1) is Bombieri--Vaaler, *On Siegel's lemma*, Inventiones
Mathematicae 73 (1983), 11--32, DOI `10.1007/BF01393823`.  The minimal-basis
terminology is consistent with Forney, *Minimal bases of rational vector
spaces with applications to multivariable linear systems*, SIAM Journal on
Control 13 (1975), 493--520.  Neither source supplies (4.3); all quantitative
claims above are derived for the literal jet matrix.

Run:

```powershell
python computations/check_t4_redundant_hermite_frame_local_reconstruction.py
```

The checker verifies the two-window kernel identity on exact confluent jet
matrices, the cofactor circuit and ratio (0.4), the primitive height lower
bound, the Hadamard/Bombieri--Vaaler exponent ledger, and all status markers.
