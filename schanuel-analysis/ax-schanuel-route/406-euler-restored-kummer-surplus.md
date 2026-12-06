# Restoring the Euler factor preserves the leading spectral exponent

## A globally rational correction

The worst first-level failure in Note 404 comes from the inverse factor
\((1-2^{-k})^{-1}\).  It can be removed at every weight by the single rational
normalization

\[
 c_j=(2^{6+6j}-1)b_j.
\]

This is not a separate p-adic choice at each prime.  It is one global sequence,
so all its local determinant valuations belong to the same rational Hankel
minor

\[
 K_n=\det(c_{i+j})_{0\le i,j<n}.
\]

## Spectral cost is only secondary

Write \(B=2^6\).  Then

\[
 c_j=B^{j+1}b_j-b_j.
\]

If \(b_j=\sum_s w_s x_s^j\), the corrected sequence is the signed moment
sequence obtained from the union of the nodes \(Bx_s\) and \(x_s\).  The node
counting exponent is unchanged: both copies still have rank-r modulus
\(r^{-3+o(1)}\).  Consequently the expected leading determinant scale remains

\[
 \log|K_n|=-3n^2\log n+O(n^2),
\]

provided the enlarged signed spectrum satisfies a uniform noncancellation
bound.  The factor \(B\) changes only the \(O(n^2)\) term.  Thus removing the
inverse 2-Euler poles does not consume an \(n^2\log n\) gain.

This is a spectral REDUCTION, not yet an asymptotic theorem, because signed
noncancellation remains open.

## Exact truncated finite-place audit

For the first Kummer layer define

\[
 V_n=\sum_{p\text{ odd}}2E_p(n)\log p.
\]

The prime number theorem calculation of Note 404 gives

\[
 V_n=4n^2\log n+O(n^2).
\]

Restricting to primes whose first collision period is visible in the block, the
exact reduced determinants through size ten give the following comparison after
Euler restoration:

| \(n\) | predicted \(V_n\) | realized truncated volume | deficit |
|---:|---:|---:|---:|
| 7 | 263.00 | 258.83 | 4.17 |
| 8 | 368.86 | 366.29 | 2.56 |
| 9 | 494.82 | 487.12 | 7.69 |
| 10 | 632.76 | 618.90 | 13.86 |

For \(n\le6\) the first-level target has no deficit.  At \(n=10\), all of the
displayed loss is accounted for by \(p=5,13,19\), with missing valuations
\(2,3,1\), respectively.  These values are reproduced by
`check-kummer-hankel-valuations.py`.

The table is deliberately a *truncated local ledger*.  It does not include the
large primes in the Bernoulli contents for which \(E_p(n)=0\).  Those primes are
not negligible in the raw rational height.  For example:

| \(n\) | \(\log|\operatorname{num}K_n|\) | \(\log\operatorname{den}K_n\) |
|---:|---:|---:|
| 7 | 2837.29 | 2755.37 |
| 8 | 4502.57 | 4416.44 |
| 9 | 6768.38 | 6678.50 |
| 10 | 9741.67 | 9649.71 |

Thus the small-prime Kummer volume is only one residual part of a much larger
numerator/denominator cancellation.  The computation proves that the earlier
\(p=17\) pole is removable at secondary archimedean cost; it does **not** yet
prove a global surplus.

## Sharpened target

The desired conclusion would follow only after constructing a canonical
Bernoulli/Smith quotient that removes the common factorial-height lattice.  On
that residual quotient one would need both:

\[
 \text{residual finite-place loss}=O(n^2)
\]

and

\[
 \log|K_n|=-3n^2\log n+O(n^2)
\]

with an effective lower noncancellation constant.  The first estimate requires
both p-adic Eisenstein/Hasse interpolation and an all-prime Smith factorization
of the Bernoulli contents; the second is a signed checkerboard spectral theorem.
Only after the common large height has been removed would they leave the formal
surplus

\[
 (4-3)n^2\log n+O(n^2),
\]

The coefficient comparison is therefore a promising residual mechanism, not
yet the strict gain required by the exponent-two interpolation ledger.
