# Note 1980. The Bessel fourth Hankel has an exact square certificate

## 1. The exact large-`N` generating function

On the actual endpoint ray let

\[
 n=4N,\qquad A=K-n+1=62N+1,\qquad D=B-n=114N.
\]

After removing the common endpoint factor, the one-particle defect
generating function is

\[
 f_N(z)=\sum_{r=0}^{n}(-1)^r{n\choose r}^2
 {1+r/D\over(A)_r}z^r.                            \tag{1.1}
\]

Equivalently, with `theta=z d/dz`,

\[
 \boxed{f_N(z)=\left(1+{\theta\over D}\right)
 {}_2F_2\!\left(\begin{matrix}-n,-n\\1,A\end{matrix};-z\right).} \tag{1.2}
\]

The complete order-four defect sum is

\[
 H_{4,N}=\det\bigl(\theta^{i+j}f_N(1)\bigr)_{0\le i,j<4}.       \tag{1.3}
\]

Thus the asymptotic question concerns a single terminating `2F2`, not an
unstructured four-particle sum.

## 2. The natural scale and the Bessel model

Put

\[
 x_N={n^2\over A}={16N^2\over62N+1}.                         \tag{2.1}
\]

Relative to the Bessel coefficient `x_N^r/(r!)^2`, the absolute
coefficient in (1.1) has multiplier

\[
 R_N(r)=\left(1+{r\over D}\right)
 \prod_{j=0}^{r-1}{(1-j/n)^2\over1+j/A}.                     \tag{2.2}
\]

The exact adjacent ratio shows that the absolute peak is on the scale
`r asymp sqrt(N)`.  Uniformly for `r=O(sqrt(N))`, Taylor expansion gives

\[
 \log R_N(r)=-\beta_Nr^2+(\beta_N+D^{-1})r
 +O\!\left({r^3\over N^2}+{r^2\over N^2}\right),             \tag{2.3}
\]

where

\[
 \beta_N={1\over n}+{1\over2A}.                              \tag{2.4}
\]

The resulting leading model is

\[
 F(x)=\sum_{r\ge0}{(-1)^rx^r\over(r!)^2}=J_0(2\sqrt x).      \tag{2.5}
\]

## 3. Exact positivity of the fourth Bessel Hankel

Let

\[
 \theta=x{d\over dx},\qquad G=\theta F=-\sqrt xJ_1(2\sqrt x).
\]

The Bessel equation is simply

\[
 \theta G=\theta^2F=-xF.                                    \tag{3.1}
\]

Repeatedly using (3.1), and then taking the determinant, gives the exact
identity

\[
 \boxed{
 \det\bigl(\theta^{i+j}F(x)\bigr)_{0\le i,j<4}
 =x^2\left[4x\bigl(xF^2+FG+G^2\bigr)^2+G^4\right].}          \tag{3.2}
\]

Consequently

\[
 \det\bigl(\theta^{i+j}F(x)\bigr)>0\qquad(x>0).              \tag{3.3}
\]

This is stronger than a large-`x` sign calculation.  It is a global sum of
two squares and remains strict even at zeros of `F` or `G`.

## 4. Its phase-free leading asymptotic

Write `t=sqrt(x)` and `phi=2t-pi/4`.  Standard Bessel asymptotics give

\[
 F={\cos\phi\over\sqrt{\pi t}}+O(t^{-3/2}),\qquad
 G=-\sqrt{t\over\pi}\sin\phi+O(t^{-1/2}).                    \tag{4.1}
\]

Substitution in the square certificate makes the phase disappear from the
leading term:

\[
 \boxed{
 \det\bigl(\theta^{i+j}F(x)\bigr)_{0\le i,j<4}
 ={4x^4\over\pi^2}\left(1+O(x^{-1/2})\right).}               \tag{4.2}
\]

The cancellation of the oscillatory phase is exactly what is needed for an
eventual positive asymptotic theorem.

## 5. Formal saddle constant for the actual determinant

The two Bessel saddles have

\[
 r\sim\mathord\pm i\sqrt{x_N}.
\]

At either saddle, the quadratic term in (2.3) supplies the same positive
amplitude.  Its limiting logarithm is

\[
 \lim_{N\to\infty}\beta_Nx_N={64\over961}.                   \tag{5.1}
\]

Thus the predicted multiplier of a single generating-function branch is
`exp(64/961)`.  A `4 x 4` Hankel determinant is fourth degree in that common
amplitude, so the predicted determinant ratio is

\[
 \boxed{
 {H_{4,N}\over H_4^{\rm Bes}(x_N)}
 \longrightarrow \exp\!\left({256\over961}\right).}         \tag{5.2}
\]

High-precision direct summation supports (5.2): the ratios at
`N=100,500,1000` are approximately

\[
 1.2970730,\qquad1.3036019,\qquad1.3044196,
\]

while `exp(256/961)=1.3052429...`.

Equation (5.2) is not yet a theorem.  The missing step is a uniform
two-saddle expansion for the terminating `2F2` and its first six theta
derivatives, with enough correlated accuracy to survive the rank
cancellations in the fourth Hankel determinant.  An entrywise relative
estimate is insufficient near Bessel zeros.  What is proved here is the
exact interface (1.1)--(2.2), the exact positive model (3.2), and its
phase-free main term (4.2).

For comparison, [Baricz--Pogany, arXiv:1101.4624, Section 2.2](https://arxiv.org/abs/1101.4624)
reviews the Karlin--Szego sign theorem for order-shift Bessel Hankel
determinants and for ordinary-derivative determinants
`det((d/dx)^(i+j) tilde_J_nu)`.  Our matrix uses Euler derivatives
`theta^(i+j)`, so it is not either determinant from that theorem.  Expanding
Euler powers with Stirling numbers does not give a simple row-column
congruence of the two Hankel matrices.  Thus (3.2) is an independent
certificate for the precise object needed here, not an application of the
published ordinary-derivative result.

Run

    python tools/check-note1980-bessel-hankel-sos.py
