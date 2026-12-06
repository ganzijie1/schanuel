# Note 2133. The two-level osculating Hermite block squares the critical tangent error

## 1. The critical two-variable setting

Let (P\in\mathbf Q[x,y]) be the least-degree, least-arity relation at
(L=(L_x,L_y)), and suppose after exchanging coordinates that

\[
 P(L)=0,qquad P_y(L)\ne0.                                  \tag{1.1}
\]

The tangent slope is

\[
 \tau=-{P_x(L)\over P_y(L)}.                                \tag{1.2}
\]

By Note 2132, (\tau\notin\mathbf Q): a rational slope would give a
nonzero rational tangent direction and hence a translation stabilizer/arity
descent.

Choose a rational convergent (r=p/q) to (\tau), so

\[
 0<|r-\tau|<q^{-2}.                                         \tag{1.3}
\]

The first tangent operator

\[
 D_1=\partial_x+r\partial_y                                  \tag{1.4}
\]

therefore satisfies

\[
 D_1P(L)=P_y(L)(r-\tau)=O(q^{-2}),                           \tag{1.5}
\]

but clearing (r=p/q) costs (q).  One level alone is only the critical
linear-form situation.

## 2. Add one osculating level

For arbitrary rational (s,t), define

\[
 D_2=\partial_{xx}+2r\partial_{xy}
     +s\partial_{yy}+t\partial_y.                            \tag{2.1}
\]

Use the two columns

\[
 P,qquad xP.                                                \tag{2.2}
\]

At a point of (P=0), the product rules give

\[
 \begin{aligned}
 D_1(xP)&=xD_1P,\\
 D_2(xP)&=xD_2P+2D_1P.
 \end{aligned}                                               \tag{2.3}
\]

Consequently the Hermite block has the exact determinant

\[
 \boxed{
 \det\begin{pmatrix}
 D_1P&D_1(xP)\\
 D_2P&D_2(xP)
 \end{pmatrix}_{L}
 =2\bigl(D_1P(L)\bigr)^2.}                                  \tag{2.4}
\]

The unknown second derivative (D_2P(L)), the base coordinate (L_x),
and both free curvature coefficients (s,t) cancel.  This is a literal
two-level theta lift: the second row does not require a better rational
approximation, but it forces the first tangent defect to occur twice.

## 3. Strict denominator ledger

Take (s,t\in q^{-1}\mathbf Z), or simply (s=t=0).  Multiplying each row
by (q) clears all slope denominators.  Equations (1.3)--(2.4) give

\[
 q^2\left|\det\begin{pmatrix}
 D_1P&D_1(xP)\\D_2P&D_2(xP)
 \end{pmatrix}_{L}\right|
 =2q^2|P_y(L)|^2|r-\tau|^2
 <2|P_y(L)|^2q^{-2}.                                        \tag{3.1}
\]

Thus the two-level block has a strict (q^{-2}) surplus after its visible
denominators are cleared.  It also has exact nonvanishing, since
(P_y(L)\ne0) and (r\ne\tau).

This succeeds where Note 2130 failed: the small normal is the irrational
gradient direction, not the fixed rational coefficient hyperplane, so
lattice discreteness does not turn the defect into zero.

## 4. Ferrers interpretation and sign

The columns (P,xP) form the first two boxes in the principal-ideal
Ferrers strip, and the rows (D_1,D_2) are the first and second osculating
levels.  With the displayed column order and row order, the determinant is
(+2(D_1P)^2); reversing either order changes the sign once.  Hence this
base block supplies the exact nonzero sign and multiplicity needed before
larger Ferrers completion.

The same product-rule mechanism extends:

\[
 D_k(x^jP)
\]

is triangular in the derivative level and multiplier degree.  Its diagonal
contains falling-factorial coefficients and powers of (D_1P).  The next
algebraic task is to prove the corresponding determinant formula for an
arbitrary Ferrers staircase and control its column-order sign--the task the
user singled out earlier.

## 5. What remains before a number-theoretic contradiction

The local block (2.4) is a transcendental endpoint identity, not yet an
algebraic integer.  It must be embedded into the interpolation determinant
of arXiv:2611.30820/2611.39117:

1. torus-character columns make the global minor algebraic and nonzero;
2. truncated logarithm charts give finite-place denominator control;
3. labelled conjugate-tuple centers make every embedding analytically good;
4. the row expansion must retain (2.4) as a forced factor at every collision.

If this embedding loses no additional (q^2), (3.1) gives the strict
all-place surplus for the two-logarithm base case.  Higher arity then uses
Note 2132's tangent surplus and the minimal-counterexample induction.

Run: `python tools/check-note2133-two-level-osculating-block.py`

