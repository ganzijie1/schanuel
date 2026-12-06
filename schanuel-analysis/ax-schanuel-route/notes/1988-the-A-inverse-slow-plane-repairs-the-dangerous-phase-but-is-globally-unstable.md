# Note 1988. The `A^-1` slow plane repairs the dangerous phase but is globally unstable

## 1. One more term of the noncommutative factorization

Keep the notation of Note 1986:

\[
 L=\theta^3+(A-1+z)\theta^2-2nz\theta+n^2z,
 \qquad n={2\over31}(A-1),
\]

and formally write

\[
 L=(\theta+p)(\theta^2+a\theta+b).
\]

Solving the three coefficient equations through the next order gives

\[
 p=A+p_0+{p_1\over A}+{p_2\over A^2}+O(A^{-3}),
\]

where

\[
 p_2(z)={4z(45064998z^2+76396617z+923521)\over887503681}. \tag{1.1}
\]

Consequently, at `z=1`,

\[
 a=-{128\over961}+{270600\over923521A}+O(A^{-2}),       \tag{1.2}
\]

\[
 b=\rho_N-{4356\over923521}
       +{18384432\over887503681A}+O(A^{-2}),             \tag{1.3}
\]

with `rho_N=16N^2/A`.  Notice that the raw coefficient of `A^-1` in
`b` is `22078516/887503681`; subtracting the `4/(961A)` already contained
in `rho_N` gives the coefficient in (1.3).

Define the `A^-1` slow plane by

\[
 X_2=-a^{[1]}X_1-b^{[1]}X_0,                             \tag{1.4}
\]

where `a^[1],b^[1]` are the displayed truncations in (1.2)--(1.3).

## 2. It really repairs the counterexamples from Note 1986

For the two exact narrow-window hits, the normalized transverse residual

\[
 R_N^{[1]}/X_0=X_2/X_0+a^{[1]}X_1/X_0+b^{[1]}
\]

drops to

\[
 |R_{3184}^{[1]}/X_0|=7.32\ldots\,10^{-13},\qquad
 |R_{4317}^{[1]}/X_0|=3.98\ldots\,10^{-13}.              \tag{2.1}
\]

The projected fourth Hankel determinants become positive:

\[
 Q_{3184}(\hbox{plane }[1])=2.4133\ldots\,10^{11},
\]

\[
 Q_{4317}(\hbox{plane }[1])=8.1538\ldots\,10^{11},       \tag{2.2}
\]

very close to the actual positive values in Note 1986.  The checker proves
the two signs and rational residual bounds by exact integer arithmetic.
Thus the extra term is not cosmetic: it is exactly at the scale selected by
the near-degenerate determinant in that phase.

## 3. But this is another no-go, not a uniform certificate

The repair in Section 2 is phase-local.  At each of

\[
                    N=10,20,50,100,1000,                 \tag{3.1}
\]

the exact fourth Hankel determinant is positive, but substitution of the
actual `X_0,X_1` into the `A^-1` plane (1.4) gives a *negative* determinant.
The checker verifies all ten signs exactly.  In the same examples the state
residual satisfies the already strong bound

\[
                    |R_N^{[1]}/X_0|<10^{-5}.              \tag{3.2}
\]

Hence neither a small relative state residual nor one more formal order
controls the Hankel sign.  A wider numerical scan shows the same behavior
is typical rather than exceptional, but the five exact examples already
disprove the proposed proof principle.

The mechanism is structural.  A fourth Hankel determinant vanishes on
rank-three moment data.  Its first nonzero value therefore lives several
orders below the individual ODE state, and the determinant can amplify the
first omitted, phase-dependent correction.  Approximating `X_2` first and
only then applying the quartic loses precisely the cancellation that must be
controlled.  Increasing the slow-plane truncation to any fixed order is not
by itself a remedy.

## 4. The corrected target is the complete Hankel invariant

The object to expand is directly

\[
 \mathcal H_N=
 \det\!\left((1+\theta/D)\theta^{i+j}h_N(1)
       \right)_{0\le i,j<4},\qquad D=114N,                \tag{4.1}
\]

with a common amplitude and phase retained across all seven moments.  Note
1980 supplies the right leading normal form.  For

\[
 F(x)=J_0(2\sqrt x),\qquad G=\theta F,
\]

its fourth Euler-Hankel determinant is the exact sum of squares

\[
 x^2\{4x(xF^2+FG+G^2)^2+G^4\}.                           \tag{4.2}
\]

The viable analytic route is therefore:

1. construct a phase-consistent expansion of all seven entries in (4.1),
   including the common amplitude correction;
2. perform the determinant cancellation symbolically before estimating the
   remainder;
3. reduce the first surviving term to the Bessel SOS (4.2), or a perturbed
   SOS with an explicit uniform lower bound; and
4. bound the determinant-level remainder relative to that lower bound,
   treating the finite initial range by the existing exact arithmetic.

This replaces the false state-first approximation by an invariant-first
expansion.  The missing theorem is now a uniform determinant-level WKB
remainder estimate; (1.1)--(1.3) remain useful input to that expansion, but
their plane is not itself a positivity certificate.

Run

    python tools/check-note1988-finite-slow-plane-instability.py

