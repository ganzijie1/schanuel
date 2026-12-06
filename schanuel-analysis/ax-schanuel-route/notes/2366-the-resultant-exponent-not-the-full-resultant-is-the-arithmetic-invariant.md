# The resultant exponent, not the full resultant, is the arithmetic invariant

The Newton resonance operator of Note 2364 admits a much smaller exact
presentation, but that presentation also rules out two tempting shortcuts.

Put
\[
 f_M(T)=\prod_{m=1}^M(T-2^m),\qquad
 g_M(T)=\prod_{n=1}^M(1-3^nT).                    \tag{1}
\]
Away from `2` and `3`, elimination of `Y` from `XY-1` identifies the
resonance module with
\[
 A_M/(g_M),\qquad A_M=\mathbb Z[1/6][T]/(f_M).    \tag{2}
\]
Consequently the nonunit Smith factors of the original `M^2 by M^2`
Newton matrix are the Smith factors of multiplication by `g_M` on the
rank-`M` algebra `A_M`.  Its determinant is
\[
 R_M=\prod_{m,n\leq M}(1-2^m3^n).                \tag{3}
\]

Let
\[
 d_{1,M}\mid\cdots\mid d_{M,M}
\]
be these Smith factors.  Then
\[
 \prod_i d_{i,M}=|R_M|,
 \qquad
 d_{M,M}=\exp(A_M/(g_M)),                         \tag{4}
\]
and the node quotients give
\[
 \operatorname {lcm}_{m,n\leq M}(2^m3^n-1)mid d_{M,M}. \tag{5}
\]
Thus the usable primitive content is the **exponent** `d_{M,M}`, not the
full resultant (3).  Counting (3) as an extra numerator would count the
Cauchy denominators twice.

## 1. The small-factor shortcut fails

For `M<=5`, the product `d_1...d_{M-1}` happens to be no larger than
\[
 \prod_{k\leq M}(2^k-1)\prod_{k\leq M}(3^k-1),   \tag{6}
\]
whose logarithm is quadratic.  This stops at `M=6`.  Exact reduced Smith
computations give
\[
 {\log(d_1\cdots d_{M-1})\over M^3}
 =.29625,.24225,.29385,.26853,.29309
\]
for `M=6,7,8,9,10`.  The smaller factors themselves carry cubic height.

The corresponding largest-factor values are
\[
 {\log d_{M,M}\over M^3}
 =.74656,.78010,.71300,.72618,.69186,             \tag{7}
\]
well above the Cauchy deficit `log(6)/6`, but (7) is evidence rather than
an asymptotic theorem.

## 2. A discriminant shortcut also fails

It is false that `d_1...d_{M-1}` is controlled by
`gcd(disc(f_M),disc(g_M))`.  Already modulo `5`, several distinct roots of
`f_M` can match several distinct roots of `g_M` while both polynomials
remain separable.  Multiple common roots do not require a collision inside
either node set.

The correct algebraic object is the first subresultant ideal:
\[
 d_{1,M}\cdots d_{M-1,M}
 =\gcd\{\text{all }(M-1)\text{-minors of }g_M(T):A_M\to A_M\}. \tag{8}
\]
Equivalently, the remaining arithmetic problem can be stated in either of
the following exact forms:

\[
 \liminf_M {\log d_{M,M}\over M^3}>{\log6\over6}, \tag{9}
\]
or, more strongly but more concretely,
\[
 \limsup_M {\log(d_{1,M}\cdots d_{M-1,M})\over M^3}
 < {\log6\over3}.                                 \tag{10}
\]

The LCM bound of Note 2365 implies (9), but (8)--(10) show that a direct
subresultant estimate could prove exactly what the Hermite--Fitting complex
needs without proving the full two-dimensional LCM conjecture.

Checker: `tools/check-note2366-resultant-exponent-spectrum.py`.
