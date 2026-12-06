# Note 2254. Minimal-degree relations forbid nontrivial algebraic endpoint-jet cancellation

## 1. Minimal relation principle

Let \(K=\overline{\mathbf Q}\), let \(L\in\mathbf C^n\), and choose a
nonzero relation

\[
 P\in K[X_1,\ldots,X_n],\qquad P(L)=0,             \tag{1.1}
\]

of minimal total degree \(d\).  Then no nonzero polynomial of degree
\(<d\) over \(K\) vanishes at \(L\).

Let

\[
 \mathcal D=\sum_{0<|\alpha|\le r}c_\alpha\partial^\alpha,
 \qquad c_\alpha\in K.                             \tag{1.2}
\]

Since every derivative lowers total degree,
\(\deg(\mathcal DP)<d\).  Therefore

\[
 \boxed{
 (\mathcal DP)(L)=0\quad\Longrightarrow\quad
 \mathcal DP=0\ \text{as a polynomial}.}          \tag{1.3}
\]

This elementary implication is decisive for endpoint cancellation.

## 2. First endpoint layer

Suppose several normalized logarithm tails have been arranged to share
one endpoint \(R\), with

\[
 t_i(q)=C_iR^qq^{-1}(1+o(1)),\qquad C_i\in K.      \tag{2.1}
\]

Then

\[
 P(L-t(q))=
 -R^qq^{-1}\sum_iC_iP_i(L)+O(R^qq^{-2})+O(R^{2q}). \tag{2.2}
\]

If the leading endpoint coefficient vanished, (1.3) applied to
\(\mathcal D=\sum_iC_i\partial_i\) would imply

\[
 \sum_iC_iP_i=0                                   \tag{2.3}
\]

identically.  Thus a constant algebraic endpoint combination can cancel
only along a genuine translation symmetry of the polynomial \(P\), not
because the isolated point happens to satisfy \(P(L)=0\).

After a linear change of variables, every such constant symmetry is a
dummy variable absent from \(P\) and can be removed.  For a relation
with no dummy direction, the leading common-endpoint layer is nonzero.

## 3. Every finite endpoint jet has the same obstruction

At any fixed endpoint layer, the coefficient obtained from the finite
Taylor expansion of \(P(L-t)\) is a finite algebraic combination

\[
 Q(L)=\sum_{\alpha\ne0}c_\alpha
       (\partial^\alpha P)(L).                     \tag{3.1}
\]

Again \(\deg Q<d\).  Hence \(Q(L)=0\) forces the differential syzygy
\(Q=0\) identically.  Consequently:

> No finite algebraic constant-coefficient theta/osculating combination
> can remove a top endpoint jet specifically because of a minimal
> isolated relation.  It either fails to cancel or is a universal
> differential symmetry already present away from the relation point.

Universal syzygies cannot supply a relation-specific product-formula
surplus; they also act in the nonzero rational moment models of
Note 2253.

## 4. Polynomial-coefficient tangent fields do not evade the audit

There are many polynomial tangent derivations, for example

\[
 P_j\partial_i-P_i\partial_j,                      \tag{4.1}
\]

which annihilate \(P\) identically.  More generally, if a polynomial
differential operator satisfies

\[
 \mathcal DP=HP,                                   \tag{4.2}
\]

then evaluating it at \(L\) gives a cancellation.  But (4.2) is an
identity in the principal ideal \((P)\); at algebraic truncations it
only reproduces the existing factor \(P(g_N)\).  Powers and ideal
multiples scale analytic smallness and arithmetic height together, as in
Notes 2125 and 2227, and do not by themselves create a new determinant
efficiency.

Thus the remaining ELC mechanism, if it exists, must be genuinely
determinantal or non-constant in the growing packet order.  It cannot be
a finite scalar annihilation of endpoint Taylor coefficients.

## 5. Consequence for the route

Notes 2250--2253 show that universal growing endpoint differences are
product-formula neutral.  The present note shows that finite algebraic
relation-specific endpoint cancellation is either impossible by
minimality or universal by a differential syzygy.  The surviving target
is narrower:

* a growing-order determinant identity whose cancellation uses the full
  relation ideal but whose evaluation-lattice content is smaller than
  its archimedean endpoint loss; or
* a geometric arithmetic-germ propagation theorem beyond constant-field
  Ax--Schanuel.

This rules out the simplest interpretation of “multilevel theta lifting
past multiplicity” without ruling out a genuinely growing Ferrers/
determinantal construction.

## 6. Verification

Run `python tools/check-note2254-minimal-relation-endpoint.py`.

