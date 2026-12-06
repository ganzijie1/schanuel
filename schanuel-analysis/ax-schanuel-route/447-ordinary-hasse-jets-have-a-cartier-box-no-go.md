# Ordinary Hasse jets have a Cartier-box no-go

## Status

`THEOREM` for ordinary formal power-series jets.  This strengthens the
test in Note 445: a divisible chosen square is not a primitive Smith gain
when the complete target contains a unit Cartier minor.

## 1. The smallest exact block

Put \(z=1+t\), choose \(0\le q<p\), and take the two columns

\[
 f_0=z^q,\qquad f_1=z^{q+p}.
\]

The rows \(D_t^{[0]},D_t^{[1]}\) at \(t=0\) give

\[
 A_q=\begin{pmatrix}1&1\\ q&q+p\end{pmatrix},
 \qquad \det A_q=p,
 \qquad \operatorname{SNF}(A_q)=(1,p).
\]

The source columns are primitive and the determinant has logarithmic
complex size.  Nevertheless, after adding the order-\(p\) row,

\[
 D^{[p]}z^q=0,
 \qquad
 D^{[p]}z^{q+p}=\binom{q+p}{p}\equiv1\pmod p.
\]

The rows \(0,p\) therefore contain a unit minor.  The complete \(3\times2\)
jet matrix has Smith factors \((1,1)\).  For \(q=0\), the restoring entry
is exactly one.

The larger binomial block with column exponents
\(0,1,\ldots,p-2,p\) and rows \(0,\ldots,p-1\) likewise has determinant
\(p\) and Smith form \((1,\ldots,1,p)\).  Replacing the last row by the
order-\(p\) row produces a unit determinant.

## 2. Tensoring with the second fundamental form

On a curve direction where the intrinsic carrier has

\[
 \phi=t^2a(t),\qquad a(0)=a_0\in\mathcal O^\times,
\]

take \(F_0=\phi\), \(F_1=z^p\phi\).  The rows of orders two and three,
after a unit triangular change accounting for higher coefficients of
\(a\), give

\[
 \begin{pmatrix}a_0&a_0\\ a_1&a_1+p a_0\end{pmatrix},
 \qquad \det=p a_0^2.
\]

But an order-\(p+2\) row restores a unit minor modulo \(p\).  The same
argument applies to \(Q=c\cdot h\), its \(Q_{ab}\), and any unit Macaulay
minor of Note 442.  A fixed Hessian coefficient divisible by \(p\) only
contributes the pre-existing content of that coefficient; it is not a
new Frobenius Smith factor.

## 3. Cartier-box theorem

Let

\[
 R=\mathcal O[[t_1,\ldots,t_d]],
 \qquad
 J_{<p}=\{D^{[\alpha]}:0\le\alpha_i<p\}.
\]

The coefficient map defined by \(J_{<p}\) identifies the Cartier-box
quotient

\[
 R/(t_1^p,\ldots,t_d^p)
\]

with its monomial coefficient lattice.  Therefore:

- if the reductions of the proposed mixed columns are independent in
  this quotient, a low-Hasse-order maximal minor is a unit and the
  primitive determinant divisor is one;
- if they are dependent, the selected truncated square may acquire a
  \(p\)-factor, but full primitive rank in \(R\) is restored by a row
  crossing a Cartier boundary, which supplies a unit maximal minor.

Thus ordinary formal jets admit no block that is simultaneously
source-primitive, full in the complete target, and endowed with a genuine
Frobenius Smith divisor merely by truncating Cartier pivots.  Cross terms
do not create a third case: if they repair the reduction to full rank,
the determinant becomes a unit.

## 4. Consequence for the route

`BARRIER.` Notes 443--446 cannot be completed inside the ordinary Hasse
jet lattice.  A genuine prime divisor must come from an arithmetic target
whose *complete* reduction is itself non-saturated: for example a
non-split crystalline or syntomic \(F/V\)-extension, rather than a
chosen submatrix of a free power-series jet module.

The next target is consequently not another truncation rule.  It is an
extension class sharing the circuit's second-fundamental-form source in
which the Cartier restoring row is unavailable integrally, not merely
omitted by hand.

Notes 303, 304, and 366 already exclude the ordinary logarithmic/Kummer
realization of this idea: normalized Witt Frobenius is unit-root,
crystalline \(p\) is only the Tate factor, and a pointwise rank-two
filtered-Frobenius offset is gauge-removable.  Thus "non-split extension"
here means a genuinely higher relative \((\varphi,\nabla)\) or comparable
positive-slope object, not the standard first Kummer extension.
