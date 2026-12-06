# Excess one does not give the mixed flag lifting

## 1. The proposed transition already fails at `s=1`

The flags of Note 1139 do not come with a map to the mixed quotient.  The
only transition proposed there was the adjacent positive-excess term

\[
 \Gamma^{(1)}_{d;(a,r,v)}
 ={v\over2}\sum_{i=0}^r\binom ri2^{r-i}
 b_a(d-a-r-i-2v-2).                                   \tag{1}
\]

On page `s=1` the only adjacent direction starts at `v=0`.  But

\[
 (e^{tw^2}-1)^0=1,
 \qquad h_{0,j}=0\quad(j>0),                           \tag{2}
\]

so every positive-excess entry from that block is zero.  Multiplying by
the invertible local flag matrices `H_{q,r}` cannot change this.  Hence
the transition induced by (1), on any tensor arrangement of the two
flags, has

\[
 \boxed{\operatorname {rank}A^{\rm excess}_1=0,}       \tag{3}
\]

whereas the mixed quotient has dimension four.  It is therefore not a
`4 x 4` unitriangular matrix.  This is the smallest possible counterexample.

Consequently there is no transition matrix to “reverse” from the exact
representatives until an additional leading-overlap map is specified.
Assigning the ordered representatives of Note 1140 to the board gives the
identity matrix by definition, but that does not prove the flags or (1)
induced it.

## 2. What actually produces the four page-one classes

Let `A_v` be the finite lower matrix restricted to source level `v`.  For
two levels there is a canonical isomorphism

\[
 {\ker[A_0\ A_1]\over\ker A_0\oplus\ker A_1}
 \longrightarrow \operatorname {im}A_0\cap
                    \operatorname {im}A_1,
 \qquad [(x_0,x_1)]\longmapsto A_0x_0=-A_1x_1.         \tag{4}
\]

Exact page-one reduction gives

\[
 \dim(\operatorname {im}A_0\cap\operatorname {im}A_1)
 =\operatorname {rank}A_0+\operatorname {rank}A_1
  -\operatorname {rank}[A_0\ A_1]=4.                  \tag{5}
\]

The `v=1` projections of the four explicit relations `G_0,...,G_3` have
four independent images under `A_1`.  Thus all four mixed classes arise
from the intersection of the two **leading images**, before any positive
excess correction is used.

## 3. The correct first-excess recurrence

Although it cannot create the initial overlap, excess one does control the
first correction after a leading overlap has been chosen.  If `m=q-u` is
retained as a separate radial coordinate, the exact recurrence is

\[
 \boxed{
 \Gamma_v^{(1)}(d,m)
 ={v\over2}\Gamma_v^{(0)}(d-2,m-1),\qquad v>0.}        \tag{6}
\]

Indeed both sides have the same binomial sum, and their support conditions

\[
 m=d-a-v-1,
 \qquad m-1=(d-2)-a-v                                 \tag{7}
\]

agree.  Formula (6) has been checked exactly for every active chart type
through `s=3`.

At a fixed output row `q`, the shifted term uses

\[
 u=q-m=q-d+a+v+1.                                      \tag{8}
\]

It stays inside the finite source interval precisely when

\[
 \boxed{0\le q-d+a+v+1\le B-1.}                       \tag{9}
\]

More generally excess `j` has

\[
 0\le q-d+a+v+j\le B-1.                               \tag{10}
\]

These inequalities are the exact radial no-overflow condition; any
induction must either satisfy them termwise or prove cancellation of the
corresponding boundary obstruction.

## 4. Corrected inductive proposition

Put

\[
 A_{<v}=[A_0\ \cdots\ A_{v-1}],\qquad
 K_{\le v}=\ker[A_{<v}\ A_v].
\]

Linear algebra gives, without a conjectural flag identification,

\[
 \boxed{
 {K_{\le v}\over K_{\le v-1}+K_v}
 \simeq \operatorname {im}A_{<v}\cap\operatorname {im}A_v.} \tag{11}
\]

A viable all-page induction is therefore:

1. construct Ferrers bases for the two image spaces in (11);
2. prove their leading-overlap matrix has a full-rank minor of the required
   new-height dimension;
3. choose compatible Popov sections `S_{<v},S_v` on the intersection and
   lift `y` to the kernel vector
   `(S_{<v}y,-S_vy)`;
4. apply (6) and its higher-excess analogues recursively, checking (10) at
   every correction.

For `s=2`, the required intersection dimensions are the already verified
new-height counts `24` at `v=1` and `12` at `v=2`.  The missing lemma is
now the nonvanishing of these **leading-overlap** Ferrers minors, not the
false excess-one unitriangularity assertion.

## 5. Verification

Run

```text
python tools/check-d2-first-excess-lifting-counterexample.py
```

The calculation verifies (3), (5), independence of the four explicit
overlap images, and recurrence (6), all exactly over `Q`.
