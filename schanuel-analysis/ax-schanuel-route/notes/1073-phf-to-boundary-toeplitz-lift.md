# The PHF top pole does not by itself supply the cross-depth Toeplitz lift

Status: attempted construction of the candidate lift selected in Note 1070.
The last `2s` shifts of the pointed type remain a valid and numerically
strong candidate.  However, the unique PHF top pole is radial and rank one,
whereas the stable boundary asks for `2s` independent deficit directions.
The missing operation is exactly the cross-depth Hensel correction isolated
in Note 1071.  No all-`s` nonvanishing claim is made here.

## 1. Honest types versus a saturated chart

Let `S_s` be the decreasing-`a` saturated set of `R=2(s+1)^2` types, and
write `G_s(t)` for its first-`R` jet matrix.  For every honest type `c`, the
fixed-`v` Laurent elimination gives

\[
 g_c(t,w)=\sum_{b\in S_s}q_{bc}\,t^{a_b-a_c}g_b(t,w),
 \qquad a_b-a_c\ge0.                              \tag{1}
\]

The coefficients `q_bc` are rational and the selected columns occur with an
identity submatrix.  Thus (1) is a rectangular matrix `Q_s(t)` over
`Q[t]`, not merely a function-field comparison.

For an honest truncated source

\[
 X(t)=\sum_{0\le u<B}X_ut^u,
\]

the corresponding chart source is

\[
 Y(t)=Q_s(t)X(t).                                 \tag{2}
\]

Although `X` has degree below `B`, (2) can have coefficients at and above
`B`.  These overflow coefficients are precisely seen by the `s` old
boundary layers.  Therefore the operations

\[
 \text{truncate at }u<B
 \quad\text{and}\quad
 \text{replace honest types by }S_s
\]

do not commute.  Dropping the rejected honest columns and retaining only a
width-`B` square-chart Toeplitz matrix loses genuine boundary pivots.  This
is why the PHF square matrix proves the lower strip and the tail cutoff but
does not automatically prove the old-layer or current-layer ranks.

## 2. What the unique top pole actually says

PHF proves

\[
 [t^{-B}]G_s(t)^{-1}
   =\alpha_s e_{c_*}e_{d_*}^{T},
 \qquad c_*=(s,s,0),\quad d_*=R-1,\quad
 \alpha_s\ne0,                                   \tag{3}
\]

up to the declared chart normalization.  The pointed actual-jet coefficient
entering `alpha_s` is `-3s`.

Toeplitz shifting (3) through `2s` consecutive radial coefficients produces
a scalar triangular block in the **radial degree** for the single output
jet `d_*`.  The stable current matrix has the opposite shape: it fixes one
radial degree `q=B+s` and asks for independence of the `2s` deficits

\[
 d=2,3,\ldots,2s+1.                               \tag{4}
\]

Consequently (3) cannot be repeated `2s` times and declared to be the
desired determinant.  A cross-depth operator taking the last-jet direction
`d_*` into all directions (4) is required.

## 3. The candidate columns have raw rank only two

Retain the source-indexed candidate from Note 1070,

\[
 J_s=\{(u,c_*):B-2s\le u<B\}.                    \tag{5}
\]

Before old-row elimination, the restriction of the current matrix to these
columns has rank at most two for every `s`.  Indeed

\[
 g_{c_*}(t,w)
 =t^sw^{2s}(2+tw)^s(1+tw)^{-s},                  \tag{6}
\]

so among the current deficits (4) it has support only at `d=2s` and
`d=2s+1`.  Hence

\[
 \operatorname{rank}(C_s^{bd}E_{J_s})\le2.       \tag{7}
\]

For `s>=2`, all remaining `2s-2` directions in the nonzero projected minor

\[
 (C_s^{bd}P_s)_{:,J_s}                            \tag{8}
\]

come from the correction term

\[
 P_sE_{J_s}=E_{J_s}
 -A_s^T(A_sA_s^T)^+A_sE_{J_s}.                   \tag{9}
\]

They are not visible in the scalar PHF coefficient `-3s`.  The finite
checker confirms the sharp contrast:

