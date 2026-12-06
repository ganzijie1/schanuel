# Exact target nonvanishing is now the only spectral gate

## 1. The candidate determinant

Keep the primitive Euler-restored determinant of Note 436,

\[
 \mathscr H_{n,K}(\lambda)=
 \det\left(
 \frac{(2^{k_{i+j}}-1)\widetilde G_{k_{i+j}}(\lambda)}
 {N_{k_{i+j}}}
 \right)_{0\le i,j<n},
 \qquad k_r=K+6r.                                     \tag{1.1}
\]

Note 436 proves the required one-sided spectral upper bound for
\(H_{n,K}=\mathscr H_{n,K}(-1/2)\) without any signed noncancellation.
The remaining spectral question is exactly

\[
 \boxed{H_{n,K}\ne0.}                                \tag{1.2}
\]

No quantitative lower bound is required.

## 2. The exact cusp coefficient

At the lambda cusp,

\[
 Y=16q+O(q^2),\qquad X=1+O(q),
\]

and the global theta normalization gives

\[
 \widetilde G_k(\lambda)
 =2^{v_2(k)-1}\lambda+O(\lambda^2).                  \tag{2.1}
\]

Consequently

\[
 \mathscr H_{n,K}(\lambda)
 =\lambda^nD_{n,K}+O(\lambda^{n+1}),                 \tag{2.2}
\]

where

\[
 D_{n,K}=
 \det\left(
 \frac{(2^k-1)2^{v_2(k)-1}}{N_k}
 \right)_{k=K+6(i+j)}.                               \tag{2.3}
\]

Using the exact content formula of Note 403,

\[
 \frac{(2^k-1)2^{v_2(k)-1}}{N_k}
 =\frac{(2\pi)^k}{8\Gamma(k)\zeta(k)}.              \tag{2.4}
\]

After extracting geometric row and column factors, nonvanishing of the cusp
coefficient is therefore equivalent to

\[
 \det\left(
 \frac1{\Gamma(K+6(i+j))\zeta(K+6(i+j))}
 \right)_{0\le i,j<n}\ne0.                           \tag{2.5}
\]

The reciprocal-gamma determinant without \(1/\zeta\) is strictly sign
regular.  The Moebius expansion of \(1/\zeta\) is signed, and no available
total-positivity theorem proves that (2.5) remains nonzero.  Exact
computations for the moving window verify (2.5) through size ten, but the
all-order statement remains a target.

Even a proof of (2.5) would show only that (1.1) is a nonzero polynomial.
It would not imply (1.2): a nonzero polynomial may contain the factor
\(2\lambda+1\).  Low-order exact signs show actual zeros between
\(-1/2\) and the cusp, so continuity cannot bridge the two points.

## 3. A finite-place exact nonzero certificate

Let

\[
 u_r=\frac{(2^{k_r}-1)\widetilde G_{k_r}(-1/2)}{N_{k_r}}.
\]

For a prime \(p\), form the assignment-cost matrix

\[
 C_{ij}=v_p(u_{i+j}).                                  \tag{3.1}
\]

### LEMMA 3.1

If the minimum of

\[
 \sum_{i=0}^{n-1}C_{i,\sigma(i)}                      \tag{3.2}
\]

over \(\sigma\in S_n\) is attained by a unique permutation, then
\(H_{n,K}\ne0\).

### Proof

The corresponding Leibniz monomial is the unique term of least p-adic
valuation, so it cannot cancel with the sum of the remaining terms.
\(\square\)

The central-antidiagonal criterion of Note 409 is the special case in which
\(v_p(u_{n-1})=-d<0\) and every other \(u_r\) is p-integral: the reverse
permutation is uniquely minimal and \(v_p(H_{n,K})=-nd\).

This is presently the most concrete all-order target.  It asks for one prime
certificate for each \(n\), not a uniform archimedean lower bound.  Isolated
Bernoulli numerator primes supply such certificates in finite examples, but
no theorem gives an isolated primitive divisor in every moving window.
Zsigmondy primes of \(2^k-1\) do not solve the problem because Euler
restoration cancels the same factor already present in \(N_k\).

## 4. Other exact routes and their limits

The 2-adic leading valuation of \(u_k\) is affine in the weight and therefore
extracts by rows and columns.  After extraction the matrix is all ones modulo
two for \(n>1\), so the first 2-adic layer is singular; an all-order theorem
would have to control higher Newton pivots.

The outer checkerboard node is isolated, but successive two-dimensional
spectral radii have ratio tending to one.  Hence no uniform Rouche argument
from one dominant Cauchy--Binet minor follows from node counting alone.
Likewise, a formal J-fraction does not prove anything here: its pivots are the
same Hankel determinants whose nonvanishing is in question.

At the opposite lambda cusp, the restored highest-coefficient Hankel matrix
has rank at most two.  Its next layer again contains the Bernoulli primitive
content, so it supplies no independent Vandermonde certificate.

## 5. Revised combined target

The spectral and finite-place tasks are now logically distinct:

1. prove (1.2), for example by Lemma 3.1 or a target-point sign-regularity
   theorem;
2. prove the normalized Kummer--Smith coefficient four after Hasse evaluation
   and source Pluecker saturation; and
3. bound the remaining denominator, bad-prime, and conjugate-place terms.

The first task is qualitative.  The second and third contain the quantitative
adelic content.  A proof that (1.1) is merely a nonzero polynomial closes none
of the latter two and does not by itself close the first at \(\lambda=-1/2\).
