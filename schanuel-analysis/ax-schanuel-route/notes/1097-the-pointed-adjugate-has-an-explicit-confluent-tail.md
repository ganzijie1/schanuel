# The pointed adjugate has an explicit confluent tail

Status: the single PHF cofactor of Note 1066 is extended to an exact
all-page family.  For every odd Taylor row in a final interval, the
`(s,s,0)` coordinate of the corresponding adjugate column has an explicit
nonzero first term.  The coefficient is the pointed confluent-Vandermonde
product times an elementary symmetric function on the repeated nodes
`1,...,s`.  This gives a genuine cluster of principal parts in the inverse
system of Note 1094.  The local cross-`v` determinant `2` supplies the
formal wall diagonal, but does not remove the finite-wall backflow.  After
the actual triangular wall block is verified and eliminated, the remaining
assertion is one relative determinant of order `ceil(n/2)` on the shell of
distance `n`.  Without that preliminary verification, the unconditional
certificate is the combined determinant of order `n+ceil(n/2)`.  Both are
displayed in Section 5; the note does not silently assume injection of the
formal triangular chain into the old-row quotient.

## 1. The pointed odd Hermite minors

Put

\[
 N=(s+1)^2,\qquad K=N-1,\qquad n_v=2(s-v)+1.       \tag{1}
\]

In the odd Taylor block delete the last canonical column

\[
 \ell_*=(v,j,\varepsilon)=(0,2s,1).               \tag{2}
\]

The remaining multiplicities are

\[
 \mu_0=2s,\qquad \mu_v=n_v\quad(1\le v\le s),
 \qquad\sum_v\mu_v=K.                             \tag{3}
\]

For `0<=i<N`, also delete Hermite row `i` and set

\[
 D_{s,i}=\det\left(
 [y^{r-j}](e^y-1)^v
 \right)_{
 \substack{r\in\{0,\ldots,N-1\}\setminus\{i\}\\
             (v,j)\ne(0,2s),\ 0\le j<n_v}}.       \tag{4}
\]

Let `P_s` be the positive pointed product of Note 1066,

\[
 P_s={
  \displaystyle\prod_{v=0}^s\prod_{j=0}^{\mu_v-1}j!
  \over
  \displaystyle\prod_{r=0}^{K-1}r!}
 \prod_{0\le u<v\le s}(v-u)^{\mu_u\mu_v}.        \tag{5}
\]

Finally let

\[
 E_{s,q}=[z^q]\prod_{v=1}^s(1+vz)^{n_v}.          \tag{6}
\]

### Pointed-tail theorem

For every `0<=i<N`,

\[
 \boxed{
 D_{s,i}=P_s\,{i!\over K!}\,E_{s,K-i}.}           \tag{7}
\]

In particular,

\[
 \boxed{D_{s,i}\ne0\iff 2s\le i<N.}              \tag{8}
\]

### Proof

For each fixed `j`, expansion of `(e^y-1)^v` in the exponentials `e^(uy)`
is the same upper-unitriangular column transformation as in Note 1066.
It remains valid after deleting (2), since `j=2s` supports only `v=0`.
Thus (4) becomes the generalized confluent alternant on the repeated-node
multiset

\[
 \mathcal A_s=(0^{\mu_0},1^{\mu_1},\ldots,s^{\mu_s}).           \tag{9}
\]

Relative to the consecutive row exponents `0,...,K-1`, replacing exponent
`i` by `K` multiplies a confluent alternant by the Schur polynomial

\[
 s_{(1^{K-i})}(\mathcal A_s)=e_{K-i}(\mathcal A_s).             \tag{10}
\]

The row normalization `[y^(r-j)]e^(vy)` contributes `i!/K!`.  Zero nodes
do not enter a positive-degree elementary symmetric function, so (10) is
exactly (6).  There are

\[
 \sum_{v=1}^s n_v=s^2                            \tag{11}
\]

positive entries in (9), and all of them are strictly positive.  Therefore
`E_(s,q)>0` precisely for `0<=q<=s^2`.  This proves (7)--(8).

## 2. Returning to the actual chart adjugate

Let `G_s(t)` be the decreasing-`a` square chart symbol, let

\[
 c_*=(s,s,0),\qquad d_i=2i+1,                    \tag{12}
\]

and write `det G_s=t^(F_s) delta_s(t)`, with `delta_s(0)!=0`.
The canonical Taylor transformation of Note 1066 has