| `s` | raw rank in (7) | rank after old projection | candidate determinant |
|---:|---:|---:|:---|
| 1 | 2 | 2 | nonzero at two primes |
| 2 | 2 | 4 | nonzero at two primes |
| 3 | 2 | 6 | nonzero at two primes |

Thus old elimination is not a harmless lower-order modification of a
pre-existing `2s x 2s` PHF diagonal.  It creates almost all of that
diagonal.

## 4. Equal-weight competing corrections

For every current deficit `2<=d<=D`, the honest family contains the two
types

\[
 A_d=(d,0,0),
 \qquad B_d=(d-2,0,1).                            \tag{10}
\]

Their leading pieces are

\[
 g_{A_d}=w^d+O(t),
 \qquad g_{B_d}=t\,w^d+O(t^2).                  \tag{11}
\]

Therefore the shifted columns `(u,A_d)` and `(u-1,B_d)` meet the same
radial/deficit slot with the same total Rees weight.  These are the two
basic equal-weight paths underlying the log--Pade seed and its Cauchy
correction.  Across `2s` deficits and `s` old layers, many products of these
paths have the same maximal weight.

This gives a concrete obstruction to the hoped-for uniqueness argument.
PHF has a unique maximal matching after deleting one row and one column.
The stable rectangular determinant has several maximal matchings before
their signed sum is taken.  The confluent-Vandermonde factors attached to
each fixed matching are nonzero, but PHF does not prevent cancellation
between the different matchings.

## 5. The strongest justified leading-term candidate

The explicit low-depth construction of Note 1071 supplies seed vectors
whose current block is

\[
 \epsilon_s I_{2s},
 \qquad
 \epsilon_s=(-1)^{B+s+1}
 {((B-1)!)^2(s!)^2\over(B+s-1)!(B+s)!}.           \tag{12}
\]

If a cross-depth correction can be chosen without changing (12), then its
current determinant is exactly

\[
 \epsilon_s^{2s}>0.                              \tag{13}
\]

This is presently the correct diagonal leading-term candidate.  To connect
it specifically to the PHF source coordinates (5), let
`X_s` be the fully corrected seed matrix and put

\[
 R_s=(E_{J_s}^{T}X_s).                            \tag{14}
\]

If `R_s` is invertible, then `X_sR_s^{-1}` is a kernel lift normalized on
the coordinates `J_s`, and

\[
 \det(C_s^{bd}X_sR_s^{-1})
   ={\epsilon_s^{2s}\over\det R_s}.              \tag{15}
\]

A PHF-based proof would have to compute the initial form of `R_s`.  The
tempting guess is a Toeplitz triangular factor with diagonal `-3s`, which
would contribute `(-3s)^{2s}` together with the even and odd confluent-
Vandermonde factors.  Equations (7), (10), and (11) show why this is only a
guess: the required entries of `R_s` are produced by cross-depth
corrections with several equal-weight paths.  No argument currently proves
that their initial matrix is triangular, or that the competing terms sum to
the guessed product.

## 6. Exact remaining lift equation

Using the notation of Note 1071, all corrections preserving the diagonal
seed have the form

\[
 X_s=S_s+N_sZ.
\]

They kill the intermediate deficits if and only if

\[
 (E_sN_s)Z=-E_sS_s.                              \tag{16}
\]

Thus a complete PHF-to-boundary proof needs two facts:

1. the Hensel obstruction to (16) vanishes for every `s`;
2. one may choose a solution for which the coordinate matrix (14) is
   invertible, with its chart/Toeplitz/column-sort sign controlled.

For the stable-boundary rank alone, the first item and (12) suffice.  The
second item is needed only to identify the particular Cauchy--Binet term
`J_s` from Note 1070.

The unique PHF pole (3) is relevant to the tail estimates for (16), but it
does not solve its finite paired-Ferrers band.  That band has exactly the
equal-weight competitors (10)--(11).

## 7. Verification and scope

Run

```text
python tools/check-phf-stable-boundary-candidate.py
```

The checker now reports both the raw rank (7) and the projected rank (8),
using the full safe cutoff, exact Newton coefficients, all honest types, and
two primes for `s=1,2,3`.  These calculations identify the correct lift
problem and refute a naive repeated-top-pole diagonal.  They do not prove
(16) or (15) for arbitrary `s`.
