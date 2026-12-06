# The companion adjugate identifies the exact row-resultant LCM

The reduced resonance module of Note 2366 is a companion-ring module, so a
recent exact theorem identifies the arithmetic invariant needed by the
Hermite--Fitting construction.

Let
\[
 f_M(T)=\prod_{m=1}^M(T-2^m),\qquad
 g_M(T)=\prod_{n=1}^M(1-3^nT),
\]
and let
\[
 R_M=|\operatorname {Res}(g_M,f_M)|
     =\prod_{m,n\leq M}(2^m3^n-1).                \tag{1}
\]
There is a unique polynomial `q_M`, of degree less than `M`, such that
\[
 g_M(T)q_M(T)\equiv R_M\pmod {f_M(T)}.             \tag{2}
\]

Theorem 3.8 of Noferini--Williams gives, for multiplication by `g_M` on
`Z[T]/(f_M)`,
\[
 d_{1,M}\cdots d_{M-1,M}=\operatorname {cont}(q_M). \tag{3}
\]
Together with the resultant determinant this yields the exact formula
\[
 \boxed{d_{M,M}={R_M\over\operatorname {cont}(q_M)}.} \tag{4}
\]
Thus the largest Smith factor is the reciprocal primitive content of the
companion adjugate, not merely an unspecified divisor of the resultant.

## 1. Whole-row quotients

For each `m`, evaluation at `T=2^m` gives a quotient
\[
 \mathbb Z[T]/(f_M,g_M)\twoheadrightarrow
 \mathbb Z/P_{m,M}\mathbb Z,
 \qquad
 P_{m,M}:=\prod_{n=1}^M(2^m3^n-1).                \tag{5}
\]
Therefore
\[
 \boxed{
 \operatorname {lcm}_{1\leq m\leq M}P_{m,M}mid d_{M,M}.} \tag{6}
\]
This is strictly stronger than retaining only the LCM of the individual
grid entries.  It also follows directly from (2):
`q_M(2^m)=R_M/P_{m,M}`, while `cont(q_M)` divides every integer value of
`q_M`.

The exact normalized row-LCM values are
\[
\begin{array}{c|rrrrrrrr}
M&6&8&10&12&14&16&18&20\\ \hline
M^{-3}\log\operatorname {lcm}_m P_{m,M}
&.7142&.6955&.6785&.6587&.6745&.6552&.6526&.6590.
\end{array}                                       \tag{7}
\]
They remain more than twice the Cauchy deficit `log(6)/6` in this range.

## 2. Sharpened arithmetic target

It is now enough to prove
\[
 \liminf_{M\to\infty}{1\over M^3}
 \log\operatorname {lcm}_{m\leq M}
 \prod_{n\leq M}(2^m3^n-1)>{\log6\over6}.         \tag{8}
\]
This is a one-parameter LCM of row resultants (equivalently finite
`q`-Pochhammer values), rather than an LCM of `M^2` unrelated integers.
It is still unproved here, but it is the strongest clean arithmetic
interface currently supplied by the exact companion module.

Source: V. Noferini and G. Williams, *Smith forms of matrices in Companion
Rings, with group theoretic and topological applications*, Linear Algebra
Appl. 708 (2025), Theorem 3.8,
https://doi.org/10.1016/j.laa.2024.12.003 .

Checker: `tools/check-note2367-companion-row-resultant-lcm.py`.
