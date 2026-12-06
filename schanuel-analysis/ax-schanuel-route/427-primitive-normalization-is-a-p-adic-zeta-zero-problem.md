# Primitive normalization is a p-adic zeta zero problem

> **Counterexample (Note 438).**  The pointwise inequality (5.1), verified
> below only through size ten, fails at `n=18`, `K=42`, `p=103`:
> `2E_p(n)=2` but `v_p(H)=-21`.  The aggregate loss target (4.3), not the
> pointwise inequality, is the viable remaining statement.

## 1. The two lattices

For the moving window \(k_r=K+6r\), put

\[
 A_r=(2^{k_r}-1)G_{k_r}(-1/2),\qquad
 b_r=\frac{A_r}{N_{k_r}},
\]

where

\[
 N_k=
 \left|
 \operatorname{num}
 \left(\frac{(2^k-1)B_k}{2k}\right)
 \right|.
\]

The restored p-depleted family behind \(A_r\) is a modular-form-valued Mazur
measure by Note 425.  Its raw Hankel determinant therefore has the formal
row-column Kummer volume

\[
 v_p\det(A_{i+j})\ge2E_p(n)                             \tag{1.1}
\]

after the finite-depth transfer of Note 424, subject to the stated integral
evaluation interface.

The checkerboard spectral contraction, however, concerns \(b_r\).  Passing
from \(A_r\) to \(b_r\) is the antidiagonal rescaling

\[
 A_{i+j}\longmapsto p^{-a_{p,i+j}}A_{i+j},
\qquad
 a_{p,r}=v_p(N_{k_r}).                                  \tag{1.2}
\]

Unless \(a_{p,r}\) is affine in \(r\), (1.2) is not a row times column
scaling.  Hence (1.1) does not transfer formally to
\(\det(b_{i+j})\).

## 2. Exact p-adic zeta interpretation of the exponents

For odd \(p\), the factors \(2\), \(1-p^{k-1}\), and the reduced denominator
of the Bernoulli value are p-adic units after the standard explicit
exceptions are separated.  Consequently

\[
 a_{p,r}
 =
 \max\left\{
 0,\,
 v_p\left(
 (1-2^{k_r})(1-p^{k_r-1})\frac{B_{k_r}}{2k_r}
 \right)
 \right\}.                                              \tag{2.1}
\]

The expression inside the valuation is the \(k_r\)-th moment of the Mazur
measure.  On each Teichmuller branch it is the value of one bounded p-adic
analytic function.  Therefore the primitive source penalty is exactly the
proximity of the sampled weights to zeros of the regularized p-adic zeta
branches.

Ferrero--Washington's \(\mu=0\) theorem rules out a common factor \(p^\mu\)
on an entire branch.  It does not give a uniform upper bound for the
individual values in (2.1) as both \(p\) and \(k_r\) vary.

## 3. A single central value can survive with multiplicity \(n\)

Suppose for some \(r_0=n-1\),

\[
 a_{p,r_0}=d>0,\qquad a_{p,r}=0\quad(r\ne r_0)
\]

through the range \(0\le r\le2n-2\), and suppose the corresponding target
numerators are p-units.  The reverse permutation selects the central
antidiagonal \(i+j=n-1\) in all \(n\) positions.  As in Note 409, its term is
the unique term of lowest valuation, so normalization contributes

\[
 -nd                                                     \tag{3.1}
\]

to the determinant valuation.

Thus neither the average size of \(N_k\) nor \(\mu=0\) is sufficient.
Pointwise high-order irregular Bernoulli divisibility can be amplified by a
full antidiagonal.

## 4. The exact source-saturated target

Define

\[
 H_{n,K}=
 \det\left(
 \frac{(2^{K+6(i+j)}-1)G_{K+6(i+j)}(-1/2)}
 {N_{K+6(i+j)}}
 \right)_{0\le i,j<n}.                                  \tag{4.1}
\]

The finite-place statement needed by the shifted checkerboard route is

### TARGET 4.1 (average primitive Kummer bound)

For \(K\) the least multiple of six with \(K\ge2n-1\),

\[
 \sum_{\substack{p\ {\rm odd}\\t_p<n}}
 v_p(H_{n,K})\log p
 \ge4n^2\log n-O(n^2).                                  \tag{4.2}
\]

Equivalently, it is enough to prove that primitive normalization loses only
\(O(n^2)\) from the raw bound:

\[
 \sum_{\substack{p\ {\rm odd}\\t_p<n}}
 \left(2E_p(n)-v_p(H_{n,K})\right)_+\log p
 =O(n^2).                                               \tag{4.3}
\]

This is a source-saturated statement on the same rational determinant used by
the archimedean spectral estimate.  It neither counts raw Mazur divisibility
nor divides out Bernoulli contents before forming the determinant.

## 5. Exact finite evidence

The script check-shifted-kummer-valuations.py evaluates (4.1) exactly for
\(3\le n\le10\).  At every odd prime with \(t_p<n\), it verifies the stronger
pointwise inequalities

\[
 v_p(H_{n,K})\ge2E_p(n).                                \tag{5.1}
\]

There are no deficits in this range.  This is evidence that the moving window
may avoid or absorb the first primitive irregularities; it is not a proof of
(4.3).

## 6. Consequence for the Ax--Schanuel route

Theorem 5.1 of Note 425 closes the all-branch Kummer congruence for the raw
restored modular family.  Note 424 closes its finite-depth oldform transfer.
The remaining finite-place theorem is now precisely (4.3), an average
zero-proximity bound for regularized p-adic zeta values after Hankel
antidiagonal saturation.

Even after (4.3), Note 426's universal circuit interface and the shifted
signed spectral noncancellation theorem remain necessary before the gain can
be used against an arbitrary minimal Schanuel counterexample.
