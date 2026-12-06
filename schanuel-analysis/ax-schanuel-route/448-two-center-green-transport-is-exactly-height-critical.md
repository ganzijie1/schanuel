# Two-center Green transport is exactly height-critical

## Status

`THEOREM` for two algebraic centers on \(\mathbf P^1\) and for complete
jet transport.  `BARRIER` for deriving a selected-sheet Liouville lower
bound from capacity theory alone.

## 1. Exact adelic distance identity

Let \(F\) be a number field and let
\(\alpha=[a_0:a_1]\), \(\beta=[b_0:b_1]\) be distinct points of
\(\mathbf P^1(F)\).  At every place use the standard chordal distance

\[
 \delta_v(\alpha,\beta)
 =\frac{|a_0b_1-a_1b_0|_v}{\|a\|_v\|b\|_v},
\]

with max norms at finite places and Euclidean norms at infinite places.
The product formula applied to \(a_0b_1-a_1b_0\) gives the exact identity

\[
 \sum_v n_v\log\delta_v(\alpha,\beta)
 =-[F:\mathbb Q]\bigl(h_2(\alpha)+h_2(\beta)\bigr).
\]

In particular, at a selected complex place \(v_0\),

\[
 -\frac{n_{v_0}}{[F:\mathbb Q]}
 \log\delta_{v_0}(\alpha,\beta)
 \le h_2(\alpha)+h_2(\beta).
\]

An order-\(M\) contact simply multiplies both sides by \(M\).  It cannot
create a strict asymptotic slope.

## 2. Complete jet transport is unimodular

The Newton bases at algebraic centers \(z,w\) satisfy

\[
 (T-z)^j=\sum_{r=0}^j
 \binom jr(w-z)^{j-r}(T-w)^r.
\]

This change of basis is unitriangular, also in divided/Hasse form, and
has determinant one.  Complete jet transport therefore creates no
determinant slope.  Restricting to sections vanishing to order \(M\) at
\(z\) exposes a factor \((w-z)^M\), but the preceding Green-height
identity pays for that factor exactly.

For the arithmetic germ of Note 444, write along an algebraic parameter

\[
 \phi_z(u)=b_2u^2+b_3u^3+\cdots,\qquad b_2\ne0.
\]

At an algebraic second center the first small term
\(b_2u(w)^2\), and all its powers, incur precisely the corresponding
height of \(u(w)\) and \(b_2\).  The quadratic collision does not alter
the critical balance.

## 3. Why the transcendental center is a different problem

If the second center is the selected circuit point and
\(\theta=t(p)\) is transcendental, then \(P(\theta)\) has no automatic
number-field adelic lattice.  Arakelov degree and the product formula are
not defined for that fiber.  Green and Bernstein--Walsh estimates provide
analytic upper bounds, not a nonzero-value lower bound.

No uniform estimate of the form

\[
 -\log|P(\theta)|\le C\bigl(\deg P+h(P)\bigr)
\]

follows from transcendence alone: already for a Liouville number,
linear polynomials \(qT-a\) violate every fixed such bound.  The minimal
circuit geometry currently gives no independent exclusion of Liouville
behavior for its cofactor coordinate.

The same obstruction persists on a general algebraic curve after pushing
forward by a nonconstant rational function.  Arakelov Green functions
repackage the finite intersections and height; they do not remove them.

## 4. Two remaining forms of a possible theorem

`TARGET.` A genuine two-center result must add one of the following
inputs:

1. a circuit-specific transcendence measure for the restricted mixed
   section family evaluated at \(t(p)\); or
2. orbit-matched algebraic approximations whose conjugate sheets all
   retain enough collision energy to overcome their total height.

A single algebraic approximation on the selected sheet is exactly
height-critical.  This rules out ordinary capacity transport as the
missing strict inequality and focuses the route on either a structured
transcendence measure or a simultaneous norm construction.

