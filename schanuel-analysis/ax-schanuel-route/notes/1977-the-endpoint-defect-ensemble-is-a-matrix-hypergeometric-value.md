# Note 1977. The endpoint-defect ensemble is a matrix hypergeometric value

## 1. Reverse the particles from the hard endpoint

For the order-`d` Andreief sum, write

\[
 w(k)=(-1)^k {n\choose k}^2K^{\underline k}
       \left(1-{k\over B}\right),
 \qquad b=B-n.
\]

The absolute summand attached to a `d`-subset `S` is

\[
 \Delta(S)^2\prod_{k\in S}{n\choose k}^2K^{\underline k}
       \left(1-{k\over B}\right).                         \tag{1.1}
\]

Use endpoint defects `r=n-k`.  Relative to the unique top-degree set,
whose defects are `0,1,...,d-1`, parameterize every defect set by a
partition

\[
 r_i=i-1+\lambda_{d+1-i},\qquad
 \lambda\subseteq(n-d+1)^d.                               \tag{1.2}
\]

Then

\[
 {\Delta(r)\over\Delta(0,1,\ldots,d-1)}=s_\lambda(1^d),   \tag{1.3}
\]

and the parity relative to the endpoint set is
`(-1)^|lambda|`.

## 2. Exact Schur-Pochhammer formula

For a partition, use

\[
 (a)_\lambda=\prod_{j=1}^d(a-j+1)_{\lambda_j},
 \qquad h_\lambda=\prod_{(i,j)\in\lambda}h_{ij}.
\]

The three remaining product ratios are

\[
 \prod_i{{n\choose r_i}\over{n\choose i-1}}
 ={(d-1-n)_\lambda\over(d)_\lambda},                     \tag{2.1}
\]

\[
 \prod_i{K^{\underline{n-r_i}}\over
               K^{\underline{n-i+1}}}
 ={1\over(K-n+d)_\lambda},                                \tag{2.2}
\]

where the denominator in (2.2) means the endpoint reference
`r_i=i-1`, and

\[
 \prod_i{b+r_i\over b+i-1}
 ={(b+d)_\lambda\over(b+d-1)_\lambda}.                    \tag{2.3}
\]

Since `s_lambda(1^d)=(d)_lambda/h_lambda`, division by the
signed endpoint summand gives the exact finite identity

\[
 \boxed{
 \sum_{\lambda\subseteq(n-d+1)^d}(-1)^{|\lambda|}
 { (d-1-n)_\lambda^2(b+d)_\lambda
  \over
   (d)_\lambda(b+d-1)_\lambda(K-n+d)_\lambda}
 {s_\lambda(1^d)\over h_\lambda}.}                        \tag{2.4}
\]

With the standard Schur (`alpha=1`) matrix-hypergeometric convention,
(2.4) is

\[
 {}_3F_3^{(1)}\!\left(
 \begin{matrix}d-1-n,d-1-n,b+d\\
 d,b+d-1,K-n+d\end{matrix};-I_d\right).                   \tag{2.5}
\]

This is an identity, not an asymptotic approximation.

## 3. Why this is narrower than the failed coefficient cones

For the arithmetic target,

\[
 K=66N,\qquad B=118N,\qquad n\le4N,
\]

so `K-n+d` and `b+d=B-n+d` are large positive denominator
parameters.  The alternating particle parity has become the single matrix
argument `-I_d`.  Thus a matrix Euler/Pfaff transformation, a positive
matrix integral, or a contiguous positivity theorem for the unit-separated
pair `(b+d)/(b+d-1)` would prove the desired sign directly on the actual
ray.

Crude endpoint dominance is insufficient.  At `d=4,n=4N`, the absolute
sum of all non-endpoint terms first exceeds the endpoint term at `N=5`,
and a single neighbouring term exceeds it at `N=6`.  Positivity therefore
has to use cancellation between partition layers; (2.4) is the exact object
on which to perform that cancellation.

No applicable all-parameter matrix-hypergeometric transformation has yet
been proved here.  The new reduction replaces an unstructured signed
four-particle sum by one named terminating special function with the actual
large parameter ratios visible.

Run

    python tools/check-note1977-matrix-hypergeometric.py

