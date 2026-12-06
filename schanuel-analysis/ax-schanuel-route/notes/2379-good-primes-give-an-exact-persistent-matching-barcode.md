# Good primes give an exact persistent matching barcode

## The good-prime condition

Put

\[
 f_M(T)=\prod_{i=1}^M(T-2^i),\qquad
 g_M(T)=\prod_{j=1}^M(1-3^jT),\qquad A_M=g_M(C_{f_M}).
\]

Call an odd prime (p\nmid6) good at level (M) if

\[
 \operatorname{ord}_p(2)>M-1,
 \qquad \operatorname{ord}_p(3)>M-1.
\tag{2379.1}
\]

Then the residues (2,2^2,\ldots,2^M) are pairwise distinct modulo (p),
and likewise for the powers of (3).

## Integral local diagonalization

The evaluation matrix

\[
 E=(2^{ir})_{1\le i\le M,\ 0\le r<M}
\]

has determinant \(\prod_{i<i'}(2^{i'}-2^i)\), a (p)-adic unit under
(2379.1).  Hence (E\in\operatorname{GL}_M(\mathbb Z_p)), and evaluation at
the (2^i)'s gives an integral étale splitting

\[
 \mathbb Z_p[T]/(f_M)\simeq\prod_{i=1}^M\mathbb Z_p.
\]

Under this splitting, multiplication by (g_M) is diagonal with entries

\[
 g_M(2^i)=\prod_{j=1}^M(1-2^i3^j).
\]

Therefore the multiset of (p)-adic Smith valuations of (A_M) is exactly

\[
 \left\{\sum_{j=1}^M v_p(2^i3^j-1):1\le i\le M\right\}.
\tag{2379.2}
\]

The second inequality in (2379.1) says that for fixed (i), at most one
(j) can contribute.  Thus the nonzero entries of (2379.2) are precisely the
heights

\[
 h_p(i,j)=v_p(2^i3^j-1)
\]

of a matching in the (M\times M) exponent grid.

## Exact bottom-two formula

If the positive matching heights are sorted as
(h_1\le\cdots\le h_r), then

\[
 v_p(d_1\cdots d_{M-2})
   =h_1+\cdots+h_{\max(r-2,0)}
   =\sum_{k\ge1}\max\{|S_{p,k}|-2,0\},
\tag{2379.3}
\]

where

\[
 S_{p,k}=\{(i,j):1\le i,j\le M,\ p^k\mid2^i3^j-1\}.
\]

The sets (S_{p,k+1}\subseteq S_{p,k}) are nested matchings.  Hence, for
good primes, the desired multilevel object is not conjectural: it is exactly
the Smith barcode.

Combining (2379.3) with Note 2378, any three bars surviving to height (k)
and forming a non-collinear triangle of determinant (D) force

\[
 p^k\mid\gcd(2^{|D|}-1,3^{|D|}-1).
\]

## What is and is not left

The good-prime part is now reduced exactly to a weighted incidence problem
for nested matchings.  No comparison between polynomial gcd degree and Smith
multiplicity is missing there.

The remaining arithmetic work has two pieces:

1. sum the non-collinear triangle charges without paying for the same BCZ gcd
   more than its available valuation;
2. bound primes violating (2379.1), where repeated powers create non-étale
   row or column packets, together with the collinear bars at good primes.

Exact computation of the *total* resultant mass at primes violating
(2379.1) gives, after division by (M^3), approximately

\[
 0.19486,0.15227,0.13831,0.12805,0.11844
\]

for (M=12,16,20,24,30).  This is evidence for a subcubic small-order
stratum, not a proof.  It should be attacked by an order cutoff and LTE, not
absorbed into the good-prime argument.

For comparison, the recent exact support and odd-prime valuation formulas for
\(\gcd(a^n-1,b^n-1)\) are recorded in Nguyen-Dang,
<https://arxiv.org/abs/2606.07959>.  They describe each local period exactly,
but do not by themselves provide the average estimate over the two-dimensional
exponent box required here.
