# The cubic letter alone eliminates both remaining small pairs

## A common four-punctured upper domain

Both remaining candidates

\[
(d,e)=(1,3),\qquad (d,e)=(2,3)
\]

contain the three punctures of

\[
Y_3(z)=\log(1+2z^3).
\]

Let

\[
r=2^{-1/3},
\qquad
a=re^{i\pi/3},\quad b=-r,\quad c=re^{-i\pi/3}.
\]

Removing all other punctures enlarges either analytic domain to

\[
U_3=\mathbb P^1\setminus\{a,b,c,\infty\}.
\]

By monotonicity of the hyperbolic metric, the conformal radius of either
full packet at zero is at most (R_{U_3}(0)).

## Equianharmonic normalization

The affine map

\[
t=\frac{z-a}{b-a}
\]

sends the punctures to (0,1,\lambda,\infty), with

\[
\lambda=\frac12+\frac{\sqrt3}{2}i.
\]

This is Bogo's equianharmonic exceptional surface, whose exact accessory
parameter is

\[
\rho_F=\frac{3+i\sqrt3}{6}.
\]

The center (z=0) maps to

\[
t_c=\frac12+\frac{i}{2\sqrt3}.
\]

Using the invariant Hermitian form of the exact Heun monodromy and
continuing the normalized fundamental matrix from
((1+\lambda)/2) to (t_c) gives

\[
R_{U_3}(0)=1.8684376937\ldots
\]

and

\[
L_3:=\log R_{U_3}(0)=0.6251026238\ldots.
\]

The common-invariant singular residual is (5.8\cdot10^{-12}).  As in
Note 360, this is a stable numerical computation rather than an interval
certificate.

## Comparison with the exact prime layers

For ((1,3)), Note 358 gives

\[
\tau^{(F)}_{1,3}\geq1+\frac14=\frac54.
\]

For ((2,3)), it gives

\[
\tau^{(F)}_{2,3}\geq\frac12+\frac15=\frac7{10}.
\]

Both exceed the analytic upper bound:

\[
0.6251026238\ldots
<\frac7{10}<\frac54.
\]

The narrower margin is

\[
\frac7{10}-L_3=0.0748973762\ldots,
\]

still ten orders of magnitude larger than the observed numerical
variation.  Adding the other letter's punctures decreases the conformal
radius, while artificial integration and differential closure increase
the arithmetic cost.

**COMPUTATIONAL BARRIER.**  All three small coprime asymmetric candidates
((1,2),(1,3),(2,3)) are eliminated already by product-only prime layers
and four-punctured analytic upper domains.  The apparent coefficient
sparsity in Note 358 is overwhelmed by the hyperbolic cost of the roots of
the higher-power letter.

The equianharmonic computation is reproduced by
`compute-cubic-letter-radius.py`.
