# Positive moments do not remove the signed spectral problem

> **Update (Note 436).**  This barrier remains valid for determinant sign,
> exact nonvanishing, and lower bounds.  It is not a barrier to the one-sided
> upper bound needed for interpolation: taking absolute values in the signed
> Cauchy--Binet expansion gives that bound directly.

## 1. The restored normalized sequence

Up to a nonzero geometric factor depending exponentially on the weight,
Notes 402--403 give

\[
 c_k=
 (2^k-1)\frac{G_k(-1/2)}{N_k}
 \asymp
 \frac{S_{k-1}}{\Gamma(k)\zeta(k)},                     \tag{1.1}
\]

where

\[
 S_{k-1}
 =\sum_{\substack{d\ge1\\d\ {\rm odd}}}
 \frac{\rho^d}{1-\rho^{2d}}d^{k-1}
\]

is a strictly positive Stieltjes moment.

It is tempting to combine positivity of \(S\) with sign regularity of a
reciprocal-gamma kernel and thereby avoid the signed checkerboard spectrum.
The following order-two calculation rules out such a general argument.

## 2. Exact order-two criterion

Let \(m_0,m_1,m_2\) be three consecutive moments on an arithmetic weight
progression of step \(c>0\), and put

\[
 a_j=\frac{m_j}{\Gamma(K+cj)}.
\]

Then

\[
 \det
 \begin{pmatrix}
 a_0&a_1\\a_1&a_2
 \end{pmatrix}
 =
 \frac{m_1^2}{\Gamma(K+c)^2}
 \left(
 \frac{R}{Q}-1
 \right),                                               \tag{2.1}
\]

where

\[
 R=\frac{m_0m_2}{m_1^2}\ge1,\qquad
 Q=\frac{\Gamma(K)\Gamma(K+2c)}{\Gamma(K+c)^2}>1.       \tag{2.2}
\]

The inequalities are the log-convexity of moment sequences and of the gamma
function.  They do not compare \(R\) with \(Q\).

A one-atom positive measure has \(R=1<Q\), hence a negative determinant.
For a two-atom measure, separating the atoms and adjusting their masses makes
\(R\) arbitrarily large, hence gives a positive determinant.  Therefore:

### BARRIER 2.1

Hadamard multiplication of a positive Stieltjes Hankel matrix by the
reciprocal-gamma Hankel kernel has no universal sign-regularity, already at
order two.

Including the factor \(1/\zeta(K+cj)\) does not repair the abstract argument.
It merely replaces \(Q\) by the corresponding log-convex ratio for
\(\Gamma(k)\zeta(k)\).

## 3. Consequence for the shifted checkerboard block

Nonvanishing of the unnormalized positive moment determinant proves only that
the raw Eisenstein columns are independent.  It does not give a lower bound,
or even a fixed sign, for the primitive restored determinant \(H_{n,K}\) of
Note 427.

Any proof of the shifted spectral estimate must use additional structure of
the specific odd-divisor measure, for example:

1. a quantitative saddle-point analysis of
   \(S_{k-1}/(\Gamma(k)\zeta(k))\);
2. a grouped conjugate-pair expansion of the rectangular checkerboard
   spectrum with a dominant nonzero minor; or
3. a special-function recurrence whose Jacobi or transfer matrix has
   controlled pivots.

General total positivity of \(S\), reciprocal-gamma sign regularity, and the
Karlin composition formula are insufficient on their own.

## 4. Revised spectral target

For the moving start \(K=2n+O(1)\), prove

\[
 \log|H_{n,K}|
 =
 -\gamma n^2\log n+O(n^2)                              \tag{4.1}
\]

with an explicit \(\gamma>0\), together with a nonzero leading constant
uniform in \(n\).  The heuristic checkerboard ordering of Note 424 predicts
\(\gamma=3+\kappa/2\) when \(K=\kappa n+O(1)\), but Barrier 2.1 shows that
the coefficient cannot be inferred from moment positivity alone.

This target is on exactly the same primitive determinant line as the
finite-place inequality (4.2) of Note 427.
