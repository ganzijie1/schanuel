# The unsaturated deficit-two block is an odd-packet unimodular square

## 1. Result

After removing the two exceptional chart columns

\[
 c_0=(0,0,0),\qquad c_1=(1,0,0),
\]

the first `s` causal source layers have an explicit associated-graded
active block.  Put

\[
 h=u-s+1,
 \qquad h'=\min(\max(h,0),s).
\]

For `1<=h<=s`, put `r_0=s-h+1`.  Its active columns split into the
diagonal Hermite packets

\[
 \mathcal A_{s,h}=\coprod_{q=r_0}^{s}\mathcal A_{q,r_0},
 \qquad |\mathcal A_{q,r_0}|=2(q-r_0)+1.             \tag{1}
\]

Consequently

\[
 \boxed{|\mathcal A_{s,h}|
 =\sum_{q=r_0}^{s}\{2(q-r_0)+1\}=h^2.}             \tag{2}
\]

This proves the unsaturated layer counts

\[
 1,4,9,\ldots,s^2                                      \tag{3}
\]

seen in Note 1132.  Moreover, in the natural decreasing-`a` chart order,
the associated-graded active determinant is

\[
 \boxed{\det \operatorname {in}\mathcal L_u
 =(-1)^{h'(h'-1)/2}.}                                  \tag{4}
\]

Thus every unsaturated block is unimodular over `Z`, not merely nonzero
over the two audited finite fields.

## 2. The fixed Hermite packet

Write `q=s-v` and `n=2q+1` in the Hermite block `v`.  Recall the two arm
columns of the closed saturated chart:

\[
 D_r^+=P_{n-r,r}=(p-1)^n\{p(p+1)\}^r,
\]

\[
 D_r^-=P_{n-r-1,r}=(p-1)^{n-1}p\{p(p+1)\}^r.          \tag{5}
\]

At the last square layer `h=s`, the complete packet in this block is

\[
 \boxed{
\mathcal A_q=
 \{D_1^-\}\sqcup
 \{D_r^+,D_r^-:2\le r\le q\}.}                         \tag{6}
\]

More generally, at depth `h` only the diagonal truncation

\[
 \boxed{
 \mathcal A_{q,r_0}=\{D_{r_0}^-\}\sqcup
 \{D_r^+,D_r^-:r_0<r\le q\},\qquad r_0\le q\le s}    \tag{6a}
\]

has entered.  This is the actual chart-label pattern: increasing `h`
cuts successive south-west diagonals across the blocks `v=s-q`.  Formula
(6) is the special case `r_0=1`, not the intermediate-layer labeling.

It has one initial column and `q-1` pairs, hence size `2q-1`.  The omitted
`D_1^+` pivots the preceding degree `n+1`; the quotient relevant here starts
in degree `n+2`.  The diagonal Bernstein spine has already filled degrees
at most `n`.

For the complete packet use the coefficient rows

\[
 p^{n+2},p^{n+3},\ldots,p^{n+2q}.                       \tag{7}
\]

These are also `2q-1` rows.  For (6a), start instead at degree
`n+2r_0`.  Let `M_(q,r_0)` be the corresponding integer
coefficient matrix, with columns ordered

\[
 D_{r_0}^-,D_{r_0+1}^+,D_{r_0+1}^-,\ldots,D_q^+,D_q^- .\tag{8}
\]

## 3. Exact determinant and sign

The polynomial `D_(r_0)^-` is monic of degree `n+2r_0`, so its first pivot is
`+1`.  After columns with smaller `r` have been eliminated, the pair
`(D_r^+,D_r^-)` has its two new leading rows in degrees
`n+2r-1,n+2r`.  Its leading block is

\[
 \begin{pmatrix}
 r-n&r-n+1\\
 1&1
 \end{pmatrix},
 \qquad \det=-1.                                        \tag{9}
\]

There are `q-r_0` such pairs.  Therefore

\[
 \boxed{\det M_{q,r_0}=(-1)^{q-r_0}.}                  \tag{10}
\]

The Hermite factor has initial term

\[
 (e^{tw^2}-1)^v=(tw^2)^v+\text{higher Hermite terms},   \tag{11}
\]

with coefficient `+1`.  Ordering by the Hermite filtration therefore
makes the layer block lower triangular with diagonal blocks
`M_(r_0,r_0),...,M_(s,r_0)`; it introduces no further sign.  Multiplying
(10) gives

\[
 \det\operatorname {in}\mathcal L_u
 =\prod_{q=r_0}^{s}(-1)^{q-r_0}
 =(-1)^{h(h-1)/2},                                      \tag{12}
\]

which proves (2) and (4).

## 4. Relation with the exact `D` convolution

With rows `0,1 | >=2` and columns `c_0,c_1 | C_s^sharp`, Note 1133 gives

\[
 G(t)=\begin{pmatrix}I_2&0\\L(t)&D(t)\end{pmatrix}.
\]

Write

\[
 D(t)=\sum_{k\ge0}D_kt^k,
 \qquad Y^\sharp(t)=\sum_uY_ut^u.
\]

The actual coefficient map is the Toeplitz convolution

\[
 [t^N]D(t)Y^\sharp(t)=\sum_{j\le N}D_{N-j}Y_j.          \tag{13}
\]

Define `L_u` to be the restriction of (13) to the new active quotient at
source layer `u`, using the Hermite order and then the polynomial-degree
rows (7).  Its associated-graded matrix is precisely

\[
 \operatorname {in}\mathcal L_u
 =\operatorname {diag}(M_{r_0,r_0},\ldots,M_{s,r_0}).    \tag{14}
\]

Earlier source coefficients contribute only to the known right-hand side.
Thus, throughout the unsaturated range, the causal equation has a unique
integral leading solution and can be written schematically as

\[
 Y_u^{\rm new}=-\mathcal L_u^{-1}
 \left(\text{convolution of earlier layers}
       +\text{prescribed wall datum}\right).             \tag{15}
\]

Equation (15) is a filtered recursion: it does not assert that the raw
constant matrix `D_0` is invertible.

## 5. Exact boundary of this result

This settles the whole square prefix and its ordered sign.  The companion
transition note now settles the remaining Bernstein/arm directions from
`s^2` through the full `R-2` plateau, again by integer unit minors.  The
combined active-chart theorem is still not the complete all-level
deficit-two coloop theorem: one must lift the filtered pivots through the
exact finite Toeplitz convolution and prove the right-wall Schur coloop
conditions (7), (7a), (7b) of the finite-wall note.

## 6. Verification

The integer identities, the exceptional columns, the odd packet sizes,
and the prescribed signs are audited by

```text
python tools/check-d2-active-chart-block.py --max-q 10
```

The checker uses exact integer polynomial coefficients and exact
determinants.

`lean_checks/ActiveOddPacketCheck.lean` independently certifies over an
arbitrary commutative ring that each paired leading block in (9) has
determinant `-1`, and that the packet sizes sum to the square in (2).
