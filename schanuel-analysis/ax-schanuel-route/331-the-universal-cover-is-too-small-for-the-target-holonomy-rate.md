# The universal cover is too small for the target holonomy rate

## Question

Notes 329 and 330 left open whether a better multivalent covering map
could compensate for the nonseparated target singularities in the
Calegari--Dimitrov--Tang holonomy argument.  This can be tested without
guessing a map: the universal cover gives the largest possible derivative
at the base point.

## A superdomain of the actual continuation domain

After crossing the selected smallest cusp, the nearest remaining negative
singularity is

\[
-A=-1.1399202785096336\ldots,
\]

and (y=4) remains a genuine universal singularity.  The actual
continuation domain also omits (4.341961\ldots), (22.800174\ldots),
and infinity.  It is therefore contained in the larger thrice-punctured
sphere

\[
\Omega_A=\mathbb P^1\setminus\{-A,4,\infty\}.
\]

By Schwarz lifting, the derivative at zero of every holomorphic disc map
into the actual domain is at most the derivative of the universal covering
map of (Omega_A) based at zero.

## Exact universal-cover radius

The affine coordinate

\[
m=\frac{y+A}{A+4}
\]

identifies (Omega_A) with
(mathbb P^1\setminus\{0,1,\infty\}), and sends the base point to

\[
m_0=\frac{A}{A+4}=0.22177781302868066\ldots.
\]

Let (K(m)) denote the complete elliptic integral of the first kind.  A
lift of (m_0) to the upper half-plane is

\[
\tau_0=i\frac{K(1-m_0)}{K(m_0)}.
\]

Using

\[
\left|\frac{dm}{d\tau}(\tau_0)\right|
=\frac{4m_0(1-m_0)K(m_0)^2}{\pi}
\]

and the derivative (2\operatorname{Im}\tau_0) of the normalized disc-to-
half-plane map gives the universal-cover radius in the original
(y)-coordinate:

\[
R_{\rm cov}
=(A+4)\frac{8m_0(1-m_0)K(m_0)K(1-m_0)}{\pi}.
\]

Numerically,

\[
R_{\rm cov}=8.342652707925208\ldots,
\qquad
\log R_{\rm cov}=2.1213812362915885\ldots.
\]

For comparison, the best elementary two-slit univalent domain used in
note 329 has radius (3.548445\ldots).  Passing to the universal cover
does improve it, but only by a factor (2.351\ldots).

The script `check-cdt-cover-radius.py` evaluates (K) by the
arithmetic--geometric mean and checks the inequalities below.

## Comparison with the arithmetic rate

For the odd near-diagonal problem, the paper's optimized seventeen-function
denominator rate is

\[
\tau_{\rm CDT}=\frac{1032659}{242760}
=4.2538\ldots.
\]

Already

\[
\log R_{\rm cov}=2.1213\ldots<\tau_{\rm CDT}.
\]

At the target, note 330 proves an additional sharp (4^n) denominator
factor in the (y)-coordinate.  Its logarithmic cost is (log4), so the
corresponding rate is

\[
\tau_{3,2}=\tau_{\rm CDT}+\log4
=5.6401\ldots.
\]

The actual universal-cover radius is no larger than (R_{\rm cov}), since
the actual domain has two additional finite punctures.  Thus the gap is
not an artifact of a poor explicit contour or a nonoptimal Riemann map.

## Consequence

**BARRIER.**  Within the existing CDT function packet and holonomy
inequality, no choice of holomorphic or multivalent covering map can prove
the target.  Even the universal cover of a strictly larger domain has
logarithmic radius less than half the odd-case arithmetic rate, before the
target's parity cost is charged.

This rules out the first option left by notes 329--330.  A viable
continuation must change at least one of:

1. the arithmetic realization of (log3), to remove the even Legendre
   denominator and alter the singularity set;
2. the function packet, to lower its denominator-rate profile while
   retaining enough independent monodromy functions;
3. the holonomy inequality itself, by exploiting special target monodromy
   beyond the general denominator-type bound.

The first option is structurally possible at the level of periods because

\[
\eta_2=\eta_3+\eta_5,
\]

so (log3) is a sum of two odd-parameter Legendre periods.  The next
problem is to determine whether this addition identity can be realized by
one rational holonomic extension, rather than by a direct sum whose two
homogeneous solutions prevent the rational relation from producing a
single unlikely (G)-function.
