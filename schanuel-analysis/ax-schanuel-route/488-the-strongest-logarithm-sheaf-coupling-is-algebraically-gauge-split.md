# The strongest logarithm-sheaf coupling is algebraically gauge-split

## Status

`THEOREM` for the explicit three-step connection and its algebraic gauge
splitting.  `BARRIER` for ordinary logarithm sheaves, Poincare biextensions,
and de Rham path torsors as sources of the required higher differential.
`TARGET` for an integral irregular exponential-period object.

## 1. The strongest natural three-step connection

On a defect-one circuit chart put

\[
 \omega=(d\log y_i-dx_i)_{i=1}^n,
 \qquad c=(c_1,\ldots,c_n),
 \qquad c\omega=0.                                                 \tag{1.1}
\]

On the selected logarithmic sheet, `dh=omega`, `h(p)=0`, and the intrinsic
quadratic residual of Note 440 is

\[
 Q=c h.                                                            \tag{1.2}
\]

Consider the rank-`n+2` unipotent algebraic connection whose matrix is

\[
 A=
 \begin{pmatrix}
 0&dc&0\\
 0&0&\omega\\
 0&0&0
 \end{pmatrix}.                                                    \tag{1.3}
\]

It is flat.  Indeed, `domega=0` and

\[
 dc\wedge\omega=d(c\omega)-c\,d\omega=0.                          \tag{1.4}
\]

The top-right horizontal transport coefficient is the Chen iterated
integral of `dc` followed by `omega`.  Since

\[
 d(ch)=dc\,h+c\,dh=dc\,h,                                        \tag{1.5}
\]

it equals `Q`, up to its fixed basepoint value.  Thus (1.3) is not an
arbitrary no-go model: it is precisely the relative-de-Rham/fundamental-group
object obtained by combining the circuit second fundamental form with the
selected logarithm sheaf.

## 2. Explicit algebraic splitting

Apply the unipotent algebraic gauge

\[
 G=
 \begin{pmatrix}
 1&-c&0\\
 0&I_n&0\\
 0&0&1
 \end{pmatrix}.                                                    \tag{2.1}
\]

With either consistent sign convention for `nabla=d+-A`, the transformed
top-middle block `dc` vanishes and the only possible new top-right block is
`+-c omega`, which is zero by (1.1).  Therefore (1.3) is algebraically
isomorphic to

\[
 \mathbf 1\oplus K(\omega),                                      \tag{2.2}
\]

where `K(omega)` is the adjacent Kummer/logarithm extension.  The supposed
extension-of-extensions class and its spectral-sequence `d_2` are exactly
zero.

The value `Q` survives only as a top-right coordinate in a chosen horizontal
branch frame.  Under logarithmic monodromy it changes by

\[
 h\mapsto h+2\pi i m,
 \qquad Q\mapsto Q+2\pi i\,c m,                                  \tag{2.3}
\]

which is the coboundary produced by the gauge (2.1), not an invariant
derived scalar.

## 3. Poincare and polylogarithm give the same zero class

The pulled-back Poincare potential suggested by this geometry is

\[
 \sum_i h_i\,dc_i=d(ch)=dQ.                                      \tag{3.1}
\]

Its curvature is

\[
 \sum_i\omega_i\wedge dc_i=0.                                   \tag{3.2}
\]

Thus it is an exact flat gauge on the selected cover.  The nontrivial
Poincare cross class is alternating, whereas the circuit Hessian
`dc dot dh` is symmetric; on this pullback the alternating class vanishes.

Replacing `dc` by the quotient second fundamental form does not change the
local conclusion: choosing a splitting of `O^n/C` is exactly a change by
gauges of the form (2.1).  Globally one can retain the Atiyah/Chern class of
the cofactor line, but that class records its ordinary Hodge degree and not
the condition `h(p)=0`.

Likewise, the logarithm sheaf makes `h_i` a framed path-torsor coordinate,
but the bar word `dc_i|omega_i` reduces by integration by parts to (3.1).
It is not a new primitive motivic class.

## 4. The actual analytic cone and why it is not adelic

Let `L_h=(O,d-omega)`.  Its normalized horizontal solution is

\[
 f=e^h=y e^{-x}.                                                   \tag{4.1}
\]

Analytically, the minimal residual-sensitive cone is

\[
 [\mathcal O^{\exp}\mathop{\longrightarrow}^{,e^h-1}
   \mathcal O^{\exp}],                                            \tag{4.2}
\]

or, to retain the circuit Hessian, the branch-framed cone with multiplier
`Q`.  Both vanish at the selected point and are generically acyclic on the
chosen analytic sheet.

Neither defines the Fitting cone required by Note 461:

1. a horizontal morphism from the trivial connection to `L_h` would require
   the nonalgebraic multiplier `e^h`;
2. `e^h-1` is not horizontal, while `Q` is branch-dependent;
3. multiplication by a selected analytic solution is not a morphism of
   coherent algebraic `D`-modules; and
4. there is no common number-field lattice at all finite places on which its
   torsion length is defined.

Rank-one irregular connections do have complex rapid-decay period pairings,
and exponentially twisted `D`-modules have irregular Hodge filtrations.
These theories establish a period category at the archimedean place; they do
not supply a distinguished path together with a compatible adelic integral
Fitting lattice.  A Dwork exponential gives local overconvergent Frobenius
objects only after a prime-dependent additive character and choice of
`pi_p^(p-1)=-p`; it is not one rational structure shared with the complex
solution `e^x`.

## 5. Minimal missing object

The residual gate is now sharper than “find a higher differential.”  It
requires an arithmetically integral irregular path torsor or exponential-
period line with all four properties:

1. an algebraic/motivic morphism whose selected complex period is `e^h-1`
   or the quadratic coefficient `Q`;
2. a distinguished Betti/de Rham path framing forcing that period to vanish
   at the selected point;
3. compatible finite-place Frobenius and integral lattices, giving a genuine
   Fitting divisor; and
4. a non-gauge pairing with the cofactor second fundamental form.

Without such an object, constructions generated by ordinary Kummer/logarithm
sheaves, Poincare biextensions, algebraic cones, and their determinant lines
either forget `h` or retain it only as a branch frame.  The explicit gauge
(2.1) proves this for the strongest length-three candidate.

