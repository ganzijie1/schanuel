# Note 1989. A compact double circle replaces the growing Rice line

## 1. Reciprocal Gamma gives an exact compact contour

Retain

\[
 n=4N,\qquad L=62N+1,\qquad R=L-1=62N,
\]

and define

\[
 P_n(y)=\sum_{r=0}^n{n\choose r}^2y^r.
\]

Coefficient extraction from `exp(u)` gives, for every `z` and every
positively oriented circle `|u|=rho>0`,

\[
 \boxed{
 F_N(z)={\Gamma(L)\over2\pi i}
 \oint_{|u|=\rho}e^u u^{-L}P_n(z/u)\,du.}                \tag{1.1}
\]

Indeed the `r`-th term extracts `u^(L+r-1)` from `exp(u)` and therefore
contributes

\[
 {\Gamma(L)\over\Gamma(L+r)}{n\choose r}^2z^r
 ={\binom nr^2\over(L)_r}z^r.
\]

Unlike the invalid infinite Rice line, (1.1) is a compact Cauchy
integral and has no growth at infinity.

## 2. The exact double-circle formula

The binomial square has the constant-term representation, valid on every
positively oriented circle `|w|=eta>0`,

\[
 P_n(y)={1\over2\pi i}\oint
 (1+w)^n(1+y/w)^n{dw\over w}.                            \tag{2.1}
\]

For the saddle scaling used below, make the specific choices

\[
 u=Re^{i\theta},\qquad w=R^{-1/2}e^{i\phi}.
\]

At `z=-1`, equations (1.1)--(2.1) become

\[
 \boxed{
 F_N(-1)={\Gamma(L)R^{1-L}\over(2\pi)^2}
 \int_{-\pi}^{\pi}\int_{-\pi}^{\pi}
 \mathcal I_N(\theta,\phi)\,d\phi\,d\theta,}            \tag{2.2}
\]

where

\[
 \mathcal I_N=
 e^{Re^{i\theta}-iR\theta}
 (1+R^{-1/2}e^{i\phi})^n
 (1-R^{-1/2}e^{-i(\theta+\phi)})^n.                      \tag{2.3}
\]

Thus (2.2) is exact, not a saddle approximation.  Both angular integrals
run over `[-pi,pi]` with endpoints identified, and both circles are
positively oriented.  All contours are compact and all powers are
polynomials.  The Euler
derivatives `theta_z^j`, `j<=6`, may be passed under the integrals; they
only insert a rational polynomial amplitude of size `O(n^j)` and do not
alter the phase geometry.

## 3. A rigorous outer-tail bound

For every `u` on the selected outer circle `|u|=R`,

\[
 |P_n(-1/u)|
 \le\sum_{r=0}^n{n\choose r}^2R^{-r}
 \le\sum_{r\ge0}{(n^2/R)^r\over(r!)^2}
 \le e^{2n/\sqrt R}.                                    \tag{3.1}
\]

For `0<=j<=6`, coefficientwise Euler differentiation gives the explicit
bound

\[
 |(z\partial_z)^jP_n(-1/u)|\le n^j e^{2n/\sqrt R},       \tag{3.2}
\]

because `r^j<=n^j` on the finite sum.  Also
`1-cos(theta)>=2 theta^2/pi^2` for `|theta|<=pi`.  Normalize
each moment by removing the common positive factor
`Gamma(L) R^(1-L) e^R`.  Then the absolute contribution of

\[
 |\theta|\ge N^{-1/4}                                    \tag{3.3}
\]

to every one of the seven moments is bounded by

\[
 n^j\exp\left[
 -{2R\over\pi^2}N^{-1/2}+{2n\over\sqrt R}\right]
 \le n^je^{-c_0\sqrt N},                                \tag{3.4}
\]

because

\[
 c_0={124\over\pi^2}-{8\over\sqrt{62}}>11.             \tag{3.5}
\]

There is no hidden `j`-dependent exponential constant; the only loss is
the displayed `n^j`.  Thus one complete part of the global gate is already rigorous: no
outer-circle endpoint or remote arc competes with the central saddles.

## 4. The two inner stationary points

Put

\[
 \varepsilon=R^{-1/2},\qquad
 \lambda={n\over\sqrt R},\qquad
 \psi=\phi+{\theta\over2}.
\]

