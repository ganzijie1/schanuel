# Note 1980. The finite `2F2` needs a new two-saddle Rice estimate

## 1. The exact scalar kernel and its six-jet requirement

For the boundary family put

\[
 n=4N,\qquad L=62N+1,\qquad b=114N,
\]

and use endpoint defects `r=n-k`.  The scalar defect kernel is

\[
 F_N(z)={}_2F_2\!\left(
 \begin{matrix}-n,-n\\1,L\end{matrix};z\right)
 =\sum_{r=0}^n {\binom nr^2\over(L)_r}z^r.                \tag{1.1}
\]

The Euler endpoint correction is exactly

\[
 G_N(z)=\left(1+{\theta\over b}\right)F_N(z).             \tag{1.2}
\]

After translating `k=n-r`, the `d=4` Hankel determinant only needs

\[
 M_j=(\theta^jG_N)(-1),\qquad 0\le j\le6.                \tag{1.3}
\]

Thus the analytic problem is a uniform six-jet expansion, not merely a
pointwise leading term for one hypergeometric value.

## 2. Literature audit

The standard large-parameter results do not cover (1.1).

* [DLMF 16.11(iii)](https://dlmf.nist.gov/16.11.iii) records shifted
  positive parameters and the Fields--Luke polynomial family with the
  paired pattern `(-r,r+a)`.  Our two upper parameters are both `-4N`.
* Hang and Luo, [SIGMA 20 (2024), 074](https://www.emis.de/journals/SIGMA/2024/074/),
  prove complete `2F2` expansions when a large negative upper parameter
  is paired with a large negative lower parameter of the same slope.
  Their Theorems 4.3, 4.5, and 4.7 do not include two negative upper
  slopes and the positive lower slope `62N+1`.
* The general NIST/Knottnerus confluence expansions keep a fixed argument
  and fixed parameter differences.  Here the effective Bessel argument
  is `2 sqrt(8N/31)`, and the relevant summation indices grow like
  `sqrt(N)`.

None of these results supplies estimates uniform in a neighbourhood of
`z=-1` strong enough to differentiate six times.  Consequently there is
no directly applicable published theorem among these sources.

## 3. Exact Nörlund--Rice representation

Define the meromorphic continuation of the unsigned coefficient by

\[
 A_N(s)={\Gamma(n+1)^2\Gamma(L)\over
 \Gamma(s+1)^2\Gamma(n-s+1)^2\Gamma(L+s)}.                \tag{3.1}
\]

Residues of `pi/sin(pi s)` give the exact formula

\[
 \boxed{
 M_j={1\over2\pi i}\oint_{\mathcal C}
 {\pi\over\sin\pi s}A_N(s)\left(1+{s\over b}\right)s^j\,ds,}
 \qquad 0\le j\le6,                                     \tag{3.2}
\]

where `C` positively surrounds `0,1,...,n`.  Indeed the residue at `s=r`
is

\[
 (-1)^r{\binom nr^2\over(L)_r}\left(1+{r\over b}\right)r^j.
\]

This is a direct instance of the Rice method developed by Flajolet and
Sedgewick, [Theoretical Computer Science 144 (1995), 101--124](https://doi.org/10.1016/0304-3975(94)00281-M).
Unlike an absolute estimate of the discrete sum, (3.2) exposes the
complex cancellation geometrically.

One standard Rice shortcut is unavailable.  The closed contour in
(3.2) cannot simply be replaced by an infinite vertical line.  For
`s=c+iy` with fixed `-1<c<0`, Stirling's formula gives

\[
 \left|{\pi\over\sin\pi s}A_N(s)\right|
 =e^{(3\pi/2)|y|}|y|^{O_N(1)}.                            \tag{3.3}
\]

The three reciprocal-Gamma groups contribute `exp(5 pi |y|/2)`, while
the cosecant removes only `exp(pi |y|)`.  Thus the polynomial-growth
hypothesis used for the usual infinite-line Rice formula fails.  A valid
proof must deform the finite closed contour along decaying Gamma sectors,
or first derive a separately regularized Barnes/Hankel representation.

## 4. A rigorous local two-saddle lemma

In the upper and lower half-planes,

\[
 {\pi\over\sin\pi s}
 =\mp2\pi i\,e^{\pm i\pi s}
 \left(1+O(e^{-2\pi|\Im s|})\right).                     \tag{4.1}
\]

Let

\[
 \Phi_N(s)=\log A_N(s),\qquad
 \Psi_N^\pm(s)=\Phi_N(s)\pm i\pi s,
 \qquad a={8\over31},
\]

with conjugate logarithm branches near the two imaginary saddles.
Uniform Stirling and polygamma expansions prove the following local
statement.

> **Local saddle lemma.** For all sufficiently large `N`, each equation
> `(Psi_N^plus)'=0` in the upper saddle neighbourhood and
> `(Psi_N^minus)'=0` in the lower neighbourhood has one simple solution,
> and
> \[
> s_+=i\sqrt{{n^2\over L}}+\left(a^2-{1\over2}\right)
>      +O(N^{-1/2}),\qquad s_-=\overline{s_+},             \tag{4.2}
> \]
> \[
> (\Psi_N^+)''(s_+)={2i\over\sqrt{aN}}+O(N^{-1}),
> \qquad
> (\Psi_N^-)''(s_-)=\overline{(\Psi_N^+)''(s_+)},         \tag{4.3}
> \]
> and, for each fixed `m>=2`,
> \[
> |(\Psi_N^\pm)^{(m)}(s_\pm)|\le C_mN^{(1-m)/2}.          \tag{4.4}
> \]

For completeness, the saddle equation is

\[
 -2\psi(s+1)+2\psi(n-s+1)-\psi(L+s)\pm i\pi=0.           \tag{4.5}
\]

Insert `s=i sqrt(n^2/L)+c` and use
`psi(z+1)=log z+1/(2z)+O(z^-2)`.  The constant equation gives
`c=a^2-1/2`; Rouché's theorem on a fixed circle then gives uniqueness
and the `O(N^-1/2)` remainder.  Differentiated uniform Stirling estimates
give (4.3)--(4.4).  This proof is local and does not assume the missing
global contour deformation.

The Gaussian width from (4.3) is `N^(1/4)`, agreeing with the real
absolute-peak calculation, but now around the two complex saddles.
The factors `s^j`, `j<=6`, change only the local amplitudes and not the
saddles.

## 5. The exact global estimate still required

Let

\[
 \mathcal D_\pm={s:|s-s_\pm|\le N^{1/4}\log N}.
\]

The next theorem to prove is a contour deformation of (3.2) into two
steepest arcs through `D_+` and `D_-`, plus a remainder contour, satisfying

\[
 \Re\{\Psi_N^\pm(s)-\Psi_N^\pm(s_\pm)\}
 \le-c\min\left({|s-s_\pm|^2\over\sqrt N},\sqrt N\right)  \tag{5.1}
\]

on the corresponding nonlocal arcs.  The estimate must also exclude a
third saddle or an endpoint contribution of comparable size.  In view of
(3.3), these arcs cannot be replaced by an unqualified vertical contour;
their directions at infinity (or their finite closing pieces) are part of
the theorem.

A sufficient quantitative six-jet conclusion is the following.  If
`M_j^loc` denotes the two local Gaussian expansions with the phase
Taylor-expanded through quartic order, prove simultaneously for
`0<=j<=6` that

\[
 |M_j-M_j^{\rm loc}|
 \le C_j N^{j/2-1}(\log N)^C.                             \tag{5.2}
\]

Since `M_j` has natural size `N^(j/2-1/4)`, (5.2) is a relative
`O(N^-3/4 log^C N)` error, strictly smaller than the first
`N^-1/2` correction.

This strength is chosen for the determinant, not for cosmetic accuracy.
After row/column scaling, the leading `4 x 4` moment matrix has rank two;
the first correction has size `N^-1/2`, and the determinant first appears
quadratically at size `N^-1`.  An entrywise `o(N^-1/2)` error therefore
changes the normalized determinant by `o(N^-1)`, yielding

\[
 H_4=C_*N^4+o(N^4),\qquad
 S_N=C_*'N^{-2}+o(N^{-2}).                                \tag{5.3}
\]

The local Gaussian algebra predicts

\[
 C_*'={4e^{4a^2}\over\pi^2a^2}>0,                        \tag{5.4}
\]

but (5.4) becomes a theorem only after (5.1)--(5.2) are proved.

## 6. Precise status

The exact `2F2` reduction (1.1)--(1.3), the Rice integral (3.2), and the
local saddle lemma (4.2)--(4.4) are rigorous.  Existing large-parameter
hypergeometric theorems do not cover this slope pattern.  The remaining
obstacle is no longer an unspecified ``uniform asymptotic'': it is the
global steepest-contour inequality (5.1) and the simultaneous six-jet
remainder (5.2).  Proving those two estimates would give positivity for
all sufficiently large `N`, after which exact finite verification would
complete the boundary family.

Run

    python tools/check-note1980-finite-2f2-rice-saddles.py
