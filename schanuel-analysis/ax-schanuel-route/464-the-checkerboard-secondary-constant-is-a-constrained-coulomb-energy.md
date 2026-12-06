# The checkerboard secondary constant is a constrained Coulomb energy

## Status

`THEOREM` for the resulting upper bound on the rectangular Pluecker norm,
subject to the stated effective-node upper density.  `CONDITIONAL
THEOREM` for equality in the absolute Cauchy--Binet partition function,
assuming zero-density effective collisions and no exponentially small
merged weights.  `BARRIER` for equality in the signed spectral
determinant.

## 1. Effective two-dimensional node density

After algebraically combining the Euler-restored checkerboard expansion,
the effective nodes have the form

\[
 \alpha=\frac{C}{q(am+2\pi i\ell)},
 \qquad
 \alpha=\frac{C}{q(am+\pi i(2\ell+1))},
\]

with positive odd `m`, integral `ell`, and squarefree-supported `q` from
the Moebius expansion.  The two shifted rectangular lattices have total
density `1/(2 pi a)` in the right half-plane.  Inversion gives the
background measure

\[
 d\mu_{\rm bg}(\alpha)
 =\beta|\alpha|^{-4}{\bf1}_{H}\,dA,
 \qquad
 \beta=\frac{|C|^2S_q}{2\pi a},
 \qquad
 S_q=\sum_q\frac{|\mu(q)|}{q^2}.
\]

Therefore

\[
 N(t)=\#\{\text{effective labels}:|\alpha|\ge t\}
 =At^{-2}+O(t^{-1}\log(1/t)),
 \qquad
 A=\frac{|C|^2S_q}{4a}.
\]

For the algebraically reduced Euler-restored formula,

\[
 S_q=\frac{\zeta(2)}{\zeta(4)}=\frac{15}{\pi^2},
 \qquad
 C=2\pi X_b^{-1/2},
\]

so

\[
 A=\frac{15}{a_b|X_b|}.
\]

One must first merge equal effective sixth-power nodes.  An unreduced
two-copy Euler representation artificially enlarges `A`.  Likewise a
spectral scaling `alpha -> s alpha` changes `A` by `s^2` and is not free
in an adelic metric.

## 2. Coulomb-gas scaling

Let the absolute spectral majorant be

\[
 Z_{n,K}=\sum_{|I|=n}
 \prod_{\alpha\in I}|c_\alpha\alpha^K|
 \prod_{\alpha<\beta\in I}|\alpha^6-\beta^6|^2.
\]

Put `alpha=y/sqrt(n)` and `K=kappa n+O(1)`.  The universal powers of `n`
give

\[
 \log Z_{n,K}
 =-\left(3+\frac\kappa2\right)n^2\log n
  +n^2\sup_\nu\mathcal F_\kappa(\nu)+o(n^2),
\]

where

\[
 \mathcal F_\kappa(\nu)
 =\kappa\int\log|y|\,d\nu(y)
 +\iint\log|y^6-z^6|\,d\nu(y)d\nu(z).
\]

The probability measure `nu` is constrained by the scaled background
occupancy measure.  Configuration entropy and the lattice-point boundary
error are `o(n^2)`.

## 3. Explicit equilibrium measure

For fixed radial distribution, the Fourier expansion of the logarithmic
kernel shows that uniformity in `6 theta mod 2 pi` maximizes the angular
energy.  The angular average is

\[
 \operatorname{av}_{\theta,\phi}
 \log|r^6e^{6i\theta}-s^6e^{6i\phi}|
 =6\log\max(r,s).
\]

Both this kernel and the external field are radially increasing.  The
maximizer therefore saturates every available background node outside a
radius `R`, where

\[
 \mu_{\rm bg}(|y|\ge R)=\frac{A}{R^2}=1,
 \qquad R=\sqrt A.
\]

Its radial law is `2R^2 r^{-3}dr`, and

\[
 \int\log r=\log R+\frac12,
 \qquad
 \iint\log\max(r,s)=\log R+\frac34.
\]

Hence

\[
 \boxed{
 \sup\mathcal F_\kappa
 =\frac{\kappa+6}{2}\log A+\frac\kappa2+\frac92.}
\]

In particular, at `kappa=2`,

\[
 C_{\rm arch}^{\rm abs}=4\log A+\frac{11}{2}.
\]

This recovers the `11/2` skeleton in Note 463 and replaces the crude
spectral rearrangement constant by the true density `A`.

## 4. Rectangular Pluecker consequence

The extra Cauchy factor in Note 454 is built from `x=alpha^6`.  In the
equilibrium bulk `alpha` is of order `n^{-1/2}`, so `x` is of order
`n^{-3}`; finitely many outer nodes contribute only `o(n^2)`.  Uniformly
in the rectangular width,

\[
 \limsup_{n\to\infty}
 \frac{\log\|\wedge^nM_{n,M}\|_2
 +(3+\kappa/2)n^2\log n}{n^2}
 \le
 \frac{\kappa+6}{2}\log A+\frac\kappa2+\frac92.
\]

If effective sixth-power collisions have zero density and the merged
weights on a saturated Fermi-sea configuration are only
`exp(o(n))`-small per configuration, the absolute partition function has
a matching lower bound and its asymptotic is exact.  These hypotheses are
not needed for the Pluecker upper bound.

For the actual spectral Pluecker vector this remains only a sharp upper
bound.  Moebius signs, the two checkerboard sheets, and the complex phase
of the squared Vandermonde combine before each column minor is squared.
The Pluecker norm does not remove that cancellation.  Positivity,
orthogonality, or an independent noncancellation theorem would be needed
for equality.

`LIVE ENDPOINT TEST.`  Once the same adelic normalization fixes `A` and
the relative Fitting deficit has a sharp quadratic constant, the
`kappa=2` decision becomes an explicit constant inequality.  Until then,
the sharp spectral upper bound cannot be subtracted from the raw Kummer
constant across different lattices.
