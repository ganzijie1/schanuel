# A unified Laurent--Toeplitz kernel has the target on every diagonal pivot

Write
\[
 c=\log2\log3
 =\int_{1/2}^{1}\int_{1/3}^{1}\frac{dt\,du}{tu}.
\]
Let `z=tu` and let `mu` be the pushforward of the positive product measure.
For every integer `k`, put
\[
 m_k=\int z^k\,d\mu.
\]
Then `m_0=c`, while for `k != 0`
\[
 m_k=A_kB_k\in\mathbb Q,
\]
where
\[
 A_k=\begin{cases}(1-2^{-k})/k&k>0,\\(2^{-k}-1)/(-k)&k<0,
 \end{cases}
\]
and the analogous formula with `3` gives `B_k`.

Define the Laurent--Toeplitz matrix
\[
 T_n=(m_{i-j})_{0\le i,j<n}.
\]
Every diagonal entry is `c` and every off-diagonal entry is rational. Thus
`det T_n` is a monic degree-`n` polynomial in `c` with rational
coefficients, obtained from one common positive integral kernel rather than
an artificial diagonal splice.

Andreief's identity gives an all-order nonvanishing proof:
\[
 \det T_n=\frac1{n!}\int
 \det(z_l^i)\det(z_l^{-j})\prod_l d\mu(z_l).
\]
Since
\[
 \det(z_l^{-j})=(-1)^{\binom n2}
 \frac{\prod_{p<q}(z_q-z_p)}{\prod_lz_l^{n-1}},
\]
we obtain
\[
 (-1)^{\binom n2}\det T_n
 =\frac1{n!}\int
 \frac{\prod_{p<q}(z_q-z_p)^2}{\prod_lz_l^{n-1}}
 \prod_l d\mu(z_l)>0.
\]
This proves exact nonvanishing and the sign for every `n`.

Numerically,
\[
 \frac1{n^2}\log|\det T_n|\to -0.773\ldots
\]
over the tested range through `n=20`, so the determinant has genuine
quadratic smallness. This is the first construction in the log-product route
that simultaneously has a common integral kernel, all-order nonvanishing,
and the target on `n` pivots.

The raw arithmetic constant still fails. Exact coefficient denominators for
`n=1,...,12` have rates `log L_n/n^2` increasing to about `1.35`, while the
primitive integer content remains one. Hence the unmodified consecutive
Laurent block cannot prove irrationality. Sparse arithmetic progressions of
exponents are worse: steps `h=2,...,6` all increase the net constant in the
tested range.

There are two further exact low-complexity exclusions. Reversing one exponent
direction does nothing: `B_{-d}=3^dB_d`, so the reversed matrix is diagonally
similar to the original and has the identical determinant polynomial. More
generally, all linear slopes `(p,q)` with `1<=|p|,|q|<=4` were worse than
`(1,1)` at order six. Exhaustive permutations of the second exponent ordering
through order six also failed at the first order where the consecutive block
fails: the best order-six permutation had net rate about `+0.178`, versus
`+0.219` for the consecutive ordering. Reversal, sparse levels, and small
Ferrers reorderings therefore do not repair the arithmetic deficit.

The remaining untested refinement is genuinely multilevel rather than sparse: split the
Kummer paths into short rational subintervals and keep the interval labels
through the determinant so that each Vandermonde block sees a smaller
capacity, then couple the levels only at the target boundary. Any such
refinement must be audited together with its coefficient height; scalar
rescaling of the present determinant cannot change its primitive
denominator deficit.

Checker: `tools/check-note2276-laurent-toeplitz-kernel.py`.
