# Note 1986. The first corrected slow plane reverses all five quartic coefficients

## 1. Formally split off the fast `2F2` branch

The finite hypergeometric operator from Note 1983 is

\[
 L=\theta^3+(A-1+z)\theta^2-2nz\theta+n^2z,
 \qquad n={2\over31}(A-1).                       \tag{1.1}
\]

Seek a noncommutative formal factorization

\[
 L=(\theta+p(z))(\theta^2+a(z)\theta+b(z)).      \tag{1.2}
\]

Since `theta c=c theta+theta(c)`, coefficient comparison gives

\[
 a+p=A-1+z,                                      \tag{1.3}
\]

\[
 \theta a+b+pa=-2nz,                             \tag{1.4}
\]

\[
 \theta b+pb=n^2z.                               \tag{1.5}
\]

The first-order factor is the fast branch.  Write

\[
 p=A+p_0+{p_1\over A}+O(A^{-2}).                 \tag{1.6}
\]

Solving (1.3)--(1.5) order by order gives

\[
 p_0={1089\over961}z-1,                          \tag{1.7}
\]

\[
 p_1=-{132z(1089z+961)\over923521}.              \tag{1.8}
\]

Consequently, at `z=1`, the slow second-order factor begins with

\[
 a=-{128\over961}+O(A^{-1}),                     \tag{1.9}
\]

\[
 b={4A\over961}-{12044\over923521}+O(A^{-1}).   \tag{1.10}
\]

Since

\[
 \rho_N={16N^2\over62N+1}
 ={4(A-1)^2\over961A},
\]

the constant-accurate form of (1.10) is

\[
 b=\rho_N-{4356\over923521}+O(A^{-1}).           \tag{1.11}
\]

The raw Bessel plane omitted both the `a theta` term and the constant in
`b`.

## 2. Restrict the exact finite quartic to the corrected plane

Let `Q_N(X_0,X_1,X_2)` be the exact ternary quartic obtained from the
finite ODE in Note 1983.  Define

\[
 a_0=-{128\over961},\qquad
 b_0=\rho_N-{4356\over923521}.                   \tag{2.1}
\]

The first corrected slow plane is

\[
 X_2=-a_0X_1-b_0X_0.                             \tag{2.2}
\]

Write its binary restriction as

\[
 Q_N(X_0,X_1,-a_0X_1-b_0X_0)
 =\sum_{k=0}^4d_k(N)X_0^{4-k}X_1^k.              \tag{2.3}
\]

Exact symbolic factorization proves

\[
 \boxed{d_k(N)>0\qquad(0\le k\le4,\ N\ge1).}   \tag{2.4}
\]

For every `k`, the denominator of `d_k` is positive and its numerator,
after `N=j+1`, has only strictly positive coefficients.  The accompanying
checker verifies all five full polynomials, not just a finite scan.

This is a complete reversal of Note 1983: on the uncorrected plane all five
coefficients are negative.  Thus the first `O(1)` correction to the slow
factor is exactly of the size that decides the fourth-Hankel sign after its
leading rank cancellations.

In particular, the corrected-plane quartic is strictly positive whenever
`X_0` and `X_1` have the same sign.

## 3. Why this is not yet the finite proof

Positive coefficients do not make a binary quartic positive for opposite
signs.  Numerically it has two small negative real roots.  As `N` grows,
the dangerous interval for

\[
 u={X_1\over X_0}
\]

stabilizes near

\[
 -0.07062<u<-0.05608.                            \tag{3.1}
\]

The actual terminating solution also has a nonzero slow-plane residual

\[
 R_N=X_2+a_0X_1+b_0X_0.                          \tag{3.2}
\]

The proposed avoidance statement is false.  Two exact counterexamples are

\[
 N=3184,\qquad u_N=-0.05891371534859056\ldots,
\]

and

\[
 N=4317,\qquad u_N=-0.05898370258\ldots.          \tag{3.3}
\]

In both cases an integer computation certifies the rational enclosure

\[
             -{59\over1000}<u_N<-{58\over1000},  \tag{3.4}
\]

which lies strictly in (3.1).  There is no numerical-tail issue here.  If
`C=(A)_n`, the coefficient of `z^r` in `C h_N` is the integer

\[
 T_r=(-1)^r{n\choose r}^2(A+r)_{n-r},             \tag{3.5}
\]

and the checker sums `T_r,rT_r,r^2T_r` exactly.  It then uses the finite
ODE to produce all moments through order seven by integer arithmetic.

The failure is sharper than merely entering the root interval.  At these
two scales one obtains respectively

\[
 {R_N\over X_0}=-1.7488420\ldots\,10^{-8},\qquad
 {R_N\over X_0}=-1.28221\ldots\,10^{-8}.          \tag{3.6}
\]

Nevertheless this tiny transverse displacement reverses the determinant:

\[
\begin{array}{c|cc}
N&Q_N(\hbox{actual state})&Q_N(\hbox{constant-accurate plane})\\ \hline
3184& 2.41008\ldots\,10^{11}&-7.40348\ldots\,10^{12}\\
4317& 8.14566\ldots\,10^{11}&-2.54879\ldots\,10^{13}.
\end{array}                                      \tag{3.7}
\]

The checker proves the signs in (3.7) exactly (the displayed magnitudes
are high-precision decimal evaluations).  Thus the determinant is so
degenerate near this phase that an `O(10^-8)` state error can change its
sign.

and its residual is already tiny.  These observations are evidence, not a
uniform theorem.

Consequently, avoiding the two-root interval is not a valid remaining gate,
and the constant-accurate slow plane is not a stable sign certificate.  The
next calculation must retain at least the `A^-1` slow-factor correction and
control its transverse residual jointly with the phase.  More fundamentally,
because a Hankel determinant detects errors far below the scale visible in
the state itself, any finite slow-plane truncation must be audited against
the exact quartic; it cannot be promoted to a proof solely from a small
relative residual.

Run

    python tools/check-note1986-corrected-slow-plane.py