\[
 U_{c_*,\ell_*}=-3s.                              \tag{13}
\]

For fixed deleted odd row `d_i`, a canonical cofactor obtained by deleting
`(v,j,1)` has top lambda degree equal to the full degree minus `i-j`.
The label (2) has the unique largest `j`, namely `2s`.  Hence, whenever
`D_(s,i)` is nonzero, no other canonical cofactor can cancel its leading
lambda term in complementary-minor Cauchy--Binet.  Equations (7) and (13)
therefore give

\[
 \boxed{
 (G_s^{-1})_{c_*,d_i}
 =\kappa_{s,i}t^{-(i+s+1)}+O(t^{-i-s}),
 \qquad 2s\le i<N,}                              \tag{14}
\]

where `kappa_(s,i)` is a nonzero rational number.  Up to the fixed chart
and parity orientation, its numerator contains

\[
 (-3s)P_s\,{i!\over K!}\,E_{s,K-i}.              \tag{15}
\]

The exponent in (14) follows directly from Rees scaling.  Deleting row
`d_i`, actual column `c_*`, and canonical label `j=2s` changes the inverse
valuation by

\[
 -d_i+s+(i-2s)=-(i+s+1).                         \tag{16}
\]

For `i<2s`, (7) says only that this maximal-Taylor contribution vanishes;
it does not assert that the whole inverse entry is zero.

Write `i=K-r`.  Since `B=N+s`, (14) becomes

\[
 (G_s^{-1})_{c_*,d_{K-r}}
 =\kappa_{s,K-r}t^{-(B-r)}+O(t^{-(B-r)+1}),
 \quad0\le r\le s^2.                             \tag{17}
\]

Consequently the inverse-system probes

\[
 X_r=\pi_B(t^BG_s^{-1}e_{d_{K-r}})               \tag{18}
\]

have

\[
 (X_r)_{c_*}=\kappa_{s,K-r}t^r+O(t^{r+1}).        \tag{19}
\]

Thus every initial segment `r=0,...,m-1`, with `m<=s^2+1`, has a
triangular nonzero projection to the first `m` source coefficients of the
single type `c_*`.  This is strictly more adjugate information than the
one maximal pole proved by PHF.

## 3. The local cross-`v` block

The wall collision singled out in the local-chain analysis has types

\[
 A_d=(d,0,0),\qquad B_d=(d-2,0,1).               \tag{20}
\]

Put

\[
 z={w\over1+tw}.
\]

After shifting `B_d` back once so that its first radial degree agrees with
`A_d`, the two columns have the exact form

\[
 A_d=z^d,\qquad
 t^{-1}B_d=z^{d-2}{e^{tw^2}-1\over t}.           \tag{21}
\]

At deficits `d,d+1`, their first two coefficient rows are

\[
 \begin{pmatrix}1&1\\-d&-(d-2)\end{pmatrix},
 \qquad
 \boxed{\det=2.}                                 \tag{22}
\]

Indeed, `(1+tw)^(-d)` has next coefficient `-d`, while the leading
`tw^2` in `e^(tw^2)-1` followed by `(1+tw)^(-(d-2))` has next coefficient
`-(d-2)`.  More precisely, subtracting the two columns in (21) gives

\[
 t^{-1}B_d-A_d
 =z^{d-2}\left{
 t\left(2w^3+{1\over2}w^4\right)+O(t^2)
 \right}.                                       \tag{23}
\]

Thus the next local symbol is the band `(2,1/2)`, not just an unspecified
nonzero remainder.  Formula (22) is an all-`d` identity.  It proves that each local
adjacent-`v` collision can be separated without losing a pivot over
characteristic zero.

Together, (22)--(23) and the confluent product (5) account for all nonzero
diagonal factors in the unrestricted `Q,P,rho` normal form: confluent
Vandermonde separates the Hermite nodes, and (22) separates the two local
parity/cross-`v` branches.

They do **not** by themselves factor the finite-wall adjugate evaluation.
The reason is visible in Note 1094.  Writing

\[
 t^{B+k}G^{-1}e_i=X_{i,k}+t^BZ_{i,k}             \tag{24}
\]

gives the actual wall value

\[
 \Lambda_{i,k}(B+j,d)
 =\mathbf1_{j=k}\mathbf1_{d=i}
  -[t^j]e_d^TGZ_{i,k}.                           \tag{25}
\]

