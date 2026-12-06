# Bost--Charles convexity cannot break the logarithmic calibration

## The convexity numerators for ranks three and four

Fix any admissible analytic map \(\varphi\), and write

\[
L=\log|\varphi'(0)|,
\qquad
T=\widehat T(1,\varphi),
\qquad
S=\int_0^1 A(r,\varphi)^2\,\frac{dr}{r}.
\]

The continuous Bost--Charles convexity theorem has numerator

\[
N_m=T-\frac{S}{m}
\]

for an \(m\)-dimensional function packet.  Consequently

\[
N_4-N_3=\frac{S}{12}\geq0.
\]

The same monotonicity holds for every discrete collection of radii,
because its saving is also a nonnegative quadratic expression divided by
\(m\).

## Calibration remains in force

Apply the convexity theorem first to the known independent triple

\[
1,\quad L_2,\quad L_3.
\]

Its denominator cost is

\[
\tau_3=\frac89.
\]

Since its actual dimension is three, the theorem forces

\[
N_3\geq3\left(L-\frac89\right).
\]

For the four-function target packet, even grant the optimistic direct
prime-layer cost

\[
\tau_4=\frac{59}{48}
\]

from note 338.  A contradiction would require

\[
N_4<4\left(L-\frac{59}{48}\right).
\]

But \(N_4\geq N_3\), so the two inequalities again require

\[
3\left(L-\frac89\right)
<4\left(L-\frac{59}{48}\right),
\]

equivalently

\[
L>\frac94.
\]

The exact universal-cover maximum is only

\[
L_{\max}=1.47633596597362\ldots<\frac94.
\]

Thus every discrete or continuous Bost--Charles convexity correction
retains the calibration obstruction.

## The sharper three-column encoding does not help

If one assumes the direct upper denominator profile

\[
[1,\ldots,n],\qquad
[1,\ldots,n/2],\qquad
[1,\ldots,n/3]
\]

for \(J_q\), then the four-function cost is

\[
\tau_4=\frac{125}{96}>\frac{59}{48}.
\]

This only decreases \(L-\tau_4\), so the preceding impossibility becomes
strictly stronger.

## Consequence

**THEOREM.**  Neither the discrete nor continuous Bost--Charles
convexity theorem can prove the irrationality of
\((\log2)(\log3)\) from the direct artificial-cusp packet.  Its
quadratic saving is smaller at rank four than at rank three, while the
known logarithmic triple already calibrates the analytic numerator from
below.

**BARRIER.**  Optimizing subradii or numerically evaluating
\(\widehat T(r,\varphi)\) cannot change this conclusion.

**TARGET.**  The only remaining CDT-style refinement is one whose
Euclidean metric depends on the denominator filtration itself, such as
the full-convexity/high-dimensional construction.  It must assign a
different metric to the depth-three extension \(J_q\); any theorem with a
common characteristic \(T-S/m\) is excluded.

