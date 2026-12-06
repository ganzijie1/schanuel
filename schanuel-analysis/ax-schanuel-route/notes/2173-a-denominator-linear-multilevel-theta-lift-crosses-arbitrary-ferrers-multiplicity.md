# Note 2173. A denominator-linear multilevel theta lift crosses arbitrary chain multiplicity

## 1. Hasse osculating operators

Let (P\in\mathbf Q[x,y]), let (L=(L_x,L_y)) satisfy
\[
 P(L)=0,\qquad P_y(L)\ne0,
\]
and put
\[
 \tau=-{P_x(L)\over P_y(L)}.
\]
Choose a rational convergent (r=p/Q\ne\tau), in lowest terms, with
\[
 |r-\tau|<Q^{-2}.                                      \tag{1.1}
\]

Write \(\partial_x^{[j]}=\partial_x^j/j!\) for Hasse derivatives and
define
\[
 \boxed{
 \Theta_0=1,\qquad
 \Theta_j=\partial_x^{[j]}
 +r\,\partial_x^{[j-1]}\partial_y\quad(j\ge1).}       \tag{1.2}
\]
Every level contains (r) only linearly.  Consequently multiplying each
row by (Q) clears the slope denominator at every height.

## 2. Exact theta lowering

Let (z=x-L_x).  Hasse's product rule gives
\[
 \boxed{[\Theta_j,z]=\Theta_{j-1}\qquad(j\ge1).}       \tag{2.1}
\]
More generally, after evaluation at (L),
\[
 \boxed{
 \Theta_j(z^\ell P)(L)=
 \begin{cases}
 \Theta_{j-\ell}P(L),&0\le\ell\le j,\\
 0,&\ell>j.
 \end{cases}}                                         \tag{2.2}
\]
For \(\ell=j\), the value is (P(L)=0).

Use rows \(\Theta_1,\ldots,\Theta_k\) and columns
\(P,zP,\ldots,z^{k-1}P\).  Equation (2.2) makes the matrix lower
triangular.  Its diagonal is
\[
 \varepsilon:=\Theta_1P(L)=P_x(L)+rP_y(L)
 =P_y(L)(r-\tau).                                      \tag{2.3}
\]
Therefore, in the displayed orders,
\[
 \boxed{
 \det\bigl(\Theta_j(z^\ell P)(L)\bigr)_
 {1\le j\le k,\ 0\le\ell<k}=\varepsilon^k.}          \tag{2.4}
\]
There is no factorial and no hidden sign.

Replacing (z^\ell P) by (x^\ell P) is a lower-unitriangular column
change, so (2.4) remains unchanged.  Arbitrary row and column listings add
only their two permutation signs, exactly as in Note 2134.

## 3. Denominator ledger

Multiplying each of the (k) rows by (Q) gives integral/rational Hasse
coefficients (Q\partial_x^{[j]}+p\partial_x^{[j-1]}\partial_y), and
\[
 \boxed{
 \left|Q^k\det\bigl(\Theta_j(x^\ell P)(L)\bigr)\right|
 =Q^k|P_y(L)|^k|r-\tau|^k
 <|P_y(L)|^kQ^{-k}.}                                  \tag{3.1}
\]
Thus every added theta level contributes one complete inverse power of
(Q) **after** its visible denominator has been cleared.  The gain is
linear in the multiplicity (k), with no deterioration at higher levels.

For (k=2), ordinary derivatives multiply the second row by (2!), and
(2.4) becomes (2(D_1P)^2), recovering Note 2133.  Formula (2.4) is the
all-height Hasse normalization of that block.

## 4. Ferrers interface

The theorem above is unconditional for one arbitrary-length distinguished
(x)-chain.  It also applies to a union of such chains whenever the
remaining-coordinate filtration has already made their off-chain blocks
strictly triangular; then a chain of length (k_a) contributes
\(\varepsilon^{k_a}\), and a packet with (K=\sum_a k_a) boxes costs only
(Q^K).

For a completely general multivariable Ferrers order ideal, Note 2134
still proves the formal determinant \(\varepsilon^K\), but an additional
compatibility check is required before replacing all of its Hasse rows by
the denominator-linear operators (1.2).  No such general replacement is
claimed here.  What is proved is precisely the all-height chain needed by
the two-level block of Note 2133, without the false
(Q^{1+2+\cdots+k}) charge produced by powers of one directional
derivative.

## 5. Interface with the critical Cayley border

Notes 2171--2172 show that the operator-level Cayley/beta border is
degree-neutral at the (m^2)-scale after its exact cokernel divisor is
removed.  Choose (K=\kappa m+O(1)) disjoint theta levels and a convergent
with
\[
 \log Q=\sigma m+o(m),\qquad \kappa,\sigma>0.          \tag{5.1}
\]
Then (3.1) contributes the strict selected-place gain
\[
 -\kappa\sigma m^2+o(m^2)                              \tag{5.2}
\]
beyond the critical Cayley ledger.

The remaining comparison is now sharply localized: prove that the
saturated kernel-adapted completion of these theta rows has transition
height **strictly less** than (K\log Q), or that its missing part is
absorbed by the same determinantal divisor in Note 2172.  The coarse
Hadamard bound of Note 2137 is exactly (K\log Q+O(K\log M)) and would
consume (5.2) at equality.  Thus the sole next theorem is a primitive
theta-row Pluecker bound, not another analytic smallness estimate.

Run

    python tools/check-note2173-multilevel-theta-lift.py
