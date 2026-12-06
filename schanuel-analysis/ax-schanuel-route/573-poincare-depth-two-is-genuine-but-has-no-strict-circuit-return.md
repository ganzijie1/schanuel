# Poincare depth two is genuine but has no strict circuit return

## Status

`EXACT RETURN NO-GO` for the standard elliptic logarithm,
Eisenstein--Iwasawa, and Poincare-biextension operations. The Poincare source
really has a nonzero depth-two augmentation class, unlike the rank-four
Kummer connection of Note 571. Nevertheless every canonical return to the
fixed simple circuit residual falls into one of three cases:

1. a primitive/infinitesimal return kills `J^2`;
2. a multiplicative return sends `J^2` to the square of the residual ideal;
3. the biextension commutator is alternating and vanishes on the
   antidiagonal, same-normal circuit return.

Thus the open condition in Note 571 is not met by the existing elliptic
polylogarithm package. A framed contraction can turn Poincare curvature into
the circuit one-form on an analytic uniformizing cover, but that contraction
is precisely an additional coefficient map. Notes 518 and 553 show that no
algebraic integral version of it has been constructed.

## 1. The minimal depth-two connection

Let `X=E_12`, `Y=E_23`, and `Z=E_13`. Then

\[
 X^2=Y^2=YX=0,\qquad XY=Z,\qquad [X,Y]=Z,                    \tag{1.1}
\]

so the augmentation algebra `J=(X,Y,Z)` satisfies

\[
 J^2=\langle Z\rangle\ne0,\qquad J^3=0.                      \tag{1.2}
\]

The corresponding minimal connection is

\[
 A=\begin{pmatrix}
 0&\alpha&\gamma\\
 0&0&\beta\\
 0&0&0
 \end{pmatrix}.                                               \tag{1.3}
\]

For the convention `F=dA-A wedge A`, flatness is

\[
 d\alpha=d\beta=0,\qquad d\gamma=\alpha\wedge\beta.          \tag{1.4}
\]

For two loops with depth-one periods `(a,b)` and `(a',b')`, the central
part of their monodromy commutator is

\[
 (ab'-a'b)Z.                                                   \tag{1.5}
\]

Equations (1.2) and (1.5) are the exact sense in which a Poincare or
Heisenberg biextension has genuine depth two. The invariant is alternating:
it measures the oriented area of two independent depth-one directions, not
the repeated multiplicity of one normal equation.

## 2. The circuit specialization is the split case

On the defect-one circuit chart of Note 488, take

\[
 \alpha=dc,\qquad \beta=\omega=d\log y-dx,
 \qquad c\omega=0.                                            \tag{2.1}
\]

Differentiating the last identity gives

\[
 dc\wedge\omega=0.                                            \tag{2.2}
\]

Consequently the possible central curvature in (1.4) is zero. More
strongly, the algebraic gauge

\[
 \begin{pmatrix}1&-c&0\\0&I&0\\0&0&1\end{pmatrix}           \tag{2.3}
\]

kills the `dc` block and creates only the top-right block `c omega=0`.
Hence the circuit connection is isomorphic to

\[
 {\bf 1}\oplus K(\omega).                                    \tag{2.4}
\]

The formal matrix algebra containing (2.3) has a nonzero `E_13`, but the
pulled-back extension class and its central monodromy are zero. This
distinction prevents an ambient `J^2 != 0` from being mistaken for a
nonzero circuit return.

The branch-framed scalar `Q=c h`, with `dh=omega`, is not a counterexample:

\[
 dQ=dc\,h,\qquad d(dc\,h)=-dc\wedge\omega=0.                  \tag{2.5}
\]

It is the coboundary coordinate removed by (2.3), exactly as in Note 488.

## 3. The Poincare class survives before the circuit pullback

On a uniformizing cover of `E x E^vee`, write the elliptic coordinates as
`z,w`. A local Poincare potential has mixed curvature

\[
 dz\wedge dw.                                                  \tag{3.1}
\]

This class is genuine; it is not gauge-split on `E x E^vee`. Its lattice
monodromy has the alternating commutator (1.5). Thus ordinary Poincare
theory passes the source-side condition `J^2 != 0` left open in Note 571.

The same-minor identification of Note 553 uses the analytic substitution

\[
 z=-x,\qquad w=\log y,\qquad h=z+w=\log y-x.                  \tag{3.2}
\]

Then

\[
 dz\wedge dw=dz\wedge dh.                                    \tag{3.3}
\]

There are two different operations one might call a return. First, restrict
the biextension to the antidiagonal `h=0`. Its tangent directions satisfy
`dw=-dz`, so (3.1) restricts to zero. Equivalently, the antidiagonal lattice
is isotropic for (1.5): for `(a,b)=(a,-a)` and
`(a',b')=(a',-a')`, one has `ab'-a'b=0`.

Second, contract (3.3) with a chosen vector dual to `dz`. This produces
`dh`, hence the desired circuit normal form. But the vector, uniformizing
coordinates, and branch of `log y` are extra framing data. The contraction
is not restriction or a canonical morphism of the Poincare biextension. At
an ordinary prime it additionally requires the nonintegral formal map

\[
 x\longmapsto \lambda_E^{-1}(-x),                             \tag{3.4}
\]

whose unit tangent cannot exist integrally from the additive formal group
to a height-one elliptic formal group. Therefore the apparently positive
contraction is exactly the missing map of Notes 518 and 553, not a map
already contained in Poincare theory.

