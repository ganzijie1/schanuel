# T4 overcomplete Hermite-pair parity-compression audit

Date: 2026-11-28

## 0. Verdict

There is an unconditional way to make multilevel multiplicity beat the
known codimension of the actual Waldschmidt--Roy short span.  The key is not
to ask for only `r` prescribed pairs.  Build an overcomplete pool of

```text
k=qK,                 q=A+1,
```

same-label value/normal-derivative pairs at `K` distinct return levels, and
only then apply linear matroid parity.

Let

```text
V=Q[Z,W]_(deg_Z<=A,deg_W<=B),
Lambda=ker O_T,
S_short subset Lambda,       codim_Lambda S_short<=C.
```

For distinct nonzero rational numbers `c_1,...,c_K`, with `2K<=B+1`, and
for `0<=a<=A`, define the two covectors

```text
l_(j,a)(P)=[Z^a]P(Z,c_j),
r_(j,a)(P)=[Z^a]partial_W P(Z,c_j).                  (0.1)
```

Then the `2qK` covectors in (0.1) are independent on `V`.  After restriction
to `S_short`, their total rank is at least

```text
rho>=2qK-T-C.                                         (0.2)
```

For any represented matroid whose ground set is partitioned into `k` pairs,
if the total rank is `rho`, the maximum number `nu` of complete pairs whose
`2nu` vectors are independent satisfies

```text
nu>=rho-k.                                            (0.3)
```

Consequently (0.2)--(0.3) give the exact theorem

```text
nu>=qK-T-C.                                           (0.4)
```

In particular, `qK>=T+C+r` produces `r` same-label pairs on the *actual*
short span, without a generic-position or equidistribution hypothesis.

At the active exponents

```text
q=N^(6/5+o(1)),  B=N^(3/5+o(1)),  T=N^(27/20+o(1)),
C=N^(17/10+o(1)),                         r=N^(3/5+o(1)),
```

one may take `K=N^(kappa+o(1))` with

```text
1/2<kappa<3/5.
```

Then `qK` has exponent `6/5+kappa>17/10`, while `2K<=B+1`
is asymptotically available.  Thus the overcomplete return/normal pair
survives and contains far more than `r` complete pairs.

This does **not** yet prove the existing clean/boundary condition
`Omega_N(z)^r!=0`.  The rows in (0.1) are complete-return Hermite rows,
whereas the active product-formula consumer uses the specific labelled
truncated-log pair `(L_i,R_i)`.  In fact, an injective intertwiner for the
whole overcomplete pool is impossible: its value half has rank `qK`, while
the union of all actual clean rows has rank at most `A`, because it factors
through only the next `A` origin jets.  The viable target is therefore a
rank-`r` filtered projection/survival theorem, not a full-pool row change.