Uniformly in the central outer arc, expansion of the two logarithms in
(2.3) gives

\[
\begin{split}
 &n\log(1+\varepsilon e^{i\phi})
 +n\log(1-\varepsilon e^{-i(\theta+\phi)})\\
 &\quad=2i\lambda e^{-i\theta/2}\sin\psi
 -{n\over R}e^{-i\theta}\cos(2\psi)+O(N^{-1/2}).         \tag{4.1}
\end{split}

The leading inner phase has exactly two nondegenerate stationary points

\[
 \psi_\pm=\pm{\pi\over2},
 \qquad
 \phi_\pm=\pm{\pi\over2}-{\theta\over2}.                \tag{4.2}

Its stationary width is `lambda^(-1/2) asymp N^(-1/4)`.  This also shows
why an absolute inner-tail estimate is the wrong tool: at `theta=0` the
leading inner exponent is purely imaginary.  The nonstationary inner
arcs must be removed by integration by parts, not by taking absolute
values.

## 5. The joint saddles and the formal correction factor

At `psi=sigma*pi/2`, `sigma=plus-or-minus1`, the real part of the joint exponent is

\[
 -{R\theta^2\over2}+\sigma\lambda\theta+{n\over R}
 +O(R|\theta|^3+N^{-1/2}).                               \tag{5.1}
\]

Hence the two real torus saddles occur at

\[
 \theta_\sigma=\sigma{\lambda\over R}+O(N^{-1})
 =\sigma{n\over R^{3/2}}+O(N^{-1}),                      \tag{5.2}
\]

with

\[
 u_\sigma=Re^{i\theta_\sigma}
 =R+\sigma i{n\over\sqrt R}+O(1).                       \tag{5.3}
\]

These are the compact-contour versions of the conjugate Rice saddles.
At either saddle the two order-one real corrections are

\[
 {n\over R}+{\lambda^2\over2R}
 ={4\over62}+{1\over2}\left({4\over62}\right)^2
 ={64\over961}=\left({8\over31}\right)^2.               \tag{5.4}
\]

Thus the factor `exp((8/31)^2)` per particle found formally in Note 1979
is now explained by two explicit pieces: the quadratic inner logarithm
and the displacement of the outer Gaussian saddle.

## 6. Candidate path partition (not yet a completed estimate)

No contour at infinity is needed.  Partition the compact torus as follows.

1. **Remote outer arcs:** `|theta|>=N^(-1/4)`.  Equation (3.4) gives an
   exponentially small bound.
2. **Intermediate outer arcs:**
   `N^(-1/2) log N<=|theta|<N^(-1/4)`.  First apply uniform two-point
   stationary phase in `phi`; the resulting branches have real exponent
   at most `-cR theta^2+C lambda |theta|`, hence are
   `exp(-c log^2 N)` after the lower cutoff.
3. **Core outer arc:** `|theta|<N^(-1/2) log N`.  Split the inner circle
   into the two windows
   `|psi-sigma*pi/2|<=N^(-1/4) log N` and their complement.
4. **Inner nonstationary arcs:** repeated periodic integration by parts
   in `phi` gives any required inverse power, uniformly on the core.
5. **Two anisotropic saddle boxes:** use
   `theta-theta_sigma=O(N^-1/2)` and
   `psi-sigma*pi/2=O(N^-1/4)`.  Taylor expansion through the orders stated
   in Note 1980 gives all seven moments with a simultaneous remainder.

This only specifies a compact candidate path, with both widths and all
transition regions identified.  **It does not prove the estimates in
regions 2--5.**  In particular, uniform two-point stationary phase,
repeated integration by parts, and simultaneous six-derivative remainders
remain target lemmas.  The remaining work is quantitative stationary-phase
bookkeeping in precisely those regions.  It no longer requires inventing a
decaying infinite Rice line.

## 7. Two rigorously excluded deformations

1. The infinite vertical Rice line is excluded by the
   `exp(3*pi*|y|/2)` growth proved in Note 1980.
2. Discarding the inner nonstationary circle by absolute value is also
   invalid: at `theta=0`, the leading inner exponent in (4.1) is
   `2i lambda sin(phi)`, whose modulus is one everywhere.  Cancellation
   there is stationary phase, not decay.

Run

    python tools/check-note1989-compact-double-circle.py
