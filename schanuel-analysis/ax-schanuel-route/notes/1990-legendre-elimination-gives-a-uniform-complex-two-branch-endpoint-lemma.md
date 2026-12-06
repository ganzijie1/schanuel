# Note 1990. Legendre elimination gives a uniform complex two-branch endpoint lemma

## 1. Exact elimination of the inner circle

Write `L_n` for the Legendre polynomial, and retain

\[
 n=4N,\qquad L=62N+1,\qquad R=62N.
\]

The elementary identity

\[
 \sum_{r=0}^n\binom nr^2y^r
 =(1-y)^nL_n\!\left({1+y\over1-y}\right)              \tag{1.1}
\]

gives, with `y=-1/u`,

\[
 \boxed{
 P_n(-1/u)=(1+u^{-1})^nL_n\!\left({u-1\over u+1}\right).} \tag{1.2}
\]

Consequently Note 1989's exact double circle is already the single outer
circle

\[
 F_N(-1)={\Gamma(L)\over2\pi i}\oint_{|u|=R}
 e^uu^{-L}(1+u^{-1})^nL_n\!\left({u-1\over u+1}\right)du. \tag{1.3}
\]

If `q=u^(-1/2)` on the central outer arc, then

\[
 \cos\theta={u-1\over u+1},\qquad
 \tan(\theta/2)=q.                                      \tag{1.4}
\]

Thus `theta=2 arctan(q)`, `theta asymp N^(-1/2)`, but
`n theta asymp sqrt(N)`.

## 2. Why the published Hilb and Mehler--Heine statements do not close it

Frenzen--Wong's theorem and explicit error bounds are stated for real
`theta` in a subinterval of `[0,pi)`.  They do not state uniformity after
the complex displacement needed here.  Szego's Mehler--Heine theorem is
uniform for `z=n theta` in a bounded complex set, whereas here

\[
 |n\theta|\asymp\sqrt N,\qquad
 |\Im(n\theta)|=O(\log N)                               \tag{2.1}
\]

on Note 1989's core arc.  Neither theorem can therefore be cited as the
complex estimate required here.

References:

