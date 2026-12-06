# A possible replacement for the fixed-number-field norm gate

The obstruction in Note 1166 does not force a return to zero-dimensional
fibres.  Finite inverse-branch jets are algebraic over the defect field, so
one can formulate a function-field version of the determinant step.

## 1. Finite jets lie in the defect field

Let (P(X,Y)) be algebraic and put
\(Φ(X)=P(X,\exp X)).  At a simple zero (c), the coefficients of the
formal inverse branch are obtained recursively from

\[
 D\Phi(c)^{-1},\quad D^2\Phi(c),\quad\ldots.
\]

Every derivative of (Φ) is a polynomial in (c) and (ε=exp(c)), and
the inverse Jacobian only introduces division by
\(\det D\Phi(c)\).  Hence each finite jet coefficient belongs to

\[
 F=\overline{\mathbf Q}(c,\exp c),
\]

provided the zero is simple.  Therefore every finite Hermite/Ferrers
determinant Δ_T constructed from such jets is an element of (F^*), not an
arbitrary analytic constant.

## 2. Function-field product formula candidate

Choose a normal projective model (W') of (F).  For every prime divisor
ω of (W'), the order ν_ω(Δ_T) is defined and the geometric product
formula gives

\[
 \sum_\omega \deg(\omega)\,\nu_\omega(\Delta_T)=0.
\]

Thus a nonzero stable-boundary coefficient can be controlled by its divisor:
positive order at the chosen boundary must be balanced by poles elsewhere.  The
local Ferrers calculation can, in principle, provide the positive order; a
uniform pole/height estimate would provide the opposite side.

## 3. The missing analytic-to-geometric inequality

The complex value obtained from the actual embedding
\(F\hookrightarrow\mathbf C\), (c\mapsto c,\exp(c)\mapsto e^c), is not itself a
prime-divisor valuation.  To use the product formula one needs an adelic
specialization inequality of the form

\[
 -\log|\Delta_T(c,e^c)|
 \leq \sum_{\omega\ne\omega_0} A_{T,\omega}
       -\deg(\omega_0)\nu_{\omega_0}(\Delta_T),
\]

with the total pole contribution (\sum A_{T,\omega}) sublinear in the
stable-boundary order.  This is the function-field analogue of the conjugate
product saving in Note 1152.

Ax--Schanuel supplies the dimension inequality that identifies (W), but it
does not supply this adelic height estimate.  Establishing such an estimate
would be a genuine new arithmetic theorem and would close the current bridge.

## 4. Concrete next lemma

The next tractable target is therefore:

> **Adelic Ferrers estimate.** For the corrected packet determinant Δ_T on a
> normal defect model (W'), compare its stable-boundary order with the total
> pole divisor and prove a strict asymptotic gap after the prescribed
> denominator normalization.

The weaker-looking (o(T^2)) pole bound is generally false.  For the scalar
quadratic inverse model

\[
 z=a x+b x^2,
\]

the coefficient of (z^n) in the inverse branch has denominator containing
(a^{2n-1}).  The product of the first (T) such coefficients therefore has
Jacobian pole order
\(\sum_{n\le T}(2n-1)=T^2\).  Any genuine adelic argument must exploit a
strict gap created by the corrected Ferrers combination (or by an additional
arithmetic normalization); it cannot assume that the raw inverse-jet poles
are subquadratic.

This target keeps the Ax--Schanuel/exceptional-intersection route intact,
removes the invalid fixed-number-field assumption at positive defect
dimension, and reduces the arithmetic step to a divisor/height computation.
