# Note 1979. The `d=4` defect saddle has a positive Bessel model, but no uniform error yet

## 1. Exact defect ratio and the real absolute saddle

Fix the boundary family

\[
 n=4N,\qquad K=66N,\qquad B=118N,
\]

and write `r=n-k`.  Apart from a common factor, the unsigned one-particle
defect weight is

\[
 u_N(r)={4N\choose r}^2(66N)^{\underline{4N-r}}(114N+r).
\]

Its exact adjacent ratio is

\[
 q_N(r)={u_N(r+1)\over u_N(r)}
 ={(4N-r)^2\over(r+1)^2(62N+r+1)}
  {114N+r+1\over114N+r}.                                 \tag{1.1}
\]

Every factor in (1.1) is decreasing in `r`, so `q_N(r)` is strictly
decreasing and the unsigned weight has a unique peak (up to a possible
two-point tie).  Uniformly for `r=O(sqrt(N))`,

\[
 q_N(r)={8N\over31(r+1)^2}
 \left(1+O\left({r+1\over N}\right)\right).              \tag{1.2}
\]

Consequently the peak satisfies

\[
 r_* =\sqrt{{8N\over31}}+O(1).                            \tag{1.3}
\]

Summing `log q_N` around the crossing also gives, for bounded real `y`,

\[
 \log{u_N(r_*+yN^{1/4})\over u_N(r_*)}
 =-{y^2\over\sqrt{8/31}}+O(N^{-1/4}),                    \tag{1.4}
\]

with the integer arguments rounded.  Thus the local absolute width is
`N^(1/4)`.  Equations (1.1)--(1.4) are ordinary real Laplace information;
they do not by themselves control the alternating sum.

## 2. The exact leading Schur model

Put

\[
 a={8\over31},\qquad t=aN.
\]

Keeping only the leading Pochhammer scale in the endpoint-defect Schur
sum gives

\[
 \mathcal B_4(t)=
 \sum_{\ell(\lambda)\le4}{(-t)^{|\lambda|}\over h_\lambda^2}.    \tag{2.1}
\]

Gessel's Schur--Bessel identity gives the exact equality

\[
 \mathcal B_4(t)=
 \det\left(J_{i-j}(2\sqrt t)\right)_{0\le i,j<4}.          \tag{2.2}
\]

This identity is exact for the model (2.1), not yet an asymptotic
theorem for the finite-`N` arithmetic sum.

Let `x=2 sqrt(t)`, `A=J_0(x)`, and `D=J_1(x)`.  Bessel recurrence reduces
the determinant to

\[
 \boxed{
 \mathcal B_4(t)={16\over x^4}
 \left(\left[x(A^2+D^2)-2AD\right]^2+D^4\right)>0.}       \tag{2.3}
\]

The strict sign follows because `J_0` and `J_1` have no common positive
zero.  Standard fixed-order Bessel asymptotics then give

\[
 \mathcal B_4(t)\sim {64\over\pi^2x^4}
 ={4\over\pi^2t^2}.                                      \tag{2.4}
\]

Thus the first Bessel model has a fixed positive fourth-order sign; it
does not have the oscillatory sign of a single `J_0`.

## 3. Why termwise convergence is insufficient

The exact single-defect ratio relative to `r=0` contains

\[
 {(-4N)_r^2\over(r!)^2(62N+1)_r}{(114N+1)_r\over(114N)_r}.
\]

After extracting `t_N^r/(r!)^2`, where

\[
 t_N={(4N)^2\over62N+1},
\]

its logarithm has the uniform expansion for `r=O(sqrt(N))`

\[
 -\left({1\over4N}+{1\over2(62N+1)}\right)r(r-1)
 +O\left({r^3\over N^2}+{r\over N}\right).               \tag{3.1}
\]

The quadratic coefficient is `a/N+O(N^-2)`.  Since the saddle has
`r^2 asymp N`, (3.1) contributes an order-one exponential.  Therefore
one cannot prove finite-`N` convergence by replacing every coefficient
with `t^r/(r!)^2(1+o(1))` and summing absolutely.  The alternating sum is
much smaller than its absolute mass.

## 4. Formal complex-saddle prediction

At the two Bessel saddles `r approximately plus-or-minus i sqrt(t)`, the quadratic
correction in (3.1) formally contributes `exp(a^2)` per particle.  For
four particles this suggests

\[
 S_N\stackrel{formal}{\sim}
 e^{4a^2}\mathcal B_4(aN)
 \sim {4e^{4a^2}\over\pi^2a^2}{1\over N^2}.               \tag{4.1}
\]

Numerically,

\[
 {4e^{4a^2}\over\pi^2a^2}=7.9431910737\ldots.            \tag{4.2}
\]

Here `S_N` denotes the exact signed `d=4` Cauchy--Binet sum divided by
its signed top-endpoint summand.  Formula (4.1) is a formal saddle
prediction, not a proved asymptotic.

Exact integer evaluation gives:

| `N` | `N^2 S_N` |
|---:|---:|
| 5 | 9.9613281589 |
| 10 | 11.2802904953 |
| 20 | 6.3667402256 |
| 50 | 7.6838069166 |
| 100 | 8.0217203173 |
| 200 | 7.4832348262 |
| 500 | 7.9836035186 |
| 1000 | 7.9788959965 |
| 2000 | 7.7749378158 |

The data support positivity and the scale `N^-2`, with a slowly
oscillating correction around (4.2), but they are not a sign proof.

## 5. Precise missing theorem

What is still absent is a discrete complex-saddle estimate for the full
four-particle sum, with all Pochhammer corrections retained, proving

\[
 S_N={4e^{4a^2}\over\pi^2a^2}N^{-2}+o(N^{-2})             \tag{5.1}
\]

or at least a positive lower bound of order `N^-2` for every
`N>=N_0`.  The error must be controlled after cancellation; an absolute
tail estimate at the real peak is exponentially too crude.

Until (5.1), or a comparable Riemann--Hilbert/multiple-orthogonal
estimate, is proved, this route supplies a positive limiting model and
a credible constant but not the requested reduction to finitely many
`N`.

Run

    python tools/check-note1979-d4-bessel-saddle.py