- C. L. Frenzen and R. Wong, *A uniform asymptotic expansion of the Jacobi
  polynomials with error bounds*, Canad. J. Math. 37 (1985), 979--1007,
  [paper](https://doi.org/10.4153/CJM-1985-053-5).
- G. Szego, *Orthogonal Polynomials*, Theorem 8.1.1,
  [scan](https://people.math.osu.edu/nevai.1/SZEGO/szego%3Dszego1975%3Dops%3DOCR.pdf#page=201).

The needed estimate is instead proved directly below.

## 3. Exact Laplace integral and exact endpoint data

Analytic continuation of Laplace's Legendre integral, followed by (1.2),
gives the polynomial identity

\[
 \boxed{
 P_n(-q^2)={1\over\pi}\int_0^\pi
       (1-q^2+2iq\cos\phi)^n\,d\phi.}                  \tag{3.1}
\]

Indeed

\[
 1-q^2+2iq\cos\phi
 =(1+iqe^{i\phi})(1+iqe^{-i\phi}).                     \tag{3.2}
\]

Put

\[
 h_q(\phi)=\log(1-q^2+2iq\cos\phi),\qquad
 \lambda=n|q|={4\over\sqrt{62}}\sqrt N.               \tag{3.3}
\]

There are exactly two endpoint saddles.  Their exact values and Hessians
are

\[
 \begin{array}{c|c|c}
 \phi& e^{nh_q(\phi)}&nh_q''(\phi)\\ \hline
 0&(1+iq)^{2n}&-2inq/(1+iq)^2\\
 \pi&(1-iq)^{2n}& 2inq/(1-iq)^2.
 \end{array}                                             \tag{3.4}
\]

## 4. Uniform complex endpoint lemma on the whole core arc

Let

\[
 u=Re^{i\vartheta},\qquad
 |\vartheta|\le N^{-1/2}\log N,\qquad
 q=R^{-1/2}e^{-i\vartheta/2}.                            \tag{4.1}
\]

Define the two branches

\[
 B_+(q)={(1+iq)^{2n+1}\over2\sqrt{\pi i n q}},\qquad
 B_-(q)={(1-iq)^{2n+1}\over2\sqrt{-\pi i n q}},         \tag{4.2}
\]

with square roots continued from positive real `q`, and let

\[
 D={q\over2}{d\over dq}.
\]

**Lemma.**  For every fixed `0<=j<=6`, there are constants `C_j,N_j`
such that throughout (4.1), for `N>=N_j`,

\[
 \left|D^j\{P_n(-q^2)-B_+(q)-B_-(q)\}\right|
 \le C_j\lambda^{j-3/2}
 \left(|1+iq|^{2n+1}+|1-iq|^{2n+1}\right).              \tag{4.3}
\]

In particular this is a branchwise relative `O(lambda^(-1))` expansion;
it makes no relative assertion at zeros caused by cancellation of the two
branches.

### Proof with an explicit contour

Take `delta=lambda^(-2/5)`.  Since the integrand in (3.1) is entire and
`2pi`-periodic in `phi`, deform `[0,pi]` to:

1. `phi=e^(-i*pi/4)t`, `0<=t<=delta`, from the saddle at zero;
2. a connector in the lower half-plane;
3. `phi=pi-e^(i*pi/4)t`, `delta>=t>=0`, into the saddle at `pi`.

Take the connector explicitly as `phi=x-i eta`, where
`eta=delta/sqrt(2)` and `eta<=x<=pi-eta`.  Uniformly in `phi`,

\[
 nh_q(\phi)=2inq\cos\phi+nq^2\cos(2\phi)+O(n|q|^3).     \tag{4.4}
\]

Writing `q=|q|e^(i tau)`, the real part of the leading term on the
connector is

\[
 -2\lambda\{\cos\tau\sin x\sinh\eta
             +\sin\tau\cos x\cosh\eta\}.
\]

Since `sin x>=2 eta/pi`, `n|q|^2=O(1)`, and
`lambda |tau|=O(log N)=o(lambda^(1/5))`, comparison with the larger endpoint
value gives

\[
 \Re\{n h_q(\phi)-\max(n\Re h_q(0),n\Re h_q(\pi))\}
 \le-c\lambda\delta^2=-c\lambda^{1/5}.                 \tag{4.5}
\]

For the first endpoint, Taylor's theorem on the fixed analytic disk
`|phi|<=2delta` gives

\[
 nh_q(\phi)=2n\log(1+iq)
 -{inq\over(1+iq)^2}\phi^2+O(\lambda|\phi|^4),          \tag{4.6}
\]

uniformly in (4.1).  Odd Taylor terms vanish.  On
`phi=e^(-i*pi/4)t`, the quadratic has real part at most `-c lambda t^2`.
After `x=sqrt(lambda)t`, the quartic remainder is `O(x^4/lambda)`.
Splitting at `x=lambda^(1/20)` and using the Gaussian majorant gives
the first term in (4.2), with error

\[
 C\lambda^{-3/2}|1+iq|^{2n+1}.                          \tag{4.7}
\]

The same calculation on the `pi` ray gives the second branch and its
corresponding bound.  The omitted ray tails and the connector satisfy the
stronger exponential estimate (4.5).

Finally, differentiate (3.1) before deforming.  Each application of `D`
inserts a polynomial in the first `j` logarithmic derivatives of the
integrand.  On `x=sqrt(lambda)t` that polynomial is bounded by
`C_j lambda^j(1+x)^(2j)`.  The same Gaussian majorant therefore multiplies
(4.7) by at most `C_j lambda^j`, proving (4.3).  Here `delta` is fixed from
`N` (equivalently from the fixed circle radius), not varied with `q` when
differentiating.  The contour and all bounds
are uniform for `j<=6`.  This proves the lemma.

## 5. The seven moments become one-circle, two-branch integrals

Because `y=-q^2`,

\[
 y{d\over dy}={q\over2}{d\over dq}=D.                  \tag{5.1}
\]

Thus every moment required in Note 1980 has the exact one-circle form

\[
 (z\partial_z)^jF_N(-1)
 ={\Gamma(L)\over2\pi i}\oint_{|u|=R}
 e^uu^{-L}D^jP_n(-q^2)\,du,\qquad j=0,\ldots,6.         \tag{5.2}
\]

On the core arc, (4.3) replaces the Legendre factor by `D^j(B_++B_-)`
with a simultaneous explicit error.  This is the desired reduction to a
single outer Gaussian variable, while retaining both conjugate branches.

## 6. What this does and does not finish

The inner-circle problem is closed on the Note 1989 core domain, including
all six Euler derivatives.  The two branches must now be inserted together
into the four-by-four determinant before truncation: separately choosing a
dominant branch would destroy the cancellation structure on the real ray.

This note does **not** yet prove that (4.3), after the outer Gaussian
integration and the determinant cancellation, is small enough to preserve
the positive `N^(-2)` term.  That requires a determinant-first outer
expansion to sufficiently high order.

Run

    python tools/check-note1990-legendre-endpoints.py
