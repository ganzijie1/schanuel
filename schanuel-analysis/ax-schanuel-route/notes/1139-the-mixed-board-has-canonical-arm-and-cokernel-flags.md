# The mixed board has canonical arm and cokernel flags

## 1. Two flags of size `s(s+1)`

Fix a Hermite block `v=s-q`, where `1<=q<=s`, and put `n=2q+1`.
After the Bernstein spine

\[
 S_a=(p-1)^ap^{n-a},\qquad0\le a\le n,
\]

has filled polynomial degrees at most `n`, its canonical left cokernel flag
consists of the two high jet rows for every arm index:

\[
 \boxed{
 \mathcal L_s={(q,r,\epsilon):
 1\le r\le q\le s,\ \epsilon\in\{0,1\}\},}             \tag{1}
\]

where the represented local polynomial degree is

\[
 k(q,r,\epsilon)=n+2r-1+\epsilon.                       \tag{2}
\]

The matching right flag is the closed-chart arm flag

\[
 \boxed{
 \mathcal R_s={(q,r,\sigma):
 1\le r\le q\le s,\ \sigma\in\{+,-\}\}.}              \tag{3}
\]

Here

\[
 D_r^+=P_{n-r,r},\qquad D_r^-=P_{n-r-1,r}.              \tag{4}
\]

Both flags have cardinality

\[
 |\mathcal L_s|=|\mathcal R_s|
 =2\sum_{q=1}^sq=s(s+1)=:N_s.                           \tag{5}
\]

These are a concrete version of the two abstract `s x (s+1)` rectangles
suggested in Note 1138.

## 2. The local flag pairing is unimodular

Order the two rows by degrees `n+2r-1,n+2r` and the two columns by
`D_r^+,D_r^-`.  After earlier spine and arm degrees have been eliminated,
the exact block is

\[
 \boxed{
 H_{q,r}=\begin{pmatrix}
 r-n&r-n+1\\
 1&1
 \end{pmatrix},qquad\det H_{q,r}=-1.}                  \tag{6}
\]

Consequently the complete flag matrix

\[
 H_s=\bigoplus_{q=1}^s\bigoplus_{r=1}^qH_{q,r}          \tag{7}
\]

has

\[
 \operatorname {rank}H_s=N_s,
 \qquad
 \det H_s=(-1)^{s(s+1)/2}.                              \tag{8}
\]

Thus the two flags are canonically and integrally dual before the radial
and Hermite corrections are restored.

Their Cartesian product

\[
 \boxed{\mathcal L_s\times\mathcal R_s}                 \tag{9}
\]

is a candidate four-index board.  It has `N_s^2=s^2(s+1)^2` cells, equal
to the exact mixed-kernel quotient dimension of Note 1138.  This equality
does not construct a map from the board to the mixed quotient; Note 1140
states this gap and gives exact finite witnesses for `s=1,2`.

## 3. Closed Hermite-excess connection entry

Return to `z=tw`.  For a chart type `c=(a,r,v)`, the Hermite expansion is

\[
 (e^{tw^2}-1)^v
 =\sum_{j\ge0}h_{v,j}t^{-v-j}z^{2v+2j},                \tag{10}
\]

where

\[
 \boxed{
 h_{v,j}={v!S(v+j,v)\over(v+j)!}.}                      \tag{11}
\]

Use the convention

\[
 b_a(k)=[z^k](1+z)^{-a}
 =\begin{cases}
 (-1)^k\binom{a+k-1}{k},&a>0,\
 \mathbf1_{k=0},&a=0.
 \end{cases}                                            \tag{12}
\]

Then the contribution of Hermite excess `j` to deficit row `d` is

\[
 \boxed{
 \Gamma^{(j)}_{d;(a,r,v)}
 =h_{v,j}\sum_{i=0}^r
   \binom ri2^{r-i}
   b_a\bigl(d-a-r-i-2v-2j\bigr).}                       \tag{13}
\]

It occurs at the unique radial displacement

\[
 \boxed{q-u=d-a-v-j.}                                   \tag{14}
\]

Equations (11)--(14) are the desired binomial/Stirling connection formula.
They include every leading, adjacent, and higher connection entry of the
finite block Hermite--Padé matrix.

For the adjacent excess-one connection,

\[
 h_{v,1}={v\over2},                                     \tag{15}
\]

so (13) becomes

\[
 \Gamma^{(1)}_{d;(a,r,v)}
 ={v\over2}\sum_{i=0}^r\binom ri2^{r-i}
 b_a(d-a-r-i-2v-2).                                     \tag{16}
\]

The bidegree `t^(-v-1)z^(2v+2)` is the leading Hermite bidegree of the
adjacent level `v+1`; hence (16), after projection by the unimodular flag
matrices (7), is the explicit adjacent-level cokernel connection.

One qualification is important: at `v=0`, (15) vanishes because the
scalar block has no positive Hermite excess.  Page-one mixed classes still
exist; they arise first from overlap of the `v=0` image with the leading
`v=1` image, and their subsequent corrections use positive excess in the
`v=1` block.  Thus the adjacent matrix (16) is part of the mixed differential,
not the whole mixed differential.

## 4. Page-one and page-two verification

For `s=1`, both flags have size two.  The local matrix is

\[
 H_1=\begin{pmatrix}-2&-1\\1&1\end{pmatrix},qquad
 \det H_1=-1.                                           \tag{17}
\]

The four flag pairs in `L_1 x R_1` have the same cardinality as the exact
four-dimensional mixed quotient.  A genuine assignment to representatives
requires the additional quotient construction of Note 1140.

For `s=2`, both flags have size six,

\[
 \operatorname {rank}H_2=6,qquad\det H_2=-1,            \tag{18}
\]

and the candidate flag board has `6^2=36` cells.  Exact rational reduction
of the complete lower matrix gives mixed quotient dimension 36.  Its leading
Hermite-height/slope pivots are exactly the 24+12 distribution recorded in
Note 1138.

The verification also expands (13) for every active chart column, every
lower deficit, and a radial window containing the required excesses, and
checks it against the original exact symbol coefficient.  Thus the flag
sizes, unit pivots, connection entries, and mixed dimensions agree
simultaneously on `s=1,2`.

## 5. What is proved and what remains conjectural

The following are now proved uniformly:

1. the two explicit flags (1), (3), each of size `s(s+1)`;
2. their unimodular local pairing (6)--(8);
3. the exact all-excess connection formula (13)--(14);
4. the equality between flag-board size and mixed-kernel dimension.

What is not yet proved for arbitrary `s` is that shifted-Popov elimination
of the full connection matrix (13) assigns one and only one pivot to every
cell of (9), with no cancellation across different excess paths.  The
`s=1,2` exact calculation proves this at the level of rank and leading
pivot counts, but not yet as a canonical all-page cell-to-generator
bijection.  The remaining determinant is now an explicit
Stirling--binomial Ferrers determinant.

## 6. Verification

Run

```text
python tools/check-d2-cokernel-flag-connection.py 1 2
```

The calculation is over `Q`; no modular ranks or floating-point
approximations are used.

The same exact check has now been run for pages `s=3` and `s=4`:

```text
s=3: left/right flag size 12, det 1, mixed quotient 144
s=4: left/right flag size 20, det 1, mixed quotient 400
```

Thus the flag cardinality, unit local pairing, connection formula, and
actual quotient dimension agree through the first four pages. The remaining
all-page statement is still the shifted-Popov non-cancellation of the full
connection matrix.
