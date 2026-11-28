# T4-R2 quotient-balanced collision: adaptive six-direction audit

## Scope

This note asks exactly what the positive quotient-entropy margin from
`T4-R2-QUOTIENT-ENTROPY-PARAMETER-REOPTIMIZATION-AUDIT.md` buys.  The
parameter tuple is

\[
(a,b,h,k,d,u)=\left(1,{7\over15},{16\over15},{8\over15},1,{17\over15}\right).
\]

The answer has two sharply different parts.

1. A largest Taylor fibre necessarily contains six coefficient differences
   whose images in the quotient by the triple vanishing ideal are linearly
   independent.  Their arithmetic owner is an *adaptive* nonzero integral
   coefficient minor.
2. This does not force the image under the prescribed six B3 functionals to
   have positive rank.  A finite binary model reaches the dimension estimate
   with equality while the prescribed B3 image of every collision is zero.

Thus the entropy repair is real, but it proves an adaptive quotient statement,
not the missing fixed-label B3 transversality statement.

## 1. Integral adapted coordinates

Let

\[
 \Lambda=\mathbf Z[X_1,X_2,Y_1,Y_2]_{\text{working box}}
\]

be the finite coefficient lattice and let

\[
 I=(Y_1-c)^3\Lambda,\qquad c=3\,2^m.
\]

Because `(Y_1-c)^3` is monic in `Y_1`, Euclidean division in `Y_1`
gives an integral direct sum

\[
 \Lambda=I\oplus Q,
 \qquad
 Q=\{P:\deg_{Y_1}P<3\}
\]

after the evident truncation at the top of the coefficient box.  In
particular, the quotient coordinates introduce no denominator.  Its rank is

\[
 R=3(A+1)^2(B+1)=N^{2a+b+o(1)}=N^{37/15+o(1)}.
\]

The triangular change from monomials in `Y_1` to powers of `Y_1-c` has
operator height at most `(1+|c|)^3` on the three quotient layers.  Therefore

\[
 \log H_{\rm change}=O(m)=N^{k+o(1)}=N^{8/15+o(1)}.
\]

Since `k<d`, shrinking the original coefficient radius by this factor leaves
an adapted integral cube of side

\[
 X=\exp(N^{d+o(1)})
\]

with the same exponent `d=1`.

## 2. Balanced-fibre dimension lemma

Write the adapted lattice as `Z^(L-R) direct-sum Z^R`, and let

\[
 \mathcal C_X=\{0,\ldots,X\}^L.
\]

Partition this cube into at most `M` Taylor cells.  Choose a largest fibre
`F`.  Then

\[
 |F|\ge {(X+1)^L\over M}.
\]

Let `s` be the rational affine dimension of the quotient image `q(F)`.  An
`s`-dimensional rational affine subspace of `Q^R` has some coordinate
projection to `Q^s` which is injective: choose a nonzero `s` by `s` minor of
a direction matrix.  Consequently its intersection with
`{0,...,X}^R` has at most `(X+1)^s` points.  Each quotient point has at most
`(X+1)^(L-R)` lifts in the adapted cube.  Hence

\[
 |F|\le (X+1)^{L-R+s}.
\]

Comparison gives

\[
 s\ge R-C_N,
 \qquad
 C_N=\left\lceil {\log M\over\log(X+1)}\right\rceil.
\tag{2.1}
\]

If `M` is known exactly, `ceil` can be replaced by `floor`; (2.1) is the
robust version needed here.

The multinode Taylor partition has

\[
 \log M\le N^{3u+o(1)},
 \qquad
 C_N\le N^{3u-d+o(1)}=N^{36/15+o(1)}.
\]

Since `R=N^(37/15+o(1))`, one has `R-C_N -> infinity`; in particular,
`s>=6` for all sufficiently large `N`.  Notice that this conclusion uses the
strict quotient-entropy inequality

\[
 2a+b+d-3u={1\over15}>0.
\]

It is stronger than merely finding two distinct points in a Taylor cell.

## 3. Six Roy-small quotient directions

Choose `P_0,...,P_6` in the largest fibre so that

\[
 q(P_i-P_0),\quad 1\le i\le6,
\]

are linearly independent.  Put `V_i=P_i-P_0`.  Because both endpoints lie in
the same Taylor cell, every sampled analytic jet of `V_i` is bounded by the
cell diameter.  Therefore all six vectors are simultaneously small on the
sampled Taylor data.  If the common multivariate tail/halo transfer is
supplied, it applies to each difference with no new entropy or height cost;
this audit does not itself prove that transfer.  Thus the unconditional output
is six sampled-Taylor-small vectors, while the upgrade to the full Roy halo
remains an explicit open interface.

In adapted integral quotient coordinates, form the `R x 6` matrix

\[
 U=(q(V_1)\ \cdots\ q(V_6)).
\]

