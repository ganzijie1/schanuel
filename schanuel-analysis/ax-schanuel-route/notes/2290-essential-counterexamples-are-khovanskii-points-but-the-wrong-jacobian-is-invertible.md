# Essential counterexamples are Khovanskii points, but the wrong Jacobian is invertible

Jonathan Kirby proved that exponential algebraic closure agrees with the
closure defined by exponential derivations, and that every essential
counterexample to the Schanuel property lies in `ecl(emptyset)`.  See
*Exponential algebraicity in exponential fields*, especially Proposition
7.2:

<https://arxiv.org/abs/0810.4285>

The kernel-anchored minimal defect-one counterexample is essential: every
proper rational subspace has nonnegative predimension, while the full tuple
has predimension `-1`.  Hence its coordinates lie in `ecl(emptyset)`.
Equivalently, after including the Tate coordinate, there is a square
Khovanskii system of exponential polynomials over `Qbar`
\[
 F_j(Z,X,e^Z,Y)=0\qquad(0\leq j\leq r)
\]
whose exponential Jacobian is nonsingular at
`p=(T,b,1,e^b)`.

Write the ordinary additive and logarithmic multiplicative blocks as
\[
 A_{ji}=\frac{\partial F_j}{\partial X_i}(p),
 \qquad
 B_{ji}=Y_i\frac{\partial F_j}{\partial Y_i}(p),
\]
including `i=0` for `(Z,e^Z)`.  The Khovanskii condition is
\[
                         \det(A+B)\ne0.                 \tag{1}
\]
It expresses transversality to the exponential distribution
`dY_i=Y_i dX_i` and therefore isolatedness of the exponential solution.

The target of Note 2288 is different.  If `g_1,...,g_q` generate the full
algebraic ideal `I(W)`, let
\[
 A_W=\left(\frac{\partial g_j}{\partial X_i}(p)\right)_
 {j,\,1\leq i\leq r},                                  \tag{2}
\]
where the Tate coordinate is held fixed.  We need
\[
                  A_W v=0\quad\text{for some }0\ne v\in\mathbb Q^r. \tag{3}
\]
Condition (3) is a vertical tangent of the algebraic locus.  Condition (1)
says that no nonzero tangent of the exponential graph survives the chosen
square equations.  Neither implies the other.

In the clean LCI presentation the conormal map has an excess **left**
relation
\[
             \lambda^t(A_W+B_W)=0.                     \tag{4}
\]
This is the derived excess line of Note 1366.  The desired vector is a
rational **right** kernel of `A_W`.  Linear algebra provides no map from
(4) to (3): for example
\[
 A=\begin{pmatrix}1&0\\0&1\\1&1\end{pmatrix},\qquad
 B=\begin{pmatrix}0&0\\0&0\\-1&-1\end{pmatrix}
\]
has `rank(A)=2`, while `A+B` has the nonzero left relation `(0,0,1)`.
Thus even a primitive, one-dimensional excess class can coexist with no
vertical tangent at all.

## Consequence

Kirby's theorem makes the remaining set of possible counterexamples
countable and gives each one a nonsingular Khovanskii certificate.  It does
not rationalize a deck direction.  Any successful theta/Hermite
construction must convert the global period equation `e^T=1` into the
right-kernel statement (3); manipulating only the local exponential
Jacobian naturally strengthens (1), which is already known and points in
the wrong direction.

This reconciles the Ax--Schanuel reduction, the isolated-point theorem,
and the singularity package without claiming the missing rational-kernel
step.