```text
OVERCOMPLETE_HERMITE_PAIR_AMBIENT_RANK:              2qK
ACTUAL_SHORT_RESTRICTED_TOTAL_RANK_LOWER_BOUND:      2qK-T-C
LINEAR_MATROID_PARITY_COMPRESSION_BOUND:             nu>=rho-k
ACTUAL_RETURN_NORMAL_COMPLETE_PAIRS:                 >=qK-T-C
ACTIVE_EXPONENT_WINDOW:                              1/2<kappa<3/5
CURRENT_CLEAN_BOUNDARY_OMEGA_NONVANISHING:           OPEN
FULL_POOL_HERMITE_TO_CLEAN_INTERTWINER:              FALSE_BY_RANK
RANK_R_FILTERED_HERMITE_TO_CLEAN_BOUNDARY_SURVIVAL: OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Hermite independence

Write

```text
P(Z,W)=sum_(a=0)^A Z^a P_a(W),       deg P_a<=B.
```

For each fixed `a`, the rows in (0.1) are the ordinary value and first
derivative functionals

```text
P_a |-> (P_a(c_j),P_a'(c_j))_(j=1)^K.               (1.1)
```

Their common kernel is divisible by

```text
prod_(j=1)^K (W-c_j)^2.                              (1.2)
```

Since (1.2) has degree `2K` and `2K<=B+1`, the map (1.1) has rank `2K`.
Equivalently, any linear dependence among the rows would vanish on all
polynomials of degree at most `2K-1`, contradicting confluent Vandermonde
invertibility.  The `q` coefficient blocks are a direct sum, hence all rows
have rank `2qK` on `V`.

The same assertion is integral over `Z[1/D]`, where `D` contains the
denominators of the `c_j` and their pairwise differences.  With distinct
integer levels, all rows are integral.  Their maximal minors contain the
usual squared-difference confluent Vandermonde factor.  This audit uses only
rational rank; every finite valuation of that factor must be retained by a
later adelic consumer.

## 2. Restriction to the actual short space

The origin map `O_T` has rank at most `T`, so restricting a rank-`2qK` row
space from `V` to `Lambda=ker O_T` loses at most `T` dimensions:

```text
rank((L_H,R_H)|Lambda)>=2qK-T.                       (2.1)
```

If `S subset Lambda` has codimension at most `C`, restriction from `Lambda`
to `S` loses at most a further `C` dimensions.  Applying this to the actual
simultaneous affine-box span gives (0.2).  This is the point of using an
overcomplete pool: for `k=r`, the loss `C` is fatal, but for
`k=qK>>C` it is absorbed before selection.

No property of a generic subspace is used.  The statement holds for every
`S_short` satisfying the already proved codimension bound.

## 3. Parity compression lemma

Let a finite represented matroid have `k` labelled pairs.  Choose a maximal
family of `nu` complete pairs whose `2nu` elements are independent, and
contract those elements.  By maximality, each of the remaining `k-nu`
pairs has rank at most one in the contracted matroid.  Therefore the rank of
the whole ground set is at most

```text
2nu+(k-nu)=k+nu.
```

Thus `rho<=k+nu`, which proves (0.3).  Combining this with (0.2), for
`k=qK`, proves (0.4).

The bound is sharp.  Take `nu` independent two-dimensional pairs and
`k-nu` pairs whose two members are parallel new vectors.  The total rank is
`2nu+(k-nu)=k+nu`, but no additional complete pair can be adjoined.

This lemma corrects a common selection error.  Total stacked rank `2r` in a
pool containing more than `r` labels does not by itself give `r` complete
pairs.  What suffices is the quantitative surplus

```text
rho-k>=r.                                             (3.1)
```

## 4. Relation to multilevel theta multiplicity

The existing complete-return theorem already exploits `q` coordinates per
level and obtains a rank lower bound `qK-T-C`.  The present construction
adds the first normal Hermite jet at the *same* level and retains the pair
partition.  It therefore doubles the ambient Hermite row pool before the
same two restriction losses, after which parity compression recovers
`qK-T-C` complete labels.

This is the precise sense in which multilevel theta can simulate
multiplicity usefully here:

```text
many levels x complete return coordinates x first normal jet
    -> overcomplete paired pool
    -> absorb origin and short-space defects
    -> matroid-parity compression
    -> a small same-label paired frame.               (4.1)
```

Stacking scalar top-conormal reads gives only `K` rows and cannot do this.
The `q`-coordinate Hermite thickening is essential.

## 5. Why this is not yet the active Omega theorem

The active selected-prime line has rows

```text
Gamma_i=M_i(L_i+R_i),                                (5.1)
```

where `L_i` is the analytically typed clean tail and `R_i` is the
truncated-log boundary row.  Its parity form is

```text
Omega_N(z)=sum_i z_i(L_i wedge R_i)|S_short.          (5.2)
```

Equations (0.1) and (5.1) live on the same coefficient space but cannot be
linked by an invertible based matrix on the entire pool.  The clean map in
(5.1) factors through

```text
P |-> (b_T(P),...,b_(T+A-1)(P)),
```

so its total functional rank is at most `A`.  The Hermite value map in
(0.1) has rank `qK`, and in the active window `qK>>A`.  Hence a map that
identifies all `qK` independent value labels with actual clean labels would
force `qK<=A`, a contradiction.

Selection before transport does not prove the missing statement: parity
compression may choose pairs whose value members die under the next-jet
projection or whose normal members become dependent in the truncated-log
boundary quotient.  What can close the gap is the following weaker, typed
interface:

```text
RankRFilteredHermiteToCleanBoundarySurvival(N):
  choose K levels and q coefficient labels at each level;
  emit a based integral map on the actual origin-filtered Roy source;
  project the overcomplete pool to the actual next-jet and truncated-log
    boundary maps before selection;
  prove the resulting two label matroids satisfy the common-independent-set
    min--max inequality at rank r;
  preserve the selected-prime diagonal and all local lattices up to an
    explicitly charged subcritical determinant;
  pull the Roy norm to the literal Schur metric with subcritical distortion;
  retain the analytic smallness on the clean member of every selected pair.
```

The filtered common-label lemma gives a concrete sufficient version: prove
next-jet rank `(NJ_r)` on `S_short` and boundary-tail rank `(BT_r)` on
`S_short intersect Lambda_(T+r)` with the same labels.  An unlabelled
rational row equivalence proves neither the metric nor owner clauses.  In
particular, confluent Vandermonde denominators and node differences cannot
be discarded by primitive normalization if they own the finite gain.

There is a weaker redesign option: make the Hermite pairs themselves the
product-formula consumer.  That would require a new proof that their clean
members inherit the Roy analytic halo and that their normal members retain
a growing finite divisor.  Neither statement follows from complete-return
survival alone.

## 6. Consequence for the current research order

The same-label problem now has two layers:

1. **combinatorial survival:** solved for the overcomplete return/normal
   Hermite packet by (0.4);
2. **typed endpoint projection and survival:** open from that packet to the
   actual clean/boundary determinant line; a full-pool injective transport
   is ruled out by the clean-rank cap.

The next calculation should therefore attack `(NJ_r)` and `(BT_r)`, or the
equivalent common-matroid min--max inequality, on the literal projections of
the overcomplete pool.  Repeating abstract rank, random-subspace, a
full-pool row-change, or generic matroid arguments cannot improve (0.4).

## 7. Reproduction

Run:

```powershell
python computations/check_t4_overcomplete_hermite_pair_parity_compression.py
```

The checker verifies confluent Hermite rank, its `Z`-block direct sum, the
parity-compression inequality by exact finite enumeration, sharpness, and
the strict active exponent window.  It does not assert the still-open
intertwiner in Section 5.
