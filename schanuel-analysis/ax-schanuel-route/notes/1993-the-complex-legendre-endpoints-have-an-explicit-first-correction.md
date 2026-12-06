# Note 1993. The complex Legendre endpoints have an explicit first correction

## 1. Setup

Use Note 1990's notation, but keep the scaling general.  Let `n,R` tend to
infinity with

\[
 q=u^{-1/2},\quad \rho={n\over R},\quad
 \lambda={n\over\sqrt R},
 \quad D={q\over2}{d\over dq},
 \quad \sigma\in\{+1,-1\},                              \tag{1.1}
\]

and define

\[
 B_\sigma(q)={(1+\sigma iq)^{2n+1}
  \over2\sqrt{\sigma\pi i n q}},\qquad
 s_\sigma=\sigma i n q.                                 \tag{1.2}
\]

where

\[
 0<\rho\le\rho_1,\qquad \lambda\longrightarrow\infty.   \tag{1.3}
\]

In particular, `rho` is allowed to tend to zero; no positive lower bound
is assumed.  The square roots are continued from positive real `q`.  Use
the core domain

\[
 u=Re^{i\vartheta},\qquad
 |\vartheta|\le R^{-1/2}\log\lambda.                    \tag{1.4}
\]

The original defect ray is the specialization `R=62N`, `n=4N`,
`rho=2/31`; for this fixed slope, (1.4) is equivalent up to constants to
Note 1990's original logarithmic core.

## 2. The first endpoint correction before Euler differentiation

At the endpoint `phi=0`, writing

\[
 h_q(\phi)=h_q(0)+a_{2,+}\phi^2+a_{4,+}\phi^4+O(q\phi^6),
\]

gives exactly

\[
 a_{2,+}=-{iq\over(1+iq)^2},\qquad
 a_{4,+}=-{iq(q^2+4iq-1)\over12(1+iq)^4}.               \tag{2.1}
\]

The normalized fourth Gaussian moment is `3/(4(-na_2)^2)`.  Hence

\[
 {3a_{4,+}\over4na_{2,+}^2}
 ={i(q^2+4iq-1)\over16nq}.                              \tag{2.2}
\]

Equivalently, for the actual derivatives `h_2=h_q''(0)` and
`h_4=h_q^(4)(0)`,

\[
 h_4=-h_2-3h_2^2,\qquad
 {h_4\over8nh_2^2}={i(q^2+4iq-1)\over16nq}.             \tag{2.3}
\]

The `phi=pi` calculation is its conjugate-sign companion.  Put

\[
 \boxed{
 \kappa_\sigma(q)
 = {\sigma i(q^2-1)\over16nq}-{1\over4n}
 = {\sigma i(q^2+4\sigma iq-1)\over16nq}.}              \tag{2.4}
\]

Then the two endpoint contributions through relative order `1/lambda`
are `B_sigma(1+kappa_sigma)`.

## 3. Uniform second-order remainder, including all seven moments

**Proposition.**  For every fixed `0<=j<=6`, there are constants
`C_j,lambda_j` such that throughout (1.3)--(1.4), for
`lambda>=lambda_j`,

\[
 \boxed{
 \left|D^jP_n(-q^2)-
 \sum_{\sigma=\pm1}D^j\{B_\sigma(1+\kappa_\sigma)\}\right|
 \le C_j\lambda^{j-5/2}
 \sum_{\sigma=\pm1}|1+\sigma iq|^{2n+1}.}               \tag{3.1}
\]

Thus the remainder is branchwise relative `O(lambda^(-2))`.  As in Note
1990, no relative assertion is made after the two branches cancel.

### Proof

Use exactly the deformed contour of Note 1990, with
`delta=lambda^(-2/5)`.  At either endpoint the phase is even and, on the
fixed analytic disk,

\[
 nh_q(\phi)=nh_q(\phi_\sigma)+na_{2,\sigma}\phi^2
 +na_{4,\sigma}\phi^4+O(\lambda|\phi|^6).               \tag{3.2}
\]

