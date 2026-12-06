# The odd Eisenstein tower is a checkerboard spectral moment problem

## A positive moment representation

Put (\rho=e^{-a}), with (a>0), and, for even (k\ge6),

\[
 S_{k-1}=\sum_{n\ge1,\ n\text{ odd}}\sigma_{k-1}(n)\rho^n.
\]

Rearranging the divisor sum gives

\[
 S_{k-1}
 =\sum_{d\ge1,\ d\text{ odd}}
   \frac{\rho^d}{1-\rho^{2d}}d^{k-1}.
\]

Thus (S_{5+6j}) is a Stieltjes moment sequence for the positive discrete
measure

\[
 \sum_{d\text{ odd}}
 \frac{\rho^d d^5}{1-\rho^{2d}}\,\delta_{d^6}.
\]

Every Hankel determinant of this unscaled sequence is positive and has
the exact Cauchy--Binet expansion

\[
 \det(S_{5+6(i+j)})_{0\le i,j<n}
 =\sum_{d_1<\cdots<d_n}
 \prod_a\frac{\rho^{d_a}d_a^5}{1-\rho^{2d_a}}
 \prod_{a<b}(d_b^6-d_a^6)^2.
\]

This is the spectral-theory form of the all-level rank theorem in Note
393: distinct support points force a nonzero Vandermonde square.

## The dual checkerboard spectrum

For (\Re z>0), the Lipschitz formula is

\[
 \frac1{(k-1)!}\sum_{d\ge1}d^{k-1}e^{-dz}
 =\sum_{\ell\in\mathbf Z}(z+2\pi i\ell)^{-k}.
\]

Subtracting the even (d)-terms and then summing over odd multiples gives
the exact dual expansion

\[
 \boxed{
 \frac{S_{k-1}}{(k-1)!}
 =\frac12
 \sum_{\substack{m\ge1\\m\text{ odd}}}
 \sum_{\ell\in\mathbf Z}
 \left[
 (am+2\pi i\ell)^{-k}
 -(am+\pi i(2\ell+1))^{-k}
 \right].}
\]

Absolute convergence holds for (k\ge6), so the rearrangements are
legitimate.  The identity is independently checked at representative
even weights through 30, both at (a=\pi) and at the target nome parameter, in
`check-odd-eisenstein-spectral-expansion.py`.

There are two nome parameters in the present argument.  The full-rank
proof point (\lambda=-1) has (a=\pi).  The logarithm-product target
(\lambda=-1/2) instead has

\[
 q_b=-0.02531991336\ldots,
 \qquad a_b=-\log|q_b|=3.67616410326\ldots.
\]

Thus its spectrum is rectangular, not the square (a=\pi) lattice.  Its
nearest nontrivial spectral pair is (a_b\mathbin\pm\pi i); on the
weight-six subsequence its modulus ratio is

\[
 \left(\frac{a_b^2}{a_b^2+\pi^2}\right)^3
 =0.1930299975\ldots.
\]

Consequently,
after removing the factorial/Bernoulli normalization, the moment sequence
is a dominant geometric mode plus exponentially smaller modes.  A large
Hankel determinant cancels the repeated dominant modes and can be
nonzero only by selecting distinct spectral points.  This is exactly the
same structural source of smallness as the repeated-Taylor-degree
collision in the pi interpolation proof, but it is intrinsic to the
level-four theta tower.

## Exact finite evidence for the normalized block

Let (N_k) be the primitive odd Eisenstein boundary content used in Notes
378--394, and evaluate the affine theta polynomial at
(\lambda=-1/2).  For

\[
 a_j=G_{6+6j}(-1/2)/N_{6+6j},
\]

the exact rational Hankel determinants have logarithmic absolute values

\[
 -0.134,\ -3.622,\ -7.835,\ -20.106,\ -43.103,\ -80.684,
 -124.954,\ -183.000,\ -255.309,\ -342.226
\]

for sizes one through ten.  Through size six, the unnormalized
determinants instead have
logs

\[
 -0.134,\ 13.726,\ 52.219,\ 118.316,\ 219.111,\ 351.401.
\]

Thus the primitive Bernoulli normalization removes the factorial-scale
archimedean growth and exposes a strongly contracting multiweight block
in the computed range.  This is finite evidence, not an asymptotic
adelic estimate: the normalized determinants have correspondingly large
rational denominators, so the product formula still has to be audited.

## Consequence for the critical wall

The direct sum of adjacent (2\times2) Wronskians fails because each block
retains the full primitive Eisenstein height.  The spectral Hankel block
instead cancels the common dominant modes across all weights before the
height is measured.  It is therefore the natural candidate for retaining
the (m^3\log m) Bernoulli finite-place term identified in Note 401 without
paying an (m^4\log m) archimedean numerator cost.

**SPECTRAL BLOCK TARGET.** Determine the Smith denominator and the
archimedean asymptotic of the normalized checkerboard Hankel determinant
uniformly in its size, then convolve it with the exact (H)-adic quotient
multiplicities ((m-2s+1)^2).  A positive residual of order
(m^3\log m) crosses the quadratic critical wall.  The Cauchy--Binet
formula supplies nonvanishing; the unresolved part is the adelic size.