## 4. Augmentation trichotomy for the elliptic logarithm sheaf

Let `Lambda(H)` be the completed elliptic Iwasawa/logarithm sheaf and let
`J` be its augmentation ideal. Its augmentation filtration has

\[
 \operatorname {gr}_J^k\Lambda(H)\simeq
 \operatorname {TSym}^k H                                    \tag{4.1}
\]

in the standard divided-power normalization. In particular `J^2/J^3` is
genuinely nonzero. Let `r` denote a local generator of the simple circuit
residual ideal. Every standard way of lowering (4.1) to the primitive
circuit line has one of the following exact behaviours.

### 4.1 Primitive or Bockstein return

An infinitesimal return is a derivation at the augmentation:

\[
 \rho(ab)=\epsilon(a)\rho(b)+\epsilon(b)\rho(a).               \tag{4.2}
\]

For `a,b in J`, this gives

\[
 \rho(J^2)=0.                                                  \tag{4.3}
\]

This includes projection to `J/J^2`, the first moment, and the primitive
Bockstein channel. It recovers a first logarithmic normal but cannot return
a depth-two term.

### 4.2 Multiplicative return

If the return respects multiplication and sends `J` into `(r)`, then

\[
 \rho(J^2)\subset(r^2).                                       \tag{4.4}
\]

At the simple circuit point this is the Rees thickening classified in Note
569. Adding the original residual ideal collapses `(r,r^2)` back to `(r)`
and length one. It is not a second horizontal copy of the fixed quotient.

### 4.3 Biextension return

The primitive Poincare contraction of two degree-one directions factors
through their alternating tensor. Repeating the same circuit normal gives

\[
 v\wedge v=0.                                                  \tag{4.5}
\]

Using the symmetric product instead returns `r^2`, returning to (4.4).
Thus alternating and symmetric projections give respectively zero and a
residual power, never a new term proportional to `r`.

This trichotomy is basis-free. A general linear functional on `J^2/J^3`
could be declared to have value `r`, but it is not supplied by the
augmentation Hopf structure, multiplication, polarization, or Poincare
commutator. Declaring it is precisely to postulate the strict coefficient
correspondence being sought.

## 5. Why Eisenstein--Iwasawa moments do not lower the depth

Kings's Eisenstein--Iwasawa class and its moment maps provide integral
classes in all the graded pieces (4.1). Bannai--Kings and Katz provide the
parallel ordinary scalar moment family after a unit-root/Igusa evaluation.
This is a genuine coherent theta-side source, as established in Note 521.

The available operations preserve rather than lower augmentation degree:

1. the `k`th moment lands in `TSym^k H`;
2. torsion specialization and isogeny distribution act within the same
   degree, up to their declared level factors;
3. the elliptic polarization is alternating, so its contraction on
   `Sym^2 H` is zero;
4. multiplication of scalar moments produces products of residuals, hence
   (4.4).

A Kodaira--Spencer or Gauss--Manin operation on a varying elliptic family
may send an elliptic tensor to a modular differential, but it does not by
itself produce a map to the circuit Fitting line. Such a map still needs
the coefficient arrows of Note 518 and the integral additive input excluded
in Note 553. Note 521's etale-to-syntomic/Katz integral comparison gap is an
additional obstruction, not the reason for the elementary vanishing
(4.3)--(4.5).

## 6. Consequence for multilevel theta interpolation

Higher elliptic moments and multilevel theta differences can be nonzero
before return. After a canonical same-residual return they obey

\[
 J^2\longmapsto
 \begin{cases}
  0, & \text{primitive or alternating return},\\
  (r^2), & \text{multiplicative or symmetric return},\\
  u r, & \text{only after choosing an external framed functional }u.
 \end{cases}                                                   \tag{6.1}
\]

The first line supplies no second interpolation difference. The second
increases the power of a local equation but not the fixed reduced circuit
quotient. In the third line `u` is the comparison/return coefficient of
Note 556; without a separately proved horizontal integral construction and
a positive net divisor ledger, it is not residual gain.

Thus inserting elliptic polylogarithm or Eisenstein--Iwasawa blocks into a
confluent interpolation determinant does not amplify the multiplicity of
the same circuit minor. The theta block can help only if a new mixed
correspondence violates the trichotomy by supplying a declared, horizontal
degree-lowering morphism whose image is the actual circuit Fitting quotient
and whose comparison divisor is charged globally.

## 7. Verdict and refined target

`PROVED`: the Poincare/Heisenberg source has `J^2 != 0`, with central
monodromy given by the alternating determinant (1.5).

`PROVED`: the direct circuit length-three connection has zero central
curvature and is algebraically gauge-split.

`PROVED`: the standard primitive, multiplicative, and biextension returns
send elliptic depth two respectively to zero, a Rees square, and zero on the
same-normal antidiagonal.

`NOT CONSTRUCTED`: a horizontal integral functional

\[
 J^2/J^3\longrightarrow H_N\otimes R_N/I_{\exp}               \tag{7.1}
\]

whose selected complex realization is linear in the actual circuit
residual, whose finite-place realization is compatible with the same
coefficient lattice, and whose return coefficient retains positive net
adelic density. This is strictly more structure than the elliptic
polylogarithm, Eisenstein--Iwasawa moments, or Poincare biextension currently
provides.