After `x=sqrt(lambda) phi`, the quartic term is `O(x^4/lambda)`.
Keeping it once gives (2.2).  Its square and the sixth-order phase term
are both bounded by an integrable Gaussian times
`C(1+x)^12/lambda^2`.  The eighth and higher terms are smaller on the
local ray.  The ray tail and lower connector retain Note 1990's stronger
`exp(-c lambda^(1/5))` bound.

For `D^j`, differentiate the exact integral before deformation.  The
inserted amplitude is a polynomial in at most six logarithmic derivatives,
bounded after scaling by `C_j lambda^j(1+x)^(2j)`.  Expanding this amplitude
together with the quartic exponential through relative order `1/lambda`
gives exactly `D^j{B_sigma(1+kappa_sigma)}`.  All discarded terms have a
Gaussian majorant

\[
 C_j\lambda^{j-2}(1+x)^{12+2j}e^{-c x^2}.
\]

The leading half-Gaussian contributes `lambda^(-1/2)`, proving (3.1).
All constants are uniform because
`lambda |arg q|=O(rho log lambda)=O(log lambda)` and the
connector loss `c lambda^(1/5)` dominates that quantity.

## 4. An explicit relative coefficient for each `j`

Define the bounded exact quantity

\[
 c_\sigma(q)=
 {nq^2+\sigma iq/2\over1+\sigma iq}-{1\over4}.           \tag{4.1}
\]

Direct logarithmic differentiation gives

\[
 D\log B_\sigma=s_\sigma+c_\sigma(q).                  \tag{4.2}
\]

Also

\[
 \kappa_\sigma={1\over16s_\sigma}+O(\lambda^{-2}),
 \qquad D^m\kappa_\sigma=
 {\sigma i\over16n\,2^m}
 \begin{cases}
 q-q^{-1},&m\text{ even},\\
 q+q^{-1},&m\text{ odd},
 \end{cases}                                            \tag{4.3}
\]

for `m>=1`; the constant `-1/(4n)` occurs only when `m=0`.
Induction with `D s_sigma=s_sigma/2` now yields, uniformly for
`j=0,...,6`,

\[
 \boxed{
 D^j\{B_\sigma(1+\kappa_\sigma)\}
 =B_\sigma s_\sigma^j
 \left[1+{C_{\sigma,j}(q)\over s_\sigma}
 +O_j(\lambda^{-2})\right],}                            \tag{4.4}
\]

where the requested explicit coefficient is

\[
 \boxed{
 C_{\sigma,j}(q)=j c_\sigma(q)+{j(j-1)\over4}+{1\over16}.} \tag{4.5}
\]

Keeping `c_sigma(q)` rather than replacing it by its limit is important:
on the logarithmic core, replacing it too early would introduce a spurious
`log(N)/lambda^2` remainder.

## 5. Combination with the first outer-Gaussian correction

This combination is most transparent before integration.  Set

\[
 \rho={n\over R},\qquad
 \epsilon=R^{-1/2},\qquad x=\sqrt R\,\vartheta.          \tag{5.1}
\]

After removing the branch's constant oscillatory phase, the leading outer
weight is

\[
 \exp(-x^2/2+\sigma\rho x).                              \tag{5.2}
\]

For the `j`-th moment, expansion of the exact outer factor
`exp(R e^(i vartheta)-iR vartheta) B_sigma s_sigma^j`
gives

\[
 1+\epsilon G_{\sigma,j}(x)+O_j(\epsilon^2(1+|x|)^6),   \tag{5.3}
\]

where

\[
 G_{\sigma,j}(x)=i\left[
 -{\rho\sigma x^2\over4}-{2\rho\sigma\over3}
 -\rho x+\sigma-{x^3\over6}+{x\over4}-{jx\over2}
 \right].                                               \tag{5.4}
\]

Meanwhile (4.4) contributes, to this order,

\[
 {C_{\sigma,j}(q)\over s_\sigma}
 =-\epsilon\,{\sigma i\over\rho}
 \left[j\left(\rho-{1\over4}\right)
       +{j(j-1)\over4}+{1\over16}\right]+O_j(\epsilon^2(1+|x|)). \tag{5.5}
\]

Therefore the first combined correction is the **sum** of (5.4) and
(5.5); their product is second order.  Gaussian averaging with mean
`sigma rho` and variance one gives the scalar first correction