It has rank six over `Q`, so some six-row minor `U_J` is a nonzero integer.
This is the arithmetic owner:

\[
 1\le |\det U_J|.
\tag{3.1}
\]

The coordinate change and the coefficient radius give

\[
 \log |\det U_J|
 \le 6\log X+O(m)=N^{d+o(1)}=N^{1+o(1)}.
\tag{3.2}
\]

This fits below the analytic exponent `u=17/15`.  The owner is integral and
has no hidden Smith denominator because the splitting is monic.

Equations (3.1)--(3.2) prove an adaptive six-coordinate quotient minor.  They
do **not** identify its six rows with the prescribed B3 labels, nor do they
produce the determinant-line intertwiner required by the final transcendence
consumer.

## 4. Why dimension alone does not reach fixed B3

Let `beta:Q_Q -> K^6` be the fixed B3 map, and assume even the best possible
global fact `rank(beta)=6`.  For a quotient collision space `W` of dimension
`s`, elementary dimension theory gives only

\[
 \dim\beta(W)
 \ge \dim W-\dim\ker\beta
 =s-(R-6).
\]

Using (2.1), the resulting lower bound is

\[
 \dim\beta(W)\ge 6-C_N,
\]

which is empty because `C_N` grows.  Thus even a collision space of codimension
only `C_N=o(R)` may lie entirely in the fixed B3 kernel.

Full-rank multinode sampling does not alter this argument.  It controls the
whole sampling map, whereas the needed assertion is restricted invertibility
of one prescribed six-row block on the particular large Taylor fibre.

## 5. Exact positive-entropy countermodel

Take

\[
 \Lambda=\mathbf Z^{18}=I\oplus Q,
 \qquad \operatorname{rank}I=6,
 \quad \operatorname{rank}Q=12,
\]

and the binary cube `{0,1}^18`.  Partition it by the first six quotient
coordinates.  There are `M=2^6` cells.  Every cell has `2^12` points, and its
quotient-difference space is exactly the span of the last six quotient basis
vectors.  Therefore

\[
 R=12,\quad C=6,\quad s=6=R-C.
\]

This is genuine positive quotient entropy: the global quotient has `2^12`
classes but there are only `2^6` analytic cells, and every cell supplies six
independent quotient differences.

Now define the prescribed B3 map to be projection onto the *first* six
quotient coordinates.  It has global rank six, but it kills every quotient
difference inside every cell.  Meanwhile projection onto the last six
quotient coordinates gives an adaptive `6 x 6` identity minor with determinant
one.

Hence all of the following can hold simultaneously:

* positive quotient entropy;
* a six-dimensional quotient collision space in every fibre;
* global full rank of the prescribed B3 map;
* a unit adaptive quotient minor;
* zero prescribed B3 image for every collision direction.

This is an exact logical countermodel to the inference from quotient entropy
to fixed B3 transversality.

## 6. Random projection diagnostic

If a six-row map `Q_{F_p} -> F_p^6` were sampled uniformly at random, then on
a fixed `s`-dimensional collision space its restriction would be surjective
with probability

\[
 \prod_{i=0}^{5}(1-p^{i-s})>0 \qquad(s\ge6).
\]

This explains why a random change of quotient labels would generically find a
transverse block.  It is not yet a proof for B3.  The actual B3 translations
form a structured, very small family, and the six labels are prescribed by the
arithmetic consumer.  One still needs either:

1. a restricted-invertibility theorem for the actual translated B3 family;
2. a random-translation law with enough invariance and a transfer back to the
   prescribed labels; or
3. an arithmetic intertwiner carrying an adaptive unit minor to the fixed B3
   determinant line at acceptable height.

None of these follows from counting alone.

## Verdict

```text
QUOTIENT_BALANCED_FIBRE_DIMENSION_LOWER_BOUND: PROVED
NEW_TUPLE_QUOTIENT_IMAGE_DIMENSION_AT_LEAST_SIX: PROVED
ADAPTIVE_SIX_SAMPLED_TAYLOR_SMALL: PROVED
ADAPTIVE_SIX_QUOTIENT_MINOR: NONZERO_INTEGER
ADAPTIVE_SIX_OWNER_HEIGHT_EXPONENT: 1_LT_17_OVER_15
FIXED_B3_FROM_QUOTIENT_DIMENSION: FALSE
POSITIVE_ENTROPY_FIXED_B3_COUNTERMODEL: CONSTRUCTED
RANDOM_PROJECTION_TRANSVERSALITY: GENERIC_FINITE_FIELD_ONLY
ACTUAL_B3_TRANSLATION_RESTRICTED_INVERTIBILITY: OPEN
PRESCRIBED_B3_SIX_VECTOR_SELECTION: OPEN
MULTIVARIATE_ROY_HALO_PROVIDER: OPEN
SCHANUEL_PROVED: FALSE
```
