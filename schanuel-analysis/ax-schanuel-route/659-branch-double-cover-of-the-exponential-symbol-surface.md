# The full exponential symbol surface has a branch double cover

## Formal coordinates

Use the exact coordinates of Note 653 and put

    A = log(1+X),   B = log(1+Y).

Then A=tz and B=alpha*t/z, so

    A B = alpha*t^2,
    R U = alpha*(1+t)^2.

Eliminating t gives

    (R U - alpha - A B)^2 = 4 alpha A B.

The other relation is

    R B - U A = 0.

These equations describe the eliminated formal surface in the four symbol
coordinates R,U,X,Y.

## Branch issue

The squared equation has two formal branches corresponding to the sign of t:

    R U - alpha - A B = +2 alpha*t,
    R U - alpha - A B = -2 alpha*t.

The original parameterization by (t,z) chooses one branch. At t=0 the
eliminated equation has a doubled tangent component, so its naive Koszul
resolution is not the same as the smooth two-parameter parameterization.

This explains two recurring features of the proof:

1. the endpoint Gorenstein correction must be computed on the branch-labelled
   cover before descending to the eliminated surface;
2. a finite theta or interpolation object must retain the chosen logarithm
   branch, otherwise the two formal branches are merged and the pointed
   residual is not selected.

## Consequence for the Ax--Schanuel route

The local centered-Stirling symbol comparison can be formulated on the smooth
cover with coordinates (t,z), where the frequency and amplitude changes are
unitriangular. The cone/Koszul complex downstairs must then be obtained by
descent under the branch involution. A proof that works only on the eliminated
surface without this descent can silently lose the selected endpoint class.

This is the local algebraic version of the branch-rigidification obstruction
in Note 607. It is not an additional transcendence claim; it identifies the
exact geometric object that an arithmetic jet realization must mark.

## Status

`THEOREM`: explicit branch double-cover equations for the full exponential
symbol surface.

`REDUCTION`: endpoint Koszul descent must be performed on the branch-labelled
cover before passing to the eliminated surface.

`TARGET`: construct the branch-labelled finite jet certificate and descend its
Gorenstein pairing without merging the two branches.
