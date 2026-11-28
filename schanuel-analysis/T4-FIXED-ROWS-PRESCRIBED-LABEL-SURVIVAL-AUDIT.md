# Fixed rows and prescribed-label survival

Date: 2026-11-28

## 0. Verdict

Let `S_short` be the rational span of the simultaneous Roy-small columns,
let `T` be one fixed production/Hasse/T4 linear map, and let `R` be the
prescribed set of `r` target rows.  There exist `r` vectors in `S_short`
whose exterior on exactly those rows is nonzero if and only if

\[
\operatorname{rank}(\pi_R T|_{S_{\rm short}})=r.       \tag{0.1}
\]

This condition cannot be obtained from the known dimension of `S_short`.
If `C=codim S_short`, pure dimension theory gives only

\[
\operatorname{rank}(\pi_R T|_{S_{\rm short}})
\ge \operatorname{rank}(\pi_R T)-C,                   \tag{0.2}
\]

and the bound is sharp.  At the active CommonRoy scales,

\[
C=N^{17/10+o(1)},\qquad r=N^{3/5+o(1)},               \tag{0.3}
\]

so (0.2) is zero even when the prescribed rows are independent on the full
coefficient space.  The much larger total image supplied by principal
thickening does not alter this fixed-coordinate conclusion.

Generic-subspace geometry says that (0.1) is overwhelmingly plausible:
the bad short spaces form a Schubert determinantal locus of codimension
`dim(S_short)-r+1`.  But no current theorem makes the actual affine-box
short space generic relative to the prescribed T4 rows.  Matroid
intersection can select the vectors after the required ranks are known; it
does not prove those ranks.  Multiple theta levels help precisely when their
fixed-row images are transverse.  Layer counts and sums of individual ranks
are insufficient.

```text
FIXED_ROW_EXTERIOR_EQUIVALENT_TO_RESTRICTED_RANK: YES
PURE_DIMENSION_FORCES_RANK_R_AT_ACTIVE_SCALE:     NO
FULL_ENDPOINT_INJECTIVITY_SUFFICES:               NO
ADAPTIVE_NONZERO_MINOR_SUFFICES:                  NO
GENERIC_SHORT_SUBSPACE_HAS_FIXED_ROW_SURVIVAL:    YES
ACTUAL_S_SHORT_PROVED_GENERIC:                    NO
MATROID_INTERSECTION_CREATES_MISSING_RANK:        NO
MULTIPLE_THETA_LEVELS_AUTOMATICALLY_TRANSVERSE:   NO
ACTUAL_PRESCRIBED_ROW_RANK_LOWER_BOUND:           OPEN
SCHANUEL_PROVED:                                  FALSE
```

## 1. The exact fixed-row criterion

Work over a field `F`.  Let `V` be the coefficient space, `S subset V` the
short span, and

\[
A_R=\pi_R T:V\longrightarrow F^r.                  \tag{1.1}
\]

For vectors `x_1,...,x_r in S`, the prescribed coordinate exterior is

\[
\det(A_Rx_1,\ldots,A_Rx_r).                         \tag{1.2}
\]

It is nonzero for some choice exactly when (0.1) holds.  Equivalently,

\[
\bigwedge^r(A_R|_S)\ne0.                            \tag{1.3}
\]

There is a useful dual form.  Put

\[
W_R=\operatorname{im}(A_R^*: (F^r)^*\to V^*),
\qquad S^\perp=\operatorname{Ann}(S).                \tag{1.4}
\]

Then

\[
\operatorname{rank}(A_R|_S)
=\operatorname{rank}A_R-\dim(W_R\cap S^\perp).       \tag{1.5}
\]

Thus, after separately proving that the prescribed ambient rows have rank
`r`, the entire survival problem is the zero-intersection statement

\[
W_R\cap\operatorname{Ann}(S_{\rm short})=0.          \tag{1.6}
\]

This is the actual rank lower bound that the production/Hasse/T4 construction
must verify.  It says that no nonzero linear combination of the prescribed
row labels annihilates every Roy-small column.

## 2. Sharp dimension theorem and counterexample

If `codim S=C`, (1.5) immediately yields

\[
\operatorname{rank}(A_R|_S)
\ge\max(0,\operatorname{rank}A_R-C).                 \tag{2.1}
\]

The bound is sharp for every admissible tuple of dimensions.  In particular,
when `C>=r`, take `T=I_V`, let the prescribed rows be the first `r`
coordinates, and choose a codimension-`C` subspace contained in their common
kernel.  The full endpoint remains injective, and a different adaptive row
minor can have rank `r`, while the prescribed exterior is identically zero.

This separates four assertions:

1. `T` is injective on `S`;
2. `T(S)` has dimension at least `r`;
3. some adaptive `r`-row minor is nonzero;
4. the prescribed `R`-minor is nonzero.

If `dim S>=r`, the first assertion implies the second, and the second is
equivalent to the third after a suitable row choice.  None of them implies
the fourth.

For the principal theta thickening, the known dimension estimate has the
form

\[
\dim\Theta_H(S_{\rm short})
\ge \operatorname{rank}\Theta_H-C.                  \tag{2.2}
\]

Projecting this image to `r` fixed labels loses as many as
`rank Theta_H-r` dimensions.  Combining the two estimates again gives only
`r-C`, exactly (2.1).  Hence the large theta rank proves adaptive survival,
not prescribed-label survival.

The existing literal counterspaces give the same phenomenon inside the Roy
coefficient lattice: powers such as `(Y_1-c)^3` support asymptotically many
short vectors while every prescribed low multijet at the selected node
vanishes.  The abstract counterexample is therefore not the only warning.

## 3. What genericity would prove

