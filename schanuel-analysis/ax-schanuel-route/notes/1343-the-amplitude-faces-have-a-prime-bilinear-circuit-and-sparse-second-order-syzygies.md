# The amplitude faces have a prime bilinear circuit and sparse second-order syzygies

## 1. Four exact coordinates

Put

\[
 A=y(1+x),\qquad C={1+x\over y},\qquad
 X=xy,\qquad Y={x\over y}.                       \tag{1.1}
\]

Direct multiplication gives

\[
 \boxed{AY=CX},\qquad
 \boxed{AC-2CX+XY-1=0}.                          \tag{1.2}
\]

These are not merely two relations contained in the kernel.  They generate
the complete prime circuit ideal of the parametrized surface.  Indeed, set

\[
 p=A-X,\qquad q=C-Y.
\]

Modulo (1.2),

\[
 pq-1=(AC-2CX+XY-1)-(AY-CX)=0,\qquad
 pY-qX=AY-CX=0.                                  \tag{1.3}
\]

Thus `q=p^{-1}` and `X=p^2Y`.  Conversely

\[
 A=p+p^2Y,qquad C=p^{-1}+Y,qquad X=p^2Y          \tag{1.4}
\]

satisfy (1.2).  Hence

\[
 {\bf Q}[A,C,X,Y]/(AY-CX,AC-2CX+XY-1)
 \simeq {\bf Q}[p,p^{-1},Y],                    \tag{1.5}
\]

so the ideal is a prime complete intersection.  Under the original
parametrization, `p=y`.

## 2. Sparse amplitude syzygies

Let `F_(i,j)=A^iC^j`; the common exponential/Newton factor may be appended
to every term below.  The first circuit relation gives

\[
 \boxed{YF_{i+1,j}=XF_{i,j+1}}.                  \tag{2.1}
\]

Since `(C-Y)^2=C/A`, one also has

\[
 \boxed{
 F_{i,j+2}-2YF_{i,j+1}+Y^2F_{i,j}-F_{i-1,j+1}=0.} \tag{2.2}
\]

Reflection, using `(A-X)^2=A/C`, gives

\[
 \boxed{
 F_{i+2,j}-2XF_{i+1,j}+X^2F_{i,j}-F_{i+1,j-1}=0.} \tag{2.3}
\]

The parity vectors of Notes 1024 and 1341 are simply the two-channel
polynomial representation of these scalar identities.  Their adjacent
Casoratian `(1-(XY)^(-1))^(i+j)` is the norm of the same circuit over the
quadratic parity cover.

## 3. The L=5 penultimate face

For the target face `(5,4)`, the module Groebner calculation returns the
literal specializations

\[
 \begin{aligned}
 F_{5,4}&=F_{4,3}-Y^2F_{5,2}+2YF_{5,3},\\
 YF_{5,4}&=XF_{4,5},\\
 X F_{5,4}&=(Y-XY^2)F_{5,2}+2XYF_{5,3}.
 \end{aligned}                                   \tag{3.1}
\]

The third line follows from the first two circuit recurrences; it is useful
because it displays both logarithmic directions simultaneously.  All faces
on the right occur before `(5,4)` in the lex amplitude filtration.

Therefore the infinite coefficient module contains no new generator at
`(5,4)`.  Its audited modular rank increment 118, rather than 121, is a
truncation effect if the observed kernel lifts to characteristic zero:
in Newton variables

\[
 U=e^X-1,\qquad V=e^Y-1,
\]

the coefficients `X,Y` in (3.1) become the infinite Toeplitz series
`log(1+U),log(1+V)`.  Restricting every source packet to `0<=a,b<B` while
retaining rows through `Q_L-1` creates a Hermite--Pade boundary problem.

## 4. A failed shortcut and the corrected target

If one additionally imposes `U^B=V^B=0`, the model becomes too small: for
`L>=2` the penultimate packet is already zero in the quotient by earlier
faces.  It therefore cannot distinguish the modular ranks 118 and 121.  The tails of
the two logarithms up to global order `Q_L=Theta(L^2)` are essential.

The remaining local statement is now precise:

> **FILTERED LOG-TOEPLITZ CIRCUIT EXACTNESS.**  Apply the two sparse circuit
> recurrences (2.1)--(2.3) with `X=log(1+U)` and `Y=log(1+V)` to the
> `B` by `B` Newton packets, but measure their remainders on the actual two
> central Ferrers row boards through order `Q_L-1`.  The endpoint remainder
> has the explicit multilevel tower profile, and its maximal minors are the
> Ferrers log-power Wronskians of Notes 1290--1292.

This formulation explains simultaneously why the raw kernel is dense, why
Newtonization alone does not localize it, and why interpolation determinants
are the correct final algebraic input.

This does not contradict root Note 1032.  The prime ideal (1.2) is the
untruncated amplitude circuit in coefficient coordinates; the finite
central source kernel is still not an ideal.  Passing to the finite source
box must retain the Ferrers row/channel state and the logarithmic exit
terms.  In the language of Note 1032, (2.1)--(2.3) provide generators for
the required presentation module, not an ordinary Groebner ideal inside
the source box.

## 5. Verification

Run

```text
python tools/check-amplitude-circuit-syzygies.py --maximum 8
python tools/check-amplitude-pascal-casoratian.py --maximum 500
```

The first checker constructs the cleared two-channel polynomial generators
and verifies (2.1)--(2.3) in every legal index of the requested degrees.
The second verifies the norm/Casoratian identity.
