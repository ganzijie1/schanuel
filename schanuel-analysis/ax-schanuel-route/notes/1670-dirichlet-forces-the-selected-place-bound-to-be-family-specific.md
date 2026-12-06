# Note 1670. Dirichlet forces the selected-place bound to be family-specific

## 1. An elementary obstruction to a uniform bound

Let \(\xi\in\mathbf R\) be transcendental and let \(q,H\geq 1\).  Put

\[
 L_q(\xi)=\sum_{j=0}^q |\xi|^j.
\]

Consider the \((H+1)^{q+1}\) real numbers

\[
 u_{\mathbf a}=\sum_{j=0}^q a_j\xi^j,
 \qquad 0\leq a_j\leq H.
\]

They lie in an interval of length \(HL_q(\xi)\).  Two consecutive ordered
values therefore differ by at most

\[
 \frac{HL_q(\xi)}{(H+1)^{q+1}-1}.
\]

Their difference is \(P(\xi)\) for a nonzero
\(P\in\mathbf Z[X]\), with \(\deg P\leq q\) and coefficient height at most
\(H\).  Transcendence of \(\xi\) ensures that this difference is not zero.
Consequently

\[
 0<|P(\xi)|
 \leq \frac{HL_q(\xi)}{(H+1)^{q+1}-1}
 \leq 2L_q(\xi)H^{-q}                              \tag{1.1}
\]

for \(H\geq1\) (enlarging the harmless constant in the smallest cases).
Since

\[
 \log L_q(\xi)=O_\xi(q+\log(q+2)),
\]

(1.1) gives examples satisfying

\[
 -\log|P(\xi)|
 \geq q\log H-O_\xi(q+\log(q+2)).                 \tag{1.2}
\]

This is a construction, not merely a metric heuristic.

## 2. The forbidden quantifier

There cannot be a constant \(C_\xi\), independent of \(q,H,P\), such that
every nonzero integer polynomial of degree at most \(q\) and logarithmic
height at most \(B=\log H\) satisfies

\[
 -\log|P(\xi)|
 \leq C_\xi\bigl(B+q^2\log(q+2)\bigr).            \tag{2.1}
\]

Indeed, choose \(q>2C_\xi\) and then let \(B\) dominate
\(q^2\log(q+2)\).  Inequality (1.2) contradicts (2.1).  The same objection
applies to a statement for all bivariate polynomials evaluated at
\((\lambda,\theta)\), because the subfamily \(P(X,Y)=P(X)\) is already
present.

Thus the phrase "selected-generic-place bound" in Note 1666 must not be read
as a bound for arbitrary polynomials.  Such a theorem is false at the desired
scale.

## 3. The only viable statement for the orbit argument

The estimate sought in Notes 1663--1666 can only have the following
family-specific form.  For the actual primitive numerators \(G_s\) produced
by the orbit Hermite construction, prove

\[
 -\log|G_s(\lambda,\theta)|
 \leq C_0\bigl(B_s+q_s^2\log(q_s+2)\bigr)+O_S(s), \tag{3.1}
\]

where \(C_0\) is independent of the interpolation parameters.  The special
input must be visible in the proof: sign-coherent divided differences,
total positivity after a justified primitive cancellation, or an equally
strong recurrence satisfied by this particular sequence.

Taking a resultant with the fixed algebraic-dependence curve and then
applying a general transcendence measure for \(\log b\) cannot establish
(3.1).  It forgets the Hermite family and returns to a general polynomial
estimate; classical measures also pay extra degree factors.  Conversely,
Note 1665 shows that an individual first divided-difference residual does
retain enough special structure.  The remaining question is exactly whether
that structure survives the first mixed cancellation determinant.

This quantifier correction does not disprove the orbit strategy.  It removes
an impossible generic intermediate theorem and narrows the target to the
specific auxiliary sequence actually used in the contradiction.

`tools/check-dirichlet-selected-place-quantifier.py` checks the pigeonhole
counting inequality and the parameter comparison used above.
