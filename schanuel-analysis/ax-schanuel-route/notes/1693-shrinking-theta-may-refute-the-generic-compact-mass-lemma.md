# Note 1693. Shrinking theta may refute the generic compact-mass lemma

## 1. The candidate family is exactly Muttalib--Borodin

Take the coalesced case \(x_m=1\), put \(d\asymp N\), and choose

\[
 \beta_j=\theta_d(j-1),\qquad \theta_d=d^{-1/2}.                 \tag{1.1}
\]

The density in Note 1683 becomes

\[
 \frac1{Z_d}\Delta(\mathbf s)\Delta(\mathbf s^{\theta_d})
 \prod_{i=1}^d(1+s_i)^{-(N+d)}d\mathbf s.                       \tag{1.2}
\]

This is a beta-prime Muttalib--Borodin ensemble.  It satisfies the
abstract assumptions used in Note 1685:

\[
 0=\beta_1<\cdots<\beta_d<\sqrt d,qquad
 \min(\beta_{j+1}-\beta_j)=d^{-1/2}.                            \tag{1.3}
\]

Therefore a counterexample in this family would disprove compact mass
(4.1) as a theorem based only on a frequency window and polynomial gap.

It would not automatically disprove the narrower arithmetic target.
The actual economical frequencies are selected from a two-dimensional
set \(\{i+j\alpha:0\leq i,j<r\}\), \(r\asymp\sqrt d\).  The exact
progression (1.1) need not be such a set when \(\alpha\) is the fixed
irrational logarithmic ratio required by the construction.  This
distinction must not be suppressed.

## 2. Exact finite-size formulation

For \(Q=N+d\), Andreief gives the full moment matrix

\[
 M_{ij}=B(i+\beta_j,\,Q-i-\beta_j),\qquad 1\leq i,j\leq d.       \tag{2.1}
\]

For a hard-edge gap \((0,\varepsilon)\), set
\(z=(1+\varepsilon)^{-1}\).  The truncated entries are exactly

\[
 M^{(\varepsilon)}_{ij}
 =B_z(Q-i-\beta_j,\,i+\beta_j),                                 \tag{2.2}
\]

where \(B_z\) is the lower incomplete beta function.  Hence

\[
 \boxed{\quad
 \Pr\{s_{\min}\geq\varepsilon\}
 =\frac{\det M^{(\varepsilon)}}{\det M}.
 \quad}                                                         \tag{2.3}
\]

Thus the proposed counterexample is a concrete, finite determinant
question; no limiting point process is needed to state it.

## 3. What fixed-theta hard-edge theory predicts, and what it does not prove

For every fixed \(\theta>0\), the known Muttalib--Borodin hard-edge
limit has microscopic scale of order

\[
 d^{-(1+1/\theta)},                                             \tag{3.1}
\]

up to a \(\theta\)- and potential-dependent constant.  Its limiting
large-gap logarithm has leading form

\[
 -a(\theta)s^{2\rho},\qquad \rho=\frac{\theta}{1+\theta}.       \tag{3.2}
\]

Formally inserting \(\theta_d=d^{-1/2}\) and a fixed polynomial
threshold \(\varepsilon=d^{-K}\) makes the rescaled gap parameter
enormous.  Using the small-\(\theta\) formal behaviour
\(a(\theta)\asymp\theta\), (3.2) suggests a logarithmic gap cost of
order \(-d^{3/2+o(1)}\), much smaller than \(-C d\log d\).

This is a serious warning, but it is **not a proof**.  The cited hard-edge
limit first takes \(d\to\infty\) with \(\theta\) fixed, and the large-gap
formula then takes \(s\to\infty\), again with \(\theta\) fixed.  To use
it here one needs estimates uniform in the joint regime

\[
 \theta= d^{-1/2}\to0,qquad
 s=s_d\to\infty.                                                \tag{3.3}
\]

Neither the fixed-parameter universality statement nor the limiting
Fredholm large-gap expansion supplies such uniform errors.  The hard
edge scaling constant itself may have singular \(\theta\)-dependence.
Consequently the order of limits cannot be exchanged on the basis of
the published fixed-\(\theta\) theorems.

## 4. An unconditional but insufficient finite-size bound

There is one useful exact comparison.  In the numerator of (2.3), put

\[
 s_i=\varepsilon+(1+\varepsilon)t_i.
\]

For \(0<\theta\leq1\), concavity gives

\[
 (\varepsilon+(1+\varepsilon)v)^\theta
 -(\varepsilon+(1+\varepsilon)u)^\theta
 \leq(1+\varepsilon)^\theta(v^\theta-u^\theta).                \tag{4.1}
\]

After multiplying every Vandermonde, Jacobian, and weight factor,

\[
 \Pr\{s_{\min}\geq\varepsilon\}
 \leq(1+\varepsilon)^{E_d},                                    \tag{4.2}
\]

where

\[
 E_d=d+\frac{1+\theta}{2}d(d-1)-Qd<0.                           \tag{4.3}
\]

For \(N\asymp d\), this only yields
\(\log P\leq-cd^2\varepsilon\).  At
\(\varepsilon=d^{-K}\) it is decisive only for small \(K\), and says
nothing at the large fixed \(K\) permitted by Note 1683.  It therefore
does not prove the proposed counterexample.

## 5. Numerical evidence and its limit

`tools/check-shrinking-theta-compact-mass.py` evaluates (2.3) at high
precision for small finite sizes and verifies (4.2).  These determinants
become severely ill-conditioned as \(d\) grows and \(\theta_d\) shrinks.
Finite calculations can expose a wrong formula or suggest a scale, but
they cannot establish the joint asymptotic (3.3).

The current rigorous verdict is therefore:

1. compact mass (4.1) is **not established** under the broad window and
   gap hypotheses;
2. the shrinking-\(\theta\) family is a plausible counterexample to that
   broad lemma, supported by fixed-parameter theory only heuristically;
3. no rigorous contradiction has yet been derived, because a
   \(\theta\)-uniform finite-size hard-edge estimate is missing;
4. the proof route must henceforth target the actual two-dimensional
   economical frequency set, or prove an additional anti-collapse
   property excluding Muttalib--Borodin progressions with
   \(\theta_d\to0\).

Accordingly Note 1683's compact-mass box should be read as an open—and
possibly false in its stated generality—auxiliary assertion, not as a
routine tightness lemma.

## 6. References relevant to the order-of-limits issue

- Claeys--Girotti--Stivigny, *Large gap asymptotics at the hard edge for
  product random matrices and Muttalib--Borodin ensembles*,
  arXiv:1612.01916.
- Charlier--Lenells--Mauersberger, *Higher order large gap asymptotics at
  the hard edge for Muttalib--Borodin ensembles*, arXiv:1906.12130.
- Wang, *Hard edge universality of Muttalib--Borodin ensembles with real
  parameter theta*, arXiv:2312.14840.

All three results concern fixed positive \(\theta\) in the large-size or
large-gap limit; none, as stated, proves the triangular regime (3.3).
