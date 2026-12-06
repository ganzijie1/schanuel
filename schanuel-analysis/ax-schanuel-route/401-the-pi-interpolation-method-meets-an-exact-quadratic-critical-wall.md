# The pi interpolation method meets an exact quadratic critical wall

## What the new pi proof actually contributes

The OpenAI proof that the irrationality exponent of (\pi) is two is not
a one-variable Pade construction.  Its reusable core has four parts:

1. a full weighted simplex of polynomial columns;
2. a separated-weight interpolation theorem proving simultaneous jet
   surjectivity uniformly in the centers;
3. an arithmetic determinant lower bound after clearing rational-center
   denominators and truncated-log least common multiples;
4. an analytic upper bound in which rows translated to exact logarithmic
   periods share Taylor coefficient vectors, so repeated degrees force a
   quadratic collision saving.

The geometric interpolation theorem is particularly relevant here.  Its
proof upgrades a curvewise weighted-contact inequality to jet generation
on a blow-up.  Thus it addresses exactly the warning in Note 399:
dimension counting alone does not prove that the full ordered-word packet
has full jet rank at special centers.

The arithmetic half, however, needs algebraic or rational approximate
centers which can be translated very close to a common exact logarithmic
orbit.  It does not propagate a relation from one transcendental Kummer
point to its period translates.  The isolated-point bridge therefore
remains necessary.

## Why exponent two is a tangent boundary

In the notation of the pi proof, its separated-weight parameters must
satisfy both

\[
 \nu(A-\theta)>1-\theta,
 \qquad A^2<\theta.
\]

For (\nu>2) these inequalities have room.  At (\nu=2), put

\[
 \theta=1-\delta,
 \qquad
 A=1-\frac\delta2-c\delta^2.
\]

Then

\[
 \theta-A^2
 =\left(2c-\frac14\right)\delta^2
   -c\delta^3-c^2\delta^4,
\]

so (A^2<\theta) requires asymptotically (c>1/8).  But the approximation
gap is

\[
 2(A-\theta)-(1-\theta)=-2c\delta^2.
\]

Thus the exponent-two construction is short by strictly more than
(\delta^2/4) at second order.  This is a genuine tangency, not a rough
constant in the estimates.

## The product relation supplies exactly the critical constant

Assume hypothetically that (q=\log2\log3) is rational and put

\[
 H=X_1X_2-q.
\]

The full three-variable simplex from Note 399 has

\[
 N_m=\binom{m+3}{3}
\]

directions and cumulative (H)-order

\[
 E_m=\sum_{s=0}^{\lfloor m/2\rfloor}s(m-2s+1)^2.
\]

Its average normalized relation order is

\[
 \frac{E_m}{mN_m}\longrightarrow\frac18.
\]

At rational-approximation exponent two, the largest possible leading
relation gain is therefore

\[
 2\frac{E_m}{mN_m}\longrightarrow\frac14.
\]

This is exactly the second-order loss above.  More strongly, the finite
levels always approach from the wrong side.  Writing (m=2n) or (2n+1),

\[
 \frac14-\frac{2E_m}{mN_m}
 =
 \begin{cases}
 \dfrac{4n+5}{4(2n+1)(2n+3)},&m=2n,\\[6pt]
 \dfrac{4n+3}{4(2n+1)(2n+3)},&m=2n+1.
 \end{cases}
\]

These identities are checked in `check-pi-simplex-critical-balance.py`.

**CRITICAL-WALL THEOREM.** A single primitive quadratic relation, even
with the complete ordered-word simplex, supplies precisely the leading
constant needed to reach the exponent-two interpolation boundary, but it
never gives the strict inequality required by the determinant argument.

This explains why the method comes much closer to
(\log2\log3\notin\mathbf Q) than the one-chain theta determinant while
still not proving it by itself.

## Why the multilevel theta cofactors matter again

The remaining normalized deficit is of order (1/m).  Before
normalization, it is therefore of order (m^3), whereas the principal
simplex terms are of order (m^4).

Note 391 predicts that the product of the independent odd Bernoulli
denominators through theta level (m) has logarithm (m\log m+O(m)).
After convolution with the quadratic number of ordered-word directions,
this is an (m^3\log m) term.  It is asymptotically large enough to cross
the critical wall, provided it survives primitive lattice saturation and
the Eisenstein numerator heights cancel in the same block determinant.

The direct lattice comparison in the first levels shows why this proviso
is essential: the Eisenstein basis has an enormous covolume relative to
the free (\mathbf Q[Q,F^2])-basis, already involving the large odd
Bernoulli numerator primes.  One cannot count only the von Staudt
denominators.

**REVISED LIVE TARGET.** Build a separated-weight interpolation
determinant on the full ordered-word simplex, but use adjacent-weight
balanced Wronskian blocks as its theta carriers.  Prove an all-weight
formula for the primitive block covolume.  The required outcome is a net
positive (m^3\log m) coefficient after cancellation of the common
Eisenstein heights.  A positive coefficient crosses the exact wall and
forces determinant vanishing, hence a formal exceptional curve and an
Ax--Schanuel contradiction; a nonpositive coefficient rules out this
combined architecture.

## Validation boundary

The pi paper's interpolation and determinant mechanism has been audited
here as a source of transferable structure.  Its theorem concerns
rational approximation to (\pi); it does not state the logarithm-product
claim, finite Kummer-orbit stability, or the balanced theta covolume
identity required above.
