# Frobenius proves consecutive rank but leaves a sparse elliptic Schur factor

## Status

`THEOREM` for the consecutive Kronecker determinant and its confluent
limit.  `REDUCTION` of the step-six determinant to an elliptic Schur/Kiepert
factor.  `BARRIER` to using the ordinary Frobenius product as a proof of the
sparse determinant in Note 480.

## 1. The consecutive determinant really is a product

Let

\[
 K(z,w)=\frac{\theta'(0)\theta(z+w)}{\theta(z)\theta(w)}
       =z^{-1}+\sum_{m\geq 0}\frac{(-1)^m}{m!}E_{m+1}(w)z^m .       \tag{1.1}
\]

The Frobenius elliptic Cauchy identity has the form

\[
 \det(K(x_i,w_j))=
 \frac{\theta(\sum_i x_i+\sum_jw_j)}{\theta(\sum_i x_i)\theta(\sum_jw_j)}
 \frac{\prod_{i<i'}\theta(x_i-x_{i'})
       \prod_{j<j'}\theta(w_j-w_{j'})}
      {\prod_{i,j}\theta(x_i+w_j)},                                \tag{1.2}
\]

up to the conventional common theta normalizations.  Taking a
divided-power confluent limit in the `x_i` proves a product formula for the
determinant of *consecutive* coefficients

\[
 \det(E_{K+i}(w_j))_{0\leq i,j<n}.                                  \tag{1.3}
\]

Its only extra global zero condition is the Abel-sum theta factor appearing
in (1.2), besides collisions and poles.  Thus the Kronecker section supplies
a rigorous full-rank reservoir for consecutive jets whenever these explicit
factors do not vanish.

## 2. Exact six-ray extraction

Let `zeta` be a primitive sixth root of unity and define

\[
 K_r(t,w)=\frac1{6}\sum_{a=0}^{5}\zeta^{-ar}K(\zeta^a t,w).          \tag{2.1}
\]

The root-of-unity filter is exact: its Taylor expansion contains precisely
the coefficients whose exponent is congruent to `r` modulo six.  A
confluent determinant of the filtered kernels, divided by the appropriate
factorials and by

\[
 \Delta(t_1^6,\ldots,t_n^6),                                       \tag{2.2}
\]

has leading coefficient proportional to

\[
 D_{K,6,n}(w_1,\ldots,w_n)
   =\det(E_{K+6i}(w_j))_{0\leq i,j<n}.                              \tag{2.3}
\]

This is an identity, but it is not a Frobenius product evaluation of (2.3).
After (2.1), the first argument of each summand in a determinant varies by a
different sixth root in each row.  Multilinear expansion produces many
Frobenius products with different Abel-sum factors; no common nonzero factor
can be pulled out.

At the target Legendre parameter `lambda=-1/2`,

\[
 j=\frac{21952}{9},                                                  \tag{2.4}
\]

so the curve has no order-six complex multiplication symmetry that could
identify these six rotated kernels.  The six-ray filter is therefore a
coefficient projector, not an automorphism of the target elliptic curve.

## 3. The exact residual factor

For fixed `K`, the quotient of (2.3) by the ordinary prime-form
Vandermonde factors is a symmetric elliptic interpolation function.  It is
the elliptic analogue of the Schur factor in a sparse generalized
Vandermonde determinant; equivalently it is a Kiepert-type factor obtained
from sparse derivatives of the sigma/Kronecker function.  Denote it by

\[
 S^{\mathrm{ell}}_{K,6,n}(w_1,\ldots,w_n).                          \tag{3.1}
\]

Then the all-order rank gate in Note 480 is exactly

\[
 S^{\mathrm{ell}}_{K,6,n}(W_Q^+\sqcup W_Q^-)\neq0,                 \tag{3.2}
\]

for the two primitive parity torsion packets.  Already the two-row sparse
determinant contains an additional nonconstant polynomial zero factor.
Consequently, distinct torsion points and a nonzero Abel sum do not prove
(3.2).  The nonzero computations at `Q=3,5` are evidence about this exact
factor, not a substitute for a uniform theorem.

## 4. Division-algebra formulation

For even weight at least four, an Eisenstein--Kronecker coefficient is,
after explicit period and factorial factors, a polynomial in the affine
coordinates of the elliptic point and in `g_2,g_3`; equivalently it is a
derivative polynomial of the Weierstrass function.  If `P_k` denotes the
corresponding normalized polynomial, (2.3) becomes

\[
 \det(P_{K+6i}(x(w_j)))_{0\leq i,j<n}.                              \tag{4.1}
\]

For torsion points this can be tested in the finite etale part of the
`2Q`-division algebra.  Uniform rank is equivalent to linear independence
of the residue classes

\[
 P_K, P_{K+6},\ldots,P_{K+6(n-1)}                                  \tag{4.2}
\]

after restriction to the chosen primitive parity idempotent.  Thus a
resultant, norm, or a suitable maximal minor in the division algebra is the
correct finite algebraic target.  A leading-degree argument alone is
insufficient: reduction by the division polynomial is exactly where the
elliptic Schur factor can vanish.

## 5. Arithmetic and Ax bookkeeping

The Frobenius product certifies rank but does not itself create a finite
Smith surplus.  Its collision products are the source and target Pluecker
discriminants; after saturation they cancel from the determinant-line
ledger.  Ordinary derivatives also introduce
`prod_x prod_(r<m_x) r!`; Hasse/divided jets are required to avoid charging
this artificial factorial index.

The primitive residue basis remains preferable to a torsion Fourier basis.
It is an integral permutation lattice; Fourier comparison has nonunit Smith
factors at primes dividing `Q`.  Discarding the finitely many primes dividing
`2Q` is lower order in the current `n^2 log n` ledger, but it does not prove
the good-prime Fitting estimate.

Finally, the Kronecker block depends on the algebraic cofactor/Legendre
parameter and the torsion labels, not on the selected logarithmic residual
`h=log y-x`.  It is therefore still an external rank reservoir.  Even a
proof of (3.2) leaves two independent gates:

1. a good-prime relative Fitting bound retaining the double Kummer leading
   coefficient; and
2. a nonseparable coupling of this reservoir to the selected residual
   determinant line.

## 6. Next exact target

Compute the recurrence for `P_k` on the curve with `lambda=-1/2`, reduce the
step-six family (4.2) in the primitive `2Q`-division algebra, and exhibit a
maximal minor whose norm is nonzero for an infinite admissible sequence of
`Q`.  This would settle the spectral rank gate only.  Its integral norm and
its coupling to the logarithmic cofactor line must then be audited
separately.

