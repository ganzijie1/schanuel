# Note 2256. The product relation has a unit tangent Ferrers packet but no efficiency gain

## 1. A tangent derivation preserving the relation

For

\[
 P(X,Y)=XY-c                                      \tag{1.1}
\]

use the Euler tangent derivation

\[
 \delta=X\partial_X-Y\partial_Y.                  \tag{1.2}
\]

It satisfies

\[
 \delta P=0.                                       \tag{1.3}
\]

At an algebraic truncation point \((x,y)\), with \(x\ne0\), define

\[
 H_j(X)=\left(\frac{X}{x}\right)^j,qquad 0\le j<R.               \tag{1.4}
\]

Then \(H_j(x)=1\) and \(\delta H_j=jH_j\).

## 2. Integral divided Euler rows

Instead of ordinary powers \(\delta^i\), use the integer-valued
operators

\[
 \binom{\delta}{i}
 =\frac{\delta(\delta-1)\cdots(\delta-i+1)}{i!}.  \tag{2.1}
\]

They act integrally on the monomial lattice because

\[
 \binom{\delta}{i}X^aY^b
 =\binom{a-b}{i}X^aY^b.                            \tag{2.2}
\]

Using \(\delta P=0\),

\[
 \binom{\delta}{i}(PH_j)ig|_{(x,y)}
 =P(x,y)\binom ji.                                 \tag{2.3}
\]

The Pascal matrix \((\binom ji)_{0\le i,j<R}\) is upper triangular
with diagonal one.  Therefore

\[
 \boxed{
 \det\left[
 \binom{\delta}{i}(PH_j)(x,y)
 \right]_{0\le i,j<R}=P(x,y)^R.}                  \tag{2.4}
\]

This is an exact growing shifted-Ferrers/Hermite packet with unit sign
and unit internal determinant.

## 3. Application to \(\log2\,\log3\)

Under the hypothetical rational relation

\[
 c=(\log2)(\log3)\in\mathbf Q,                    \tag{3.1}
\]

put \(x=x_N\), \(y=y_M\) as in Note 2255.  Then every entry of (2.4)
is algebraic and

\[
 P(x_N,y_M)=x_Ny_M-c
 =-L_2u_M-L_3t_N+t_Nu_M.                           \tag{3.2}
\]

Taking \(N,M\asymp R\) makes the determinant in (2.4) exponentially
small on the \(R^2\) scale.  Unlike the Cartesian matrix of Note 2255,
the tangent Hermite grade gives arbitrary nonzero width.

The normalization \(X/x_N\) does not need literal division in the final
algebraic matrix: multiply column \(j\) by the appropriate homogeneous
pivot power and share the resulting \(x_N^{\sum j}\) reservoir, exactly
as in Notes 2238 and 2241.

## 4. Exact efficiency audit

Equation (2.4) also reveals the limitation.  Let \(h(P(x_N,y_M))\) be
the logarithmic height of the scalar algebraic approximation and let

\[
 \lambda_{N,M}=-\log|P(x_N,y_M)|.                  \tag{4.1}
\]

The packet has

\[
 -\log|\det|=R\lambda_{N,M},qquad
 h(\det)\le R,h(P(x_N,y_M))+O(R).                 \tag{4.2}
\]

Hence its smallness-to-height ratio is the scalar ratio, up to lower-
order terms.  Choosing \(R\asymp N\asymp M\) changes both quantities
from linear to quadratic but does not improve their leading efficiency.
This is the same tensor-power neutrality as Note 2227, now realized by
an exact unit Ferrers determinant.

So (2.4) solves the nonseparable-rank problem but not the product-formula
problem.  A successful Catalan coupling must make the reference labelled
collision pay a part of the scalar height without falling into the
maximum-branch obstruction of Note 2246, or must obtain a scalar
approximation to \(\log2\,\log3\) with strictly better height efficiency.

## 5. General hypersurfaces

For a general polynomial relation, logarithmic tangent derivations such
as

\[
 \delta_{ij}=P_j\partial_i-P_i\partial_j            \tag{5.1}
\]

also satisfy \(\delta_{ij}P=0\).  However they need not diagonalize on
a large monomial family, and their degrees grow under iteration.  The
product relation is special: its Euler tangent field has degree zero as
an operator on total monomial degree and admits the unit Pascal frame.

This makes \(\log2\,\log3\notin\mathbf Q\) a cleaner intermediate target
than arbitrary ALS, while showing exactly what additional arithmetic
gain it still requires.

## 6. Verification

Run `python tools/check-note2256-unit-tangent-ferrers.py`.

