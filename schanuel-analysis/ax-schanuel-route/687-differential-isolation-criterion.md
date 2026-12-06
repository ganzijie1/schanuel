# Differential criterion for the isolated terminal fibre

## Algebraic relation module

Let `F=Qbar(b,exp(b))` and let `(c,gamma)` with `gamma=exp(c)` be algebraic
over `F`.  Choose a finite presentation of its relation ideal

    I subset F[X,Y],   (c,gamma) in V(I).

For an extension derivation `D` on `F`, a first-order deformation of the
terminal point would require values `u=D(c)` and `v=D(gamma)` satisfying

    d f_(c,gamma)(u,v) + D_coeff(f)(c,gamma) = 0

for every `f in I`, together with the exponential tangent equation

    v = gamma*u.

These equations form a finite linear system over the algebraic closure of `F`.

## Dichotomy

1. A nonzero solution is the necessary first-order condition for a
   nonconstant formal branch.  If the higher obstruction equations are
   formally integrable (for example at a smooth point of the relation
   scheme), implicit-function theory produces such a branch.  Its analytic
   realization is a positive-dimensional graph intersection, so Ax--Schanuel
   applies and either gives the required dimension jump or forces a lower
   character layer.

2. If the system has only the zero solution for every admissible derivation,
   the terminal point is first-order differential-isolated over `F`: there is
   no tangent lift compatible with the exponential connection.  Higher-order
   singular arcs must then be tested by the corresponding Hasse-jet systems;
   only vanishing of all such systems gives the full isolated fixed-fibre case
   in Note 686.

The criterion is computable from a Jacobian matrix of generators of `I` and
the single row `(-gamma,1)` encoding `v=gamma*u`.

## Relation to pointed AJR

At a fully Hasse-differential-isolated point, no functional deformation can produce the
finite Tate translates needed by interpolation.  The only possible escape is
an arithmetic comparison object whose horizontal sections vanish to the
required order at the point.  Thus the AJR condition is not an optional
technical strengthening: it is exactly what remains after the Kähler tangent
module has rank zero.

Conversely, a nonzero tangent solution identifies the first radial/Tate jet
that must be controlled by Notes 674--676.  The Jacobian rank therefore gives
a finite diagnostic for deciding whether an attempted Ax--Schanuel proof is
still geometric or has already entered the arithmetic isolated-point regime.

## Status

`PROVED REDUCTION`: first-order deformation is equivalent to the displayed
finite Kähler/exponential tangent system.

`TARGET`: exclude the differential-isolated case with a fixed-fibre period
certificate.
