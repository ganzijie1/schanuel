# Prime Bernstein labels produce a full-rank Ferrers block and recover one p-adic layer per row

> **Scope correction (Note 2310).**  The local valuation theorem below is
> exact, but after completing this block to the natural target-bearing
> Bernstein determinant, the whole matrix is rationally row-equivalent to a
> scalar `(1-z)` Hankel determinant.  The Bernstein determinant factor is
> common to both affine coefficients and disappears under primitive
> reduction.  Thus this note supplies a local Ferrers factorization, not by
> itself a primitive arithmetic surplus.

Notes 2306--2307 show that generic cross-sheet mixing has no arithmetic
surplus.  A prime-dependent Bernstein decomposition has the digit-reduction
structure that the generic matrices lack.

## 1. Positive labelled measures

Retain the log-product measure `mu` on `z in [1/6,1]`.  For a prime `p>3`
and `0 <= ell <= p`, put
\[
 B_{p,\ell}(z)={p\choose\ell}z^\ell(1-z)^{p-\ell},
 \qquad d\mu_{p,\ell}=B_{p,\ell}(z)d\mu(z).           \tag{1}
\]
Every sheet is positive and
\[
 \sum_{\ell=0}^pB_{p,\ell}(z)=1.                     \tag{2}
\]
Thus the labels form an exact positive partition of unity without adding
rational interval endpoints.

For `1 <= ell,k <= p-1`, define the rational moments
\[
 \beta_{\ell k}^{(p)}
 =\int z^kB_{p,\ell}(z)d\mu(z)
 ={p\choose\ell}
  \sum_{t=0}^{p-\ell}(-1)^t{p-\ell\choose t}m_{k+\ell+t}. \tag{3}
\]
All moment indices in (3) are positive, so the target `m_0=log2 log3`
does not occur in this core.

## 2. A unique p-singular term

For `1 <= n <= 2p-1`, the explicit moment
\[
 m_n=\frac{(2^n-1)(3^n-1)}{6^n n^2}                 \tag{4}
\]
is `p`-integral except at `n=p`, where
\[
 v_p(m_p)=-2.                                         \tag{5}
\]
Indeed Fermat gives `(2^p-1)(3^p-1) = 2 mod p`.

Also
\[
 v_p{p\choose\ell}=1\qquad(1\le\ell\le p-1).       \tag{6}
\]
If `ell+k <= p`, exactly one summand of (3) has moment index `p`, namely
`t=p-ell-k`; every other summand is `p`-integral.  Consequently
\[
 v_p(\beta_{\ell k}^{(p)})=-1.                       \tag{7}
\]
If `ell+k>p`, no moment index is divisible by `p`, so
\[
 v_p(\beta_{\ell k}^{(p)})\ge0.                      \tag{8}
\]

## 3. Full-rank anti-triangular reduction

Let
\[
 H_p=(\beta_{\ell k}^{(p)})_{1\le\ell,k\le p-1}.    \tag{9}
\]
Equations (7)--(8) show that `pH_p mod p` vanishes strictly on one side of
the anti-diagonal.  On `ell+k=p`, the singular term has `t=0`, and
\[
 p{p\choose\ell}m_p\not\equiv0\pmod p.               \tag{10}
\]
Hence `pH_p mod p` is anti-triangular with nonzero anti-diagonal.  Therefore
\[
 \boxed{v_p(\det H_p)=-(p-1).}                        \tag{11}
\]

The unlabelled moment at the singular index has valuation `-2`; the
Bernstein label recovers exactly one `p` per row while retaining full rank.
This is a genuine evaluated-moment content gain, not the saturated free-
operator statement of Note 2300.

## 4. Relevance to the Catalan transfer

The shape `ell+k<=p` is precisely a rational Ferrers triangle.  Reversing
the columns turns the reduction into an ordinary triangular matrix, so its
sign and rank are explicit.  Repeating such blocks over base-`p` digit
classes is capable, in principle, of producing a quadratic all-prime gain:
one obtains an order-`p` gain at each repeated block, then sums `log p` over
prime ranges.

Three tasks remain before this becomes an irrationality determinant:

1. attach the unique `m_0=log2 log3` border while preserving the
   anti-triangular orientation;
2. repeat the block across a growing digit grid and calculate the exact
   maximal-minor ideal, including `p=2,3`;
3. compare the positive Bernstein-sheet Andreief energy with the recovered
   all-prime content.

Unlike generic Pascal coupling, (11) supplies the missing prime-dependent
mechanism.  It is the first concrete CSCT input with a proved full-rank
cross-label valuation.

Checker: `tools/check-note2308-bernstein-prime-ferrers-block.py`.
