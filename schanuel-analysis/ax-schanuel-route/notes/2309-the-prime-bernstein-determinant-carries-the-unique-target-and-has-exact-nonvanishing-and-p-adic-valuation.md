# The prime Bernstein determinant carries the unique target and has exact nonvanishing and p-adic valuation

> **Primitive-content correction (Note 2310).**  All identities and
> valuations in this note are correct, but the completed Bernstein matrix is
> exactly a rational row-basis transform of the scalar `(1-z)` Hankel moment
> matrix.  Its basis determinant multiplies both affine coefficients and is
> removed by primitive normalization.  Consequently (7) is not a new net
> all-place gain.

Note 2308's Ferrers block can be completed by its natural zero level and
zero moment.  The resulting determinant puts conditional rationality,
real-place nonvanishing, and the prime valuation in one matrix.

## 1. The target-bearing matrix

For prime `p>3`, define
\[
 G_p=(g_{\ell k})_{0\le\ell,k<p},\qquad
 g_{\ell k}=\int z^kB_{p,\ell}(z)d\mu(z).             \tag{1}
\]
Because `B_{p,0}=(1-z)^p` has constant coefficient one, `g_00` equals
`c=log2 log3` plus a rational number.  Every other entry is rational:
if `ell>0` the Bernstein polynomial is divisible by `z`, and if `k>0`
the column contributes a positive power of `z`.  Hence
\[
 \det G_p=A_pc+B_p,qquad A_p,B_p\in\mathbb Q.         \tag{2}
\]
The coefficient `A_p` is Note 2308's nonzero `(p-1)`-order Ferrers minor.

## 2. Exact real-place sign

For `0<=ell<p`,
\[
 B_{p,\ell}(z)=\frac p{p-\ell}(1-z)B_{p-1,\ell}(z).  \tag{3}
\]
The Bernstein basis of degree `p-1` has determinant
\[
 \det(B_{p-1,\ell}(z_j))
 =\left(\prod_{\ell=0}^{p-1}{p-1\choose\ell}\right)
  \Delta(z).                                          \tag{4}
\]
Andreief therefore gives
\[
 \boxed{
 \det G_p={C_p\over p!}
 \int\Delta(z)^2\prod_{j=1}^p(1-z_j)d\mu(z_j)>0,}    \tag{5}
\]
where
\[
 C_p={p^p\over p!}\prod_{\ell=0}^{p-1}{p-1\choose\ell}>0. \tag{6}
\]
Thus the evaluated affine form never vanishes.

## 3. Exact p-adic valuation under the rationality assumption

Assume `c` is rational and `p` does not divide its denominator.  Multiply
row zero of `G_p` by `p^2` and every other row by `p`.  Modulo `p`:

* the first row vanishes except in column zero, where the unique `m_p`
  term is a unit after the `p^2` scaling;
* rows `1,...,p-1` and columns `1,...,p-1` give Note 2308's invertible
  anti-triangular block.

The scaled determinant is therefore a unit modulo `p`, and
\[
 \boxed{v_p(\det G_p)=-(p+1).}                        \tag{7}
\]
This simultaneously proves the prime-block rank and prevents cancellation
from a special rational value of `c`.

## 4. Why one prime block is still insufficient

After complete primitive reduction, the exact values for
`p=3,5,7,11,13` have
\[
 \log|A'_p c+B'_p|=11.35,44.06,99.38,278.16,412.68,   \tag{8}
\]
although the rational root errors fall from about `7.1e-3` to `1.5e-10`.
Thus a single Bernstein block gives excellent approximants but not small
primitive integers.  The gain `(p+1)log p` in (7) is subquadratic in the
matrix order and cannot by itself pay the other moment denominators.

The Catalan-style next step is now precise: repeat (7) over base-`p` digit
classes inside a much larger determinant so that the number of full-rank
Ferrers blocks is proportional to the global order divided by `p`.  Summing
the resulting gains over prime ranges can then reach quadratic scale.  The
positive identity (5) supplies the real-place sign for that amplification.

Checker: `tools/check-note2309-bernstein-target-determinant.py`.
Primitive scan: `tools/scan-note2309-bernstein-target-determinant.py`.