The factors (5) and (22)--(23) determine the first term after unrestricted local
elimination.  They impose no support bound on the second term, which is the
finite-window backflow.  Multiplying the local determinants and declaring
the answer triangular would therefore assume `AWT(s)`.  The pivot exchange
at page four in Note 1096 is a concrete warning that the ordinary order
does not make this correction triangular automatically.

## 4. What has and has not been proved for `AWT(s)`

The proved contribution is now:

1. the pointed adjugate column has the nonzero principal-part tail
   (14)--(19);
2. all Hermite-node factors in that tail are the positive product (5) and
   the positive symmetric factors (6);
3. every local `A_d/B_d` wall collision has determinant `2` and next
   band symbol `(2,1/2)`;
4. hence a zero in the desired wall minor can only come from the relative
   old-row correction in (25), not from a local Hermite or cross-`v`
   multiplicity.

This is not yet `AWT(s)`.  In particular, the raw wall deficits are low,
whereas (14) is a high odd-row tail.  Passing from that tail to the
`Q,P,rho` wall representatives uses precisely the relative reduction whose
finite-window part is unknown.

## 5. The remaining determinant, with and without triangular injection

At shell distance `n`, after lower shell degrees have been removed, let
`E_T` be the matrix of the `n` formal triangular `Z,Q` representatives and
let

\[
 E_H=\left(Q^{n-1-2b}P^b\rho\right)_
 {0\le b<\lceil n/2\rceil}                      \tag{26}
\]

be the half-wall representatives, both written in the actual boundary-row
coordinates.  Let `mathcal X` denote the explicit inverse-system matrix whose
columns are all

\[
 X_{i,k}=\pi_B\left(
 t^{B+k-F_s}\delta_s(t)^{-1}\operatorname {adj}(G_s)e_i
 \right).                                       \tag{27}
\]

The entries of `E_T mathcal X` and `E_H mathcal X` are therefore explicit
finite cofactor expressions from the original `coefficient` formula.
Unconditionally, `WI` on this shell is equivalent to the existence of
`n+h_n` probe columns `C` such that

\[
 \boxed{
 \det\begin{pmatrix}E_T\mathcal X\\E_H\mathcal X\end{pmatrix}_C
 \ne0.}                                          \tag{28}
\]

This is the full relative cofactor determinant on one shell.  The local
calculations above give its formal candidate diagonal, but do not yet prove
that its actual triangular part survives old-row backflow.

If, as a first step, one proves that there are `n` columns `J` for which

\[
 A_J=(E_T\mathcal X)_J                           \tag{29}
\]

is nonsingular, then the actual triangular chain has been injected.  The
formal chain calculation, (5), and (22)--(23) give a candidate `J`, but
the nonvanishing of (29) is part of the finite-wall problem.  Choose

\[
 h_n=\left\lceil{n\over2}\right\rceil            \tag{30}
\]

additional columns `L`.  After eliminating the triangular chain, the
only remaining matrix is

\[
 \boxed{
 S_{s,n}(J,L)=
 (E_H\mathcal X)_L
 -(E_H\mathcal X)_J A_J^{-1}(E_T\mathcal X)_L.} \tag{31}
\]

It has size `h_n x h_n`.  The relative Schur lemma gives

\[
 \boxed{
 WI(s,n)\iff
 \det S_{s,n}(J,L)\ne0
 \text{ for some (equivalently, a suitable) }L,} \tag{32}
\]

once the actual triangular block (29) has been proved and fixed.  Formula
(31), with (27), is then the smallest remaining determinant: all `n`
ordinary-chain directions have been removed, so fewer than `h_n` rows
cannot certify independence of the `h_n` half-wall classes.  Without
nonvanishing of (29), the correct target is the combined determinant (28),
not the Schur determinant alone.

If the correction in (25) is discarded, (31) is the weighted-Pascal
minor of Note 1089 and its diagonal is a product of powers of `2` and
confluent-Vandermonde factors.  `AWT(s)` is exactly the assertion that the
actual correction does not cancel this determinant.  Thus the remaining
problem is no longer an unspecified full adjugate or full Smith basis: it
is the explicit combined determinant (28), or conditionally the relative
cofactor determinant (31) of order `ceil(n/2)` after the actual triangular
block has been certified.

## 6. Verification

Run

```text
python tools/check-pointed-adjugate-tail.py 1 2 3 4
```

The checker constructs every matrix (4), verifies (7) exactly over the
rationals, and confirms the sharp support interval (8).  These finite
calculations audit row normalization and signs.  The all-page proof is the
confluent alternant identity (9)--(11).
