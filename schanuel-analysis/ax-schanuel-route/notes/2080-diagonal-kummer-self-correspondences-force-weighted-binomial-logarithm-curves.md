# Note 2080. Diagonal Kummer self-correspondences force weighted-binomial logarithm curves

## 1. Exponential-compatible diagonal dynamics

Let \(B=Z(F)\subset\mathbf A^2_{\overline{\mathbf Q}}\) be an irreducible
curve containing a hypothetical algebraic-logarithm point
\[
 a=(a_1,a_2),\qquad e^{a_i}=\beta_i\in\overline{\mathbf Q}^{\,*}.
\]
Fix integers \(r,s\ge2\).  The map
\[
 \Phi_{r,s}(x_1,x_2;y_1,y_2)
 =(rx_1,sx_2;y_1^r,y_2^s)                            \tag{1.1}
\]
is algebraic and preserves the exponential graph exactly.

Suppose the additive curve is invariant:
\[
 (x_1,x_2)\longmapsto(rx_1,sx_2)
 \quad\text{maps }B\text{ dominantly to }B.           \tag{1.2}
\]
Then every iterate
\[
 (r^ma_1,s^ma_2;\beta_1^{r^m},\beta_2^{s^m})         \tag{1.3}
\]
is a genuine algebraic-logarithm point over \(B\).  This is the simplest
marked correspondence which both respects the exponential incidence and
produces infinitely many returns.

## 2. Eigenpolynomial reduction

Since the linear map in (1.2) is an automorphism of the affine plane and
\(B\) is irreducible, its prime principal ideal is preserved.  Hence
\[
 F(rX,sY)=cF(X,Y)                                     \tag{2.1}
\]
for some \(c\in\overline{\mathbf Q}^{\,*}\), after rescaling \(F\).

Writing
\[
 F=\sum_{(i,j)\in S}c_{ij}X^iY^j,
\]
equation (2.1) says
\[
 r^is^j=c\qquad((i,j)\in S).                          \tag{2.2}
\]
Thus the support lies in one weight fibre.

If \(r\) and \(s\) are multiplicatively independent, (2.2) has at most
one solution \((i,j)\).  Then \(F\) is a monomial, and its irreducible zero
set is a coordinate axis.  This cannot contain a rationally independent
logarithm pair.

Suppose instead that
\[
 r^P=s^Q,\qquad \gcd(P,Q)=1.                          \tag{2.3}
\]
Then (2.2) is equivalent to
\[
 Qi+Pj=N                                             \tag{2.4}
\]
for one integer \(N\).  After removing a monomial factor, \(F\) is a
binary homogeneous polynomial in \(X^P\) and \(Y^Q\).  Over
\(\overline{\mathbf Q}\) it factors into binomials.  Irreducibility and
\(\gcd(P,Q)=1\) therefore give
\[
 \boxed{F=X^P-\gamma Y^Q}                             \tag{2.5}
\]
up to interchanging the variables and multiplying by a scalar.  Coordinate
axes are the only other irreducible possibilities.

Conversely, (2.5) is invariant precisely when (2.3) holds:
\[
 (rX)^P-\gamma(sY)^Q=r^P(X^P-\gamma Y^Q).             \tag{2.6}
\]

## 3. Arithmetic meaning at the selected point

The invariant-curve equation becomes
\[
 a_1^P=\gamma a_2^Q.                                  \tag{3.1}
\]
When \(P=Q=1\), this is an algebraic-coefficient linear relation among
logarithms of algebraic numbers and is excluded by Baker.

Every remaining case is a power-logarithm problem.  If \(Q=1\), for example,
\[
 a_2=\gamma^{-1}a_1^P,\qquad
 \beta_2=\exp(\gamma^{-1}(\log\beta_1)^P).             \tag{3.2}
\]
For \(P=2\) this already contains the \(e^{\pi^2}\)-type boundary isolated
in Note 2017.  Thus the existence of infinitely many Kummer-compatible
returns does not make the weighted-binomial base case elementary; it
classifies it as exactly the nonlinear power-logarithm obstruction.

## 4. Why the orbit closure loses the isolated defect

Let \(\mathcal O\) be the orbit (1.3) and let
\[
 W=\overline{\mathcal O}^{\,\mathrm{Zar}}
 \subset B\times\mathbf G_m^2.                        \tag{4.1}
\]
The additive projection is dense in \(B\) unless the orbit is finite, which
it is not.  If \(\beta_1,\beta_2\) are multiplicatively independent and no
extra relation is preserved by the unequal powers, the toric projection is
dense in \(\mathbf G_m^2\); in the generic case
\[
 W=B\times\mathbf G_m^2,\qquad \dim W=3.              \tag{4.2}
\]
Its intersection with the exponential graph contains the whole analytic
graph over \(B\):
\[
 \{(x,e^x):x\in B\},
\]
of dimension one.  Ax--Schanuel gives exactly
\[
 \dim W=3=\dim B+2.                                   \tag{4.3}
\]
There is no excess.

This explains the anchor loss.  The original minimal locus
\[
 B\times\{\beta\}
\]
has dimension one and meets the graph only at the selected isolated point.
Closing the Kummer orbit replaces the fixed algebraic torus anchor by its
two-dimensional toric orbit closure, adding exactly the dimensions needed
to restore the Ax--Schanuel equality.

If the toric orbit closure is proper, it supplies an additional
multiplicative relation and must be handled by the lower-rank/toric branch.
It does not give a generic improvement to the full-torus case.

## 5. Consequence for marked exceptional correspondences

Diagonal Kummer self-correspondences have now been exhausted:

* multiplicatively independent scales force a coordinate axis;
* dependent scales force a weighted binomial;
* the linear binomial is excluded by Baker;
* nonlinear binomials contain the power-logarithm problem;
* taking the full orbit closure releases the torus anchor and reaches
  Ax--Schanuel equality.

Therefore a correspondence capable of saving one boundary principal part
in Note 2078 must do more than preserve the additive relation curve.  It
must preserve or compare the fixed torus anchor without allowing its orbit
closure to acquire the compensating toric dimensions.

