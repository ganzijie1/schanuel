# The first asymmetric packet is hyperbolically too small

## Normalized four-punctured sphere

For

\[
F_{1,2}(z)=\log(1+z)\log(1+2z^2),
\]

the genuine punctures are

\[
-1,\qquad \frac{i}{\sqrt2},\qquad -\frac{i}{\sqrt2},\qquad \infty.
\]

The affine coordinate

\[
t=\frac{z+1}{1+i/\sqrt2}
\]

sends them to (0,1,\lambda,\infty), where

\[
\lambda=\frac{1-i/\sqrt2}{1+i/\sqrt2}
=\frac13-\frac{2\sqrt2}{3}i.
\]

The target point (z=0) becomes

\[
t_0=\frac{1+\lambda}{2}
=\frac23-\frac{\sqrt2}{3}i.
\]

## Heun uniformization

Put (P(t)=t(t-1)(t-\lambda)).  The uniformizing equation has the
Heun form

\[
y''+\frac{P'}P y'+\frac{t-\rho}{P}y=0.
\]

The Fuchsian value (\rho_F) was found by continuing from the symmetric
surface

\[
\lambda_0=\frac{1-i\sqrt3}{2},
\qquad
\rho_F(\lambda_0)=\frac{3-i\sqrt3}{6}.
\]

At every continuation step, the three finite-puncture monodromy matrices
were required to preserve one Hermitian form (H) of signature ((1,1)).
This avoids choosing a particular disk or half-plane coordinate.

If (v=(y_1,y_2)) and (W=y_1y_2'-y_1'y_2), the conformal radius in the
(t)-coordinate is

\[
R_t(t_0)=
\frac{|v(t_0)^*H v(t_0)|}
{\sqrt{-\det H}\,|W(t_0)|}.
\]

The fundamental matrix was normalized to the identity at (t_0), so
(v(t_0)=(1,0)) and (W(t_0)=1).

## Numerical result and checks

The computation gives

\[
\rho_F=
0.4419237888-0.3124873078i
\]

and

\[
R_t(t_0)=1.7186565984\ldots.
\]

Since (|dt/dz|=\sqrt{2/3}),

\[
R_{1,2}(0)=\sqrt{\frac32}R_t(t_0)
=2.1049158546\ldots,
\]

hence

\[
L_{1,2}:=\log R_{1,2}(0)
=0.7442754923\ldots.
\]

The calculation was repeated with loop radii equal to (0.10,0.14,0.18)
times the minimum puncture separation and with five and eight deformation
steps.  The values of (R_{1,2}(0)) agreed within (6\cdot10^{-11}), while
the normalized common-invariant residual was between (10^{-12}) and
(5\cdot10^{-12}).  The exact symmetric starting value also passed the
same test.  This is a stable numerical computation, not yet an interval
certificate.

## Arithmetic comparison

Note 358 proves that the product coefficients alone have mandatory
odd-prime denominator rate

\[
\tau^{(F)}_{1,2}\geq
1+\frac13=\frac43.
\]

Thus already

\[
L_{1,2}=0.744275\ldots < \frac43.
\]

The deficit is about (0.58906), much larger than the numerical
uncertainty.  Artificial integration, differential closure, and the full
vector packet can only add arithmetic cost.

**COMPUTATIONAL BARRIER.**  The first asymmetric power packet is not
viable in the holonomy/overconvergence method.  Its extra punctures reduce
the true conformal radius much more than coefficient sparsity reduces the
prime-layer cost.

The computation is implemented in `compute-four-puncture-radius.py`.