Assume `A_R` is surjective and put `s=dim S>=r`.  In the Grassmannian
`Gr(s,V)`, the locus

\[
\mathcal B_R=\{S:\operatorname{rank}(A_R|_S)<r\}      \tag{3.1}
\]

is the Schubert determinantal variety

\[
\dim(S\cap\ker A_R)\ge s-r+1.                        \tag{3.2}
\]

It has codimension

\[
\operatorname{codim}\mathcal B_R=s-r+1.              \tag{3.3}
\]

Consequently a generic `s`-plane satisfies (0.1) whenever `s>=r`.  Dually,
a generic prescribed row space avoids `Ann(S)` whenever `r+C<=dim V`.

This is a genuine positive theorem but not an applicable conclusion yet.
The affine-box proof controls the dimension and individual smallness of
`S_short`; it gives no absolutely continuous distribution, Zariski-open
parameter, random rotation, or discrepancy estimate relative to (3.1).
Calling the short space generic would assume (1.6).

A usable arithmetic genericity provider could instead give a parameterized
family `g(t)` and prove that one fixed prescribed minor

\[
p(t)=\det(A_R g(t)X_J)                                \tag{3.4}
\]

is a nonzero polynomial of degree at most `D`, for some `r` columns `X_J`
of a short frame.  Then among more than `D` distinct theta parameters at
least one level is good.  The indispensable hypothesis is `p not identically
zero`.  A theta orbit contained in (3.1) has `p(t)=0` at every level, however
many levels are added.

## 4. Exact multiple-theta criterion

Let `Theta_l:V_l -> V` be the actual theta carriers and let `S_l subset V_l`
be the short domains available at level `l`.  If vectors may be chosen from
all levels without a per-level quota, the exact condition is

\[
\operatorname{rank}
 [A_R\Theta_1|_{S_1}\;\cdots\;A_R\Theta_L|_{S_L}]=r. \tag{4.1}
\]

Equivalently, no nonzero `lambda in (F^r)^*` satisfies

\[
\Theta_l^*A_R^*\lambda\in\operatorname{Ann}(S_l)
\quad\hbox{for every }l.                              \tag{4.2}

In a Euclidean realization, if `P_l` is the orthogonal projector onto
`S_l`, define the fixed-row frame operator

\[
G_R=\sum_l A_R\Theta_lP_l\Theta_l^*A_R^*.             \tag{4.3}

Then (4.1) is equivalent to `G_R` being positive definite.  A quantitative
lower bound for its least eigenvalue would additionally control the angle
and exterior metric.  Trace or total rank alone cannot do this: all layer
images may be the same `(r-1)`-plane.

For polynomial or exponential families, a second-moment/large-sieve theorem
could supply (4.3).  It must concern the same fixed labels and same short
vectors; a mean rank in the unprojected endpoint does not imply it.

## 5. Matroid intersection and Rado--Hall

Let `E_l` be a finite family of available short vectors at theta level `l`,
and give their prescribed-row outputs the vector matroid

\[
M_R(X)=\operatorname{rank}\{A_Rx:x\in X\}.            \tag{5.1}
\]

If any `r` vectors may be selected, the criterion is simply

\[
M_R(\bigcup_l E_l)=r.                                 \tag{5.2}

\]

Output independence already implies source independence, so no second
linear matroid is needed.

If one vector must be selected from each of `r` specified levels, the exact
Rado--Hall criterion is

\[
M_R\left(\bigcup_{l\in I}E_l\right)\ge |I|
\quad\hbox{for every }I\subseteq\{1,\ldots,r\}.       \tag{5.3}
\]

For `L` levels with capacity at most one per level, ordinary matroid
intersection gives the maximum selectable size as

\[
\min_{X\subseteq E}\left(
M_R(X)+\#\{l:E_l\cap(E\setminus X)\ne\varnothing\}
\right).                                             \tag{5.4}

These are selection theorems, not rank suppliers.  They become useful only
after the fixed-row images or their subset-rank oracle have been constructed.
Individual ranks, their sum, or the number of labels cannot replace (5.3).

## 6. The actual theorem obligation

For the active rank

\[
r_N=N^{3/5+o(1)},                                    \tag{6.1}
\]

write the literal composite, with every basis and label retained, as

\[
A_{N,R}=\pi_{R_N}\,q_{T4,N}\,H_N\,Prod_N.            \tag{6.2}

The minimal qualitative obligation is

```text
FixedRowsRestrictedRoyRank(N):
  ambient_rows:
    rank A_(N,R)=r_N;
  same_short_space:
    S_short is the simultaneous Roy-small rational span used analytically;
  prescribed_transversality:
    Row(A_(N,R)) intersect Ann(S_short)=0;
  equivalently:
    rank(A_(N,R)|S_short)=r_N;
  labelled_witness:
    emit r_N literal short vectors and their nonzero prescribed determinant.
```

For a multilevel construction, replace the third line by the joint condition
(4.1), and add (5.3) if the proof requires one vector from each specified
level.  This is the exact missing rank lower bound.  The already proved raw
Chebyshev injectivity and principal-thickening rank can be inputs, but neither
establishes it after the prescribed T4 projection.

For the product formula, qualitative rank is still only the first step.  The
same determinant needs a subcritical metric lower-angle bound and controlled
integral content.  Those quantitative obligations should not be folded into
the rank assertion.

## 7. Reproduction

Run

```text
python computations/check_t4_fixed_rows_prescribed_label_survival.py
```

The checker verifies the dual rank identity, the sharp fixed-versus-adaptive
counterexample, a polynomial theta orbit with prescribed minor `p(t)=t`, an
orbit trapped in the bad locus, exact Rado--Hall success/failure examples,
and repeated high-rank layers whose joint prescribed-row rank stays deficient.