\[
 \boxed{
 i\sigma\epsilon\left[
 1-{7\rho\over6}-\rho^2-{5\rho^3\over12}-{j\rho\over2}
 -{1\over\rho}\left{
 j\left(\rho-{1\over4}\right)+{j(j-1)\over4}+{1\over16}
 \right}\right].}                                     \tag{5.6}
\]

Formula (5.6) is branchwise.  The two branch phases must still be assembled
inside the seven-moment determinant.

The apparent `1/rho` singularity in (5.6) is removable.  Since
`epsilon=rho/lambda`, define

\[
 A_j(\rho)=1-{7\rho\over6}-\rho^2-{5\rho^3\over12}
            -{j\rho\over2},
 \qquad
 B_j(\rho)=j\left(\rho-{1\over4}\right)
            +{j(j-1)\over4}+{1\over16}.                 \tag{5.7}
\]

Then (5.6) is exactly

\[
 {i\sigma\over\lambda}\{\rho A_j(\rho)-B_j(\rho)\}.   \tag{5.8}
\]

The polynomial in braces is uniformly bounded for
`0<=rho<=rho_1`, including at `rho=0`.  Thus the seven first corrections
are uniformly `O(lambda^(-1))` even when `rho` tends to zero.

### Integrated Gaussian remainder

The pointwise remainder in (5.3) can be taken as

\[
 C_j\epsilon^2(1+|x|)^{12}e^{-x^2/2+\sigma\rho x}
\]

on `|x|<=log lambda`, after increasing the constant.  Completing the square
gives an integrable majorant independent of `R` and `j<=6`.  Extending the
truncated Gaussian model from this interval to the full real line adds only
`O(exp(-c log^2 lambda))`; this statement is about the model tail, not yet
the original intermediate outer arc.
The outer Taylor remainder is `O(epsilon^2)`, the endpoint remainder in
(3.1) is `O(lambda^(-2))`, and their cross term is
`O(epsilon/lambda)`.  Since `epsilon=rho/lambda` and `rho<=rho_1`, all
three are uniformly `O(lambda^(-2))`.  Thus all seven integrated branch
moments have the simultaneous relative second-order remainder required by
the determinant template, uniformly down to `rho=0`.

## 6. The local core closes the Note 1991 algebraic gate

Let `t` be Note 1991's Bessel variable.  On the boundary ray,

\[
 t={n\over\sqrt{R+1}},\qquad
 {1\over t}={1\over\lambda}\{1+O(\epsilon^2)\}.          \tag{6.1}
\]

The only quadratic term in `j` in (5.8) is

\[
 {i\sigma\over\lambda}\left[-{j(j-1)\over4}\right].
\]

After (6.1), its `j^2/t` coefficient is therefore

\[
 \boxed{c_\sigma=-{\sigma i\over4},\qquad
 c_+c_-={1\over16}.}                                    \tag{6.2}
\]

All other terms in (5.6) are constant or linear in `j`.  The endpoint
dressing `(1+theta/D)` from Note 1991 likewise changes only the constant
and linear jet and has a simultaneous second-order remainder.  Hence the
phase-free Hankel identity of Note 1991 applies to the **local core**:

\[
 1024c_+c_-=64.                                         \tag{6.3}
\]

For the defect boundary `n=4N`, `R=62N`, the local core contribution has
therefore rigorously obtained the positive coefficient `64`, with the
seven-moment relative remainder required by the symbolic determinant
lemma.

## 7. What genuinely remains

This does not yet prove the full finite-`N` determinant positive.  The
remaining analytic work is now outside the local two-saddle box:

1. prove a uniform bound for the intermediate outer arc and the
   core-tail transition strong enough after the four-by-four cancellation;
2. splice those bounds to Note 1989's already rigorous remote-arc estimate;
3. close the remaining finite range by exact arithmetic.

The inner endpoint, local outer Gaussian, seven-moment second-order
remainder (uniform also for `rho->0` with `lambda->infinity`), and the
boundary-ray coefficient `64` are no longer missing parts of the gate.
No all-`N` determinant positivity claim is made here.

Run

    python tools/check-note1993-legendre-first-correction.py
