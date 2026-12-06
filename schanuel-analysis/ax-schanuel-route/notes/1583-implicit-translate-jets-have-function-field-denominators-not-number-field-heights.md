# Note 1583. Implicit translate jets have function-field denominators, not number-field heights

## 1. Question and verdict

Notes 1580 and 1581 construct the smooth translate hypersurface
\(\Sigma_p\) and show that its finite jets algebraize over
\(\overline{\mathbf Q}(V)\).  This note separates three assertions that
must not be conflated.

1. **Formal effectivity is true.**  After fixing equations, coordinate
   charts, nonzero Jacobian minors, and a graph normalization, every
   order-\(M\) coefficient is an explicit rational function of \(p\).
   Its polynomial degree, coefficient height, factorial denominator, and
   pole order along the selected minors are effectively bounded.
2. **A raw first integral has no intrinsic jet height.**  Multiplication by
   an analytic unit changes every higher jet, even after normalizing its
   differential.
3. **Number-field arithmetic does not follow.**  At the
   \(\overline{\mathbf Q}\)-generic transcendental point \(p\), a
   nonconstant coefficient in \(\overline{\mathbf Q}(V)\) evaluates to a
   transcendental number.  Its algebraic denominator and Weil height are
   undefined.  Function-field pole bounds are not Philippon--Nesterenko
   height bounds.

Thus finite degree/height of \(V\) controls the jet **symbolically over its
function field**, but does not give the arithmetic specialization needed for
a number-field zero estimate.

## 2. Recursive finite-jet ring

Let \(K\) be a number field and let \(V/K\subset G_n\) be smooth of
dimension \(n-1\) at \(p\).  Choose local equations
\(P_1,\ldots,P_{n+1}\) and an \((n+1)\)-square Jacobian minor

\[
                              \Delta(p)\ne0.                     \tag{2.1}
\]

Formal implicit differentiation gives a parametrization \(v(s)\) of \(V\).
At every order \(m\), its unknown homogeneous coefficient occurs linearly
with the same Jacobian matrix.  All other terms are polynomials in
derivatives of the \(P_i\) and lower coefficients of \(v\).  Cramer's rule
therefore gives

\[
 [v]_{\le M}\in
 K[p,\Delta(p)^{-1},1/M!] [[s]]/(s)^{M+1}.                      \tag{2.2}
\]

The exponent of \(\Delta^{-1}\) is recursively effective.  For one implicit
equation the sharp general pattern is already visible in

\[
                         A y+y^2-x=0:
\qquad
 y={x\over A}-{x^2\over A^3}+{2x^3\over A^5}
   -{5x^4\over A^7}+\cdots,                                    \tag{2.3}
\]

whose order-\(m\) coefficient has denominator \(A^{2m-1}\).  In the
multivariate recursion the same partition estimate gives a safe exponent
\(2m-1\) for one implicit inversion; composing the chart with a second
implicit inversion gives an explicit coarse \(O(m^2)\) pole exponent.
Sharpness is irrelevant below: any computable exponent remains a
function-field pole order.

Now expand the translate map.  Its only nonalgebraic input is

\[
                              e^t=\sum_{\alpha\ge0}{t^\alpha\over\alpha!}.
\]

Choose a nonzero \((2n-1)\)-minor \(\Theta(p)\) of its differential and use
those output coordinates as independent variables.  In the resulting
graph gauge the last coordinate has a unique expansion

\[
             w_{2n}=\phi_p(w_1,\ldots,w_{2n-1}),\qquad
             F_p=w_{2n}-\phi_p.                                \tag{2.4}
\]

For every \(M\),

\[
 [F_p]_{\le M}\in
 K[p,\Delta(p)^{-1},\Theta(p)^{-1},1/M!][[w]]/(w)^{M+1}.         \tag{2.5}
\]

If the defining equations have degree at most \(D\) and logarithmic
coefficient height at most \(H\), repeated differentiation, multiplication,
and Cramer's rule give effective bounds

\[
 \deg_p [F_p]_{\le M}\le C_1(n,D,M),\qquad
 h_{\rm coeff}[F_p]_{\le M}\le C_2(n,D,M)(H+1).                 \tag{2.6}
\]

Here height means the height of the numerator and denominator polynomials
as elements of \(K[V]\); (2.6) is not the height of their complex values at
\(p\).

## 3. Gauge no-go before arithmetic

