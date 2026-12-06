# Positive scalar filters preserve Laurent nonvanishing, but their evaluated denominators overpay the capacity gain

Note 2298 showed that the unfiltered `log2 log3` Laurent determinant misses
the irrationality inequality by only about `0.007902 n^2`.  Notes 2300--2301
suggest applying redundant differences.  This note tests that idea directly
on the log-product kernel.

## 1. Every positive polynomial filter retains the target and nonvanishing

Let
\[
 m_d=\int z^d\,d\mu(z),\qquad m_0=c=\log2\log3,
\]
and take a rational polynomial
\[
 R(z)=\sum_{k=0}^q r_kz^k,qquad r_0=1,qquad R(z)\geq0
 \quad(1/6\leq z\leq1).                               \tag{1}
\]
The filtered matrix is
\[
 K^{(R)}_{ij}=\sum_{k=0}^q r_km_{i-j+k}
 =\int z^{i-j}R(z)\,d\mu(z).                          \tag{2}
\]
Every entry lies in `Q+Qc`, so `c in Q` makes the determinant rational.
Since `R dmu` is a positive measure with infinite support, Andreief gives
\[
 (-1)^{\binom n2}\det K_n^{(R)}>0                    \tag{3}
\]
for every order.  Thus conditional rationality and all-order nonvanishing
survive any such filter.

The even redundant difference is `R=(1-z)^{2ell}`.  It creates real-place
endpoint decay, but shifts the moment indices toward the side carrying
the powers of `6` in their denominators.

## 2. The interval-minimax filter is much stronger analytically

To ensure the failure is not an artifact of the binomial choice, use
\[
 Q_d(z)=\frac{T_d((12z-7)/5)}{T_d(-7/5)},\qquad
 R_d(z)=Q_d(z)^2.                                     \tag{4}
\]
Then `Q_d(0)=1`, `R_d>=0` on `[1/6,1]`, and the Chebyshev minimax property
gives exponentially stronger suppression than `(1-z)^{2d}`.  Equations
(1)--(3) still apply exactly.

## 3. Primitive arithmetic reverses the gain

For each determinant polynomial in `c`, clear the least common denominator
of all coefficients and divide by their complete integer gcd.  The resulting
quantity is the actual primitive clearing factor; entrywise denominators are
not used.

Exact scans give the following representative normalized values
\[
 {1\over n^2}\bigl(\log|\det K_n^{(R)}|
                 +\log(\text{primitive clearing})\bigr).
\]

| `n` | unfiltered | `R_1` | `R_2` |
|---:|---:|---:|---:|
| 2 | -0.33643 | 1.20311 | 4.02058 |
| 3 | -0.57300 | 0.62153 | 2.57252 |
| 4 | -0.13552 | 0.79234 | 2.18681 |
| 5 | -0.01910 | 0.74578 | 1.96496 |
| 6 | 0.21921 | 0.85816 | 1.85698 |

The full exact scan through `n=6,d=5` is monotone in the wrong direction
for every fixed `n`: increasing the minimax degree improves the real-place
determinant but increases primitive arithmetic cost much faster.  The even
binomial filters show the same behavior already at degree two.

This is the evaluated-moment repayment warned about in Note 2253.  The
free convolution matrix is saturated, but after evaluation the positive
moments `m_k` bring new powers of `2` and `3`; primitive content does not
recover them.

## 4. Consequence

A single scalar polynomial filter cannot supply the missing `0.007902 n^2`
by ordinary denominator clearing.  The next construction must retain level
labels so that prime reductions act blockwise **before** the levels are
summed.  In other words, the surviving target is genuinely multilevel:

* split the filter into labelled short factors or interval sheets;
* take the determinant/Cauchy--Binet expansion while labels remain visible;
* use common prime-block kernels or content across sheets;
* only then contract the labels to recover the single diagonal target `c`.

This explains why scalar Chebyshev optimization, despite being optimal at
the real place, cannot replace the Catalan labelled-column mechanism.

Checker: `tools/check-note2303-positive-laurent-filter.py`.
Primitive scan: `tools/scan-note2303-positive-laurent-filters.py --full`.
