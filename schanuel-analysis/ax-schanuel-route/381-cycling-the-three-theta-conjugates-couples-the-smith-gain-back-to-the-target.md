# Cycling the three theta conjugates couples the Smith gain back to the target

## Why one fixed theta factor split

For \(L_0=2X-Y\), the three cusp values are

\[
(2,1,-1).
\]

Thus one cusp direction is doubled and the other two are units. Note 380
shows that repeating this same factor leaves the target in the unimodular
rank-two summand.

The deck group of \(X(2)\) permutes the three cusps. Therefore the GRH
multilevel prescription suggests changing the doubled direction from stage
to stage instead of repeating one split map.

## The three conjugate factors

Take the orbit

\[
L_0=2X-Y,\qquad
L_1=X+Y,\qquad
L_2=2Y-X.
\]

In the integral cusp-evaluation basis

\[
(U,S,W)=
\big(P(1,0),P(1,1),P(0,1)\big),
\]

their multiplication matrices are diagonal:

\[
\begin{aligned}
D_0&=\operatorname{diag}(2,1,-1),\\
D_1&=\operatorname{diag}(1,2,1),\\
D_2&=\operatorname{diag}(-1,1,2).
\end{aligned}
\]

Each has Smith form \((1,1,2)\), but the nonunit direction is different.
Their product is

\[
Q=L_0L_1L_2
=-2X^3+3X^2Y+3XY^2-2Y^3
\]

and

\[
D_Q=D_2D_1D_0
=\operatorname{diag}(-2,2,-2).
\]

Consequently

\[
\operatorname{SNF}(D_Q)=(2,2,2).
\]

The three separate factors have become a scalar factor two on the entire
boundary lattice, up to signs. There is no longer a unimodular
target-containing complement.

## Action on the two target directions

In cusp-evaluation coordinates the primitive directions of Note 378 are

\[
\epsilon_0=(0,1,-1),\qquad
\epsilon_1=(0,1,1).
\]

They satisfy

\[
D_Q\epsilon_0=2\epsilon_1,\qquad
D_Q\epsilon_1=2\epsilon_0.
\]

Thus one three-stage cycle contributes a genuine factor two while toggling
the parity class of the weight. Two cycles return the same direction:

\[
D_Q^2\epsilon_i=4\epsilon_i.
\]

At the special Eisenstein vectors,

\[
\boxed{
N_{k+6}Q\widetilde G_k
\equiv2N_k\widetilde G_{k+6}\pmod F.
}
\]

The large Bernoulli numerator ratio still telescopes, but a residual factor
two survives each three-stage cycle.

All matrix, polynomial, Smith, and quotient identities through weight 74
are checked in check-three-conjugate-theta-cycle.py.

**THEOREM.** Alternating the three deck-conjugate theta factors removes
the integral direct-sum obstruction of Note 380. The composite has a
nonunit factor on every boundary direction, including the exact
target-containing directions.

## What this does and does not achieve

This is the first explicit level-four multistage carrier satisfying both:

1. finite Smith gain grows with the number of stages;
2. the gain acts nontrivially on the target boundary line.

It closely matches the role of changing intermediate carriers in the GRH
theta tower. Repeating one map failed; cycling conjugate maps succeeds.

But on the bare cusp-evaluation metric,

\[
D_Q=2\cdot\operatorname{diag}(-1,1,-1).
\]

Its archimedean singular values are all exactly two. The finite index
\(2^3\) and the archimedean determinant \(2^3\) therefore give a
product-formula equality with zero Hadamard defect. Iterating this diagonal
boundary model alone yields no contradiction.

Moreover, multiplication by \(Q\) raises modular weight. A proof still
needs an exact ordered-period return showing that Brown's length-two
Eisenstein coordinate carrying \(\Phi(2A^2-AB)\) is acted on by this same
cycle. A boundary calculation cannot substitute for that period identity.

**LIVE TARGET.** Lift the three-conjugate cycle from cusp coordinates to
the ordered Eisenstein-Iwasawa/Brown period object. The decisive test is
whether the returned two-level exterior class has a positive Gram defect
after the scalar factor two is removed. If the normalized return is
orthogonal, the cycle is neutral; if it is a strict contraction on the
same integral determinant line, it supplies the first genuine GRH-style
residual inequality.
