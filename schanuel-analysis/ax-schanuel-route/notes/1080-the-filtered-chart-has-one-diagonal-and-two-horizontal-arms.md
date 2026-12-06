# The filtered chart has one diagonal and two horizontal arms

Status: this note computes the exact bigraded initial diagram of every
saturated chart block.  It is a filtration-safe replacement for the
unweighted monomial reduction.  It explains why two, rather than one,
Ferrers staircases occur in `TSK(s)`.  The final global cancellation between
successive Hermite blocks is still to be proved.

## 1. The two relevant degrees

For a fixed Hermite block put `n=2q+1` and use the local coordinate `x=p-1`.
The normalized analytic chart function is

\[
 f_{a,r}(x)=x^{a+r}(x+2)^r(1+x)^{-a}.          \tag{1}
\]

Give a chart column the bidegree

\[
 (A,J)=(a,\operatorname {ord}_{x=0}f_{a,r}).   \tag{2}
\]

The first coordinate is the Rees/radial shift and the second is the Taylor
vanishing order.  Since the remaining factor in (1) is a unit,

\[
 J=a+r,
 \qquad [x^J]f_{a,r}=2^r\ne0.                  \tag{3}
\]

## 2. Exact initial diagram

Insert the closed chart of Note 1079.  Its bidegrees are

\[
 \mathcal D_q=\{(a,a):0\le a\le2q+1\},         \tag{4}
\]

\[
 \mathcal U_q=\{(2q+1-r,2q+1):1\le r\le q\}, \tag{5}
\]

\[
 \mathcal L_q=\{(2q-r,2q):1\le r\le q\}.     \tag{6}
\]

Thus the associated diagram is one full diagonal and two horizontal arms.
All initial coefficients are powers of two, hence nonzero in characteristic
zero.  The excess Taylor delay over Rees weight is

\[
 J-A=0\quad\hbox{on }\mathcal D_q,
 \qquad J-A=r\quad\hbox{on the `r`-th cells of both arms}. \tag{7}
\]

This calculation retains the `a`-filtration which the ordinary monomial
basis change loses.

The delay Hilbert polynomial of one block is therefore

\[
 H_q(z)=(2q+2)+2\sum_{r=1}^q z^r.              \tag{7a}
\]

Across all Hermite blocks `q=0,...,s` it is

\[
 H_{\le s}(z)=(s+1)(s+2)
       +2\sum_{r=1}^s(s-r+1)z^r.               \tag{7b}
\]

These identities are exact, but they do not yet include the parity map from
Taylor order to deficit rows.

## 3. Why two Ferrers components are forced

The diagonal (4) supplies the ordinary triangular Newton flag.  The two arms
(5)--(6) are the only columns whose Taylor order is strictly larger than
their Rees weight, and for every `r=1,...,q` they supply exactly two such
cells, one in each parity-adjacent Taylor row `2q,2q+1`.

Consequently any residual-kernel proof based on initial terms must split into
an ordinary staircase coming from repeated loss along the diagonal and a
second parity-balanced component coming from the paired horizontal arms.
This matches the two candidate boards of Note 1078,

\[
 \mathcal T_n=\{(i,j):0\le j<i\},\qquad
 \mathcal H_n=\{(i,j):0\le j<\lceil i/2\rceil\}. \tag{8}
\]

Their shell sizes `i` and `ceil(i/2)` reflect respectively the diagonal
Newton loss and the alternating availability of the two adjacent arm rows.
This is a structural explanation, not yet the required global bijection.
In particular, (7a)--(7b) alone do not prove the half-slope: that ceiling
also uses the Taylor-parity split `d=2i+epsilon` and the Hermite factor
`(e^{tw^2}-1)^v`.

## 4. Exact remaining filtered lemma

To finish `TSK(s)`, it is enough to prove the following statement using
(4)--(6).

> **Filtered two-arm elimination.**  Order all block diagrams by decreasing
> Hermite index `v`, then by increasing Taylor order, and perform the lower
> rectangle elimination.  At boundary distance `n`, diagonal cells left
> without pivots are in bijection with `T_n`, arm cells left without pivots
> are in bijection with `H_n`, and the next source jet has nonzero initial
> coefficient on every cell of their outer shells.

Because (3) makes every proposed initial coefficient nonzero, a proof of the
zero pattern and the bijection proves the actual rank by triangularity.  No
cancellation estimate is then needed.  What is not yet written is the
uniform bookkeeping showing that elimination across adjacent `v` blocks
produces exactly the ceiling in (8).
