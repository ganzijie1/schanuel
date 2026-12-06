# Note 1994. An independent generating-parameter calculation recovers the outer quadratic jet

## 1. General outer scaling

This note independently checks the algebraic coefficient in Note 1993 by
using one generating parameter for all seven moments.  It does not provide
a second proof of that note's uniform contour remainder.

Let

\[
 \alpha={n\over R},\qquad \epsilon=R^{-1/2},\qquad
 \lambda={n\over\sqrt R}={\alpha\over\epsilon},
 \qquad z=e^{\tau/2}.                                  \tag{1.1}
\]

On the outer circle put

\[
 u=Re^{i\epsilon s},\qquad
 q=\epsilon z e^{-i\epsilon s/2}.                      \tag{1.2}
\]

Differentiation in `tau` is exactly the Euler operation on the inner
argument:

\[
 {d\over d\tau}={q\over2}{d\over dq}.                  \tag{1.3}
\]

Thus one branch integral as a function of `tau` generates all seven
moments simultaneously.

## 2. Insert the corrected Legendre branch before integrating

Use

\[
 B_\sigma(q)={(1+\sigma iq)^{2n+1}
  \over2\sqrt{\sigma\pi i n q}},\qquad \sigma=\pm1,
\]

and the first endpoint correction from Note 1993.  At the order needed
here,

\[
 \kappa_\sigma(q)=-{\sigma i\epsilon\over16\alpha z}
 +O(\epsilon^2).                                       \tag{2.1}
\]

After removal of the common outer normalization, the exponent expansions
are

\[
 R(e^{i\epsilon s}-1-i\epsilon s)
 =-{s^2\over2}-{i\epsilon s^3\over6}+O(\epsilon^2),    \tag{2.2}
\]

and

\[
\begin{split}
 &(2n+1)\log(1+\sigma iq)\\
 &=2\sigma i\lambda z+\sigma\alpha zs+\alpha z^2\\
 &\quad+\epsilon\left(
 -{\sigma i\alpha z s^2\over4}-i\alpha z^2s
 -{2\sigma i\alpha z^3\over3}+\sigma iz\right)
 +O(\epsilon^2).                                      \tag{2.3}
\end{split}
\]

The square-root amplitude contributes

\[
 q^{-1/2}=\epsilon^{-1/2}z^{-1/2}
 (1+i\epsilon s/4+O(\epsilon^2)).                      \tag{2.4}
\]

Consequently the complete relative first-order polynomial before the
outer Gaussian integration is

\[
\begin{split}
 P_\sigma(s,z)={}&-{is^3\over6}
 -{\sigma i\alpha z s^2\over4}-i\alpha z^2s
 -{2\sigma i\alpha z^3\over3}+\sigma iz\\
 &+{is\over4}-{\sigma i\over16\alpha z}.              \tag{2.5}
\end{split}
\]

## 3. The outer Gaussian can be averaged exactly

The leading weight is a unit-variance Gaussian with mean

\[
 \mu_\sigma=\sigma\alpha z.                            \tag{3.1}
\]

Using its first three moments gives

\[
 \mathbb E P_\sigma=\sigma iK_\alpha(z),               \tag{3.2}
\]

where

\[
 \boxed{
 K_\alpha(z)=
 -{5\alpha^3z^3\over12}-\alpha^2z^3-{2\alpha z^3\over3}
 -{\alpha z\over2}+z-{1\over16\alpha z}.}             \tag{3.3}
\]

Completing the square also adds `alpha^2 z^2/2`.  Therefore, up to a
`tau`-independent nonzero normalization, the integrated branch has the
formal expansion

\[
 \boxed{
 J_\sigma(\tau)=z^{-1/2}
 e^{2\sigma i\lambda z+(\alpha+\alpha^2/2)z^2}
 \left[1+{\alpha\sigma i\over\lambda}K_\alpha(z)
 +O(\lambda^{-2})\right].}                             \tag{3.4}
\]

Equation (3.4) is the requested common generating function.  The checker
derives (3.3) from (2.5), rather than entering the averaged answer by hand.

## 4. All seven moments have the same quadratic jet

Put

\[
 \beta=\alpha+{\alpha^2\over2},\qquad
 a={d\over d\tau}\log(z^{-1/2}e^{\beta z^2})\bigg|_{0}
 =\beta-{1\over4}.                                     \tag{4.1}
\]

At one power below the leading `lambda^j`, differentiating (3.4) has only
three possibilities: select the scalar correction, differentiate the
amplitude once, or merge two derivatives on the phase.  Hence

\[
 {J_\sigma^{(j)}(0)\over
  J_\sigma^{(0)}(0)(\sigma i\lambda)^j}
 =1+{\sigma i\over\lambda}\left[
 \alpha K_\alpha(1)-aj-{j(j-1)\over4}
\right]
 +O(\lambda^{-2}).                                     \tag{4.2}
\]

Writing

\[
 A_j(\alpha)=1-{7\alpha\over6}-\alpha^2
 -{5\alpha^3\over12}-{j\alpha\over2},                \tag{4.3}
\]

\[
 B_j(\alpha)=j(\alpha-1/4)+{j(j-1)\over4}+{1\over16}, \tag{4.4}
\]

the bracket in (4.2) is identically

\[
                \alpha A_j(\alpha)-B_j(\alpha).        \tag{4.5}
\]

This exactly reproduces Note 1993 by an independent route.

The endpoint dressing `(1+theta/D)` adds
`sigma i lambda^2/D` only to the constant part of the bracket at this
order.  It does not change the second finite difference in `j`.  For all
`j=0,...,4`, that difference is

\[
 \Delta_j^2\{hbox{first correction}\}=-{\sigma i\over2}.
\]

Therefore the quadratic coefficient is

\[
 \boxed{c_+=-{i\over4},\qquad c_-={i\over4}},           \tag{4.6}
\]

independently of `alpha`.  The remaining coefficients may, and do, depend
on `alpha`, but they are constant or linear in `j` and disappear from the
first Hankel invariant by Note 1991.

## 5. Status of the calculation

The Taylor algebra, Gaussian averaging, seven-moment coefficient, and its
agreement with Note 1993 are exact symbolic identities.  This note alone
does **not** justify the `O(lambda^-2)` in (3.4) uniformly on the deformed
outer contour: that requires Gaussian majorants, transition bounds, and
control of differentiated remainders.  Those analytic claims belong to
Note 1993 and the remaining intermediate-arc work.  Accordingly, Note
1994 is an independent coefficient audit, not an additional all-scale
positivity theorem.

Run

    python tools/check-note1994-outer-gaussian-first-correction.py