A hypersurface germ determines the principal ideal \((F)\), not a preferred
generator.  If \(U(0)\ne0\), then \(F\) and \(UF\) define the same germ.
Even the normalization \(dF(0)=\ell\) does not fix higher jets: for any
\(c\in\mathbf C\),

\[
                         \widetilde F=(1+c w_1)F                \tag{3.1}
\]

has the same zero germ and the same differential, while its quadratic jet
changes by \(c w_1\ell\).  Hence no statement about “the Taylor height of a
local first integral” is meaningful without a gauge such as (2.4), or an
invariant formulation in the jet of the principal ideal.

This is an unconditional counterexample to any gauge-free uniform bound:
\(c\) can be an arbitrary complex number while \(V,p,\Sigma_p\), and the
normalized first derivative remain fixed.

## 4. A concrete function-field coefficient

The loss from (2.6) to number-field height is visible in an elementary
algebraic family.  In \(G_2\), take the rational curve

\[
 v(a)=(a,a^2,1,1+a).
\]

Use the algebraic exponential leaf through \(v(a)\), and translate by
\(v(a+\sigma)^{-1}\).  With local output coordinates

\[
 x=t_1-\sigma,\quad
 y=t_2-2a\sigma-\sigma^2,\quad
 r=e^{t_1}-1,\quad
 w={(1+a)e^{t_2}\over1+a+\sigma}-1,
\]

one has

\[
 \sigma=\log(1+r)-x,\qquad
 w={ (1+a)\exp(y+2a\sigma+\sigma^2)\over1+a+\sigma}-1.          \tag{4.1}
\]

The coefficient of \(\sigma\) in the normalized graph is

\[
                              2a-{1\over1+a}.                    \tag{4.2}
\]

It has degree two and a single controlled pole at \(a=-1\).  Nevertheless,
at the generic point of the curve its value is transcendental, not an
algebraic number of small height.  Formula (4.2) is exactly what
“arithmetic over \(\overline{\mathbf Q}(V)\)” means.

This example is not claimed to satisfy the standard exponential anchor
\(b=e^a\).  That is the point: algebraic specialization of the jet family
controls translated leaves, while the anchor selects a transcendental
generic point.  Producing an unconditional non-weakly-special example with
all minimal-counterexample hypotheses would itself enter the open Schanuel
problem.

## 5. Conditional algebraic-point height theorem

If \(p\) were algebraic, (2.5)--(2.6) would yield an ordinary estimate.  For
each graph-normalized coefficient \(c_\nu(p)=A_\nu(p)/B_\nu(p)\),

\[
 h(c_\nu(p))
 \le \deg A_\nu\,h(p)+h(A_\nu)
    +\deg B_\nu\,h(p)+h(B_\nu)+O_{n,M,D}(1).                    \tag{5.1}
\]

Together with a bound for \([K(p):\mathbf Q]\), this is of the standard form
needed for Liouville, Philippon, or Nesterenko estimates.  The finite-place
denominators are supported by \(M!\), \(\Delta(p)\), and \(\Theta(p)\).

For the hypothetical minimal point, however,

\[
                       \operatorname {trdeg}_{\mathbf Q}K(p)=n-1>0.
\]

The quantities \(h(p)\), \(h(\Delta(p))\), and \(h(c_\nu(p))\) in the
number-field sense do not exist.  Replacing them by divisor degrees in
\(K(V)\) gives a valid function-field product formula, but no lower bound
for the value at the chosen complex generic embedding.

## 6. Exact remaining arithmetic bridge

A Philippon--Nesterenko route therefore needs an additional descent, not a
sharper implicit-function calculation.  Sufficient new inputs would include
one of:

1. prove that the required normalized jet determinants are constant in
   \(\overline{\mathbf Q}\), rather than merely elements of
   \(\overline{\mathbf Q}(V)\);
2. construct a trace or norm to a number field whose vanishing and analytic
   smallness retain the anchored jet;
3. supply an adelic specialization theorem converting function-field pole
   bounds at the transcendental anchor into number-field inequalities.

Absent such an input, finite degree and height of \(V\) give effective
symbolic jets but not usable arithmetic heights.

The checker tools/check-implicit-translate-jet-height-gap.py verifies the
\(A^{2m-1}\) implicit denominators through order six, the arbitrary
second-jet gauge change, and the nonconstant coefficient (4.2).
