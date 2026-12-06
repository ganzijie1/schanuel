# First amplitude jet and the slope-collision locus

## 1. The amplitude unit

On a collision class `(w,m)`, the amplitude factor has the form

`U_(k,l)(t)=(1+t)^e(2+t)^r`,

with

`e=m-k+l`,  `r=w-k-l`.

Its first coefficients are

`u_0=2^r`,

`u_1=2^(r-1)(2e+r)`.

Thus the normalized first jet is

`rho_(k,l)=u_1/u_0=e+r/2`

`=m+w/2-(3/2)k+(1/2)l`.

## 2. A local noncancellation lemma

For two columns with exponent pairs `(e,r)` and `(e',r')`, the determinant
of their zeroth/first amplitude-jet matrix is

`u_0 u'_0 (rho' - rho)`.

Therefore it is nonzero unless

`3(k'-k)=l'-l`.

In particular, along either coordinate edge of a collision Ferrers polygon
the first amplitude jet is strictly ordered: increasing `k` changes `rho` by
`-3/2`, while increasing `l` changes it by `+1/2`.

The only first-order degeneracies lie on the explicit rational slope-three
diagonals `3 Delta k=Delta l`.  This is an arithmetic refinement of the
generic warning that column-dependent convolution may cause cancellation.

## 3. Second-order separator on the collision locus

The normalized second coefficient is

`u_2/u_0 = binom(e,2) + e r/2 + binom(r,2)/4`.

Restricting to a slope-three collision direction
`(Delta k,Delta l)=(h,3h)`, the first normalized jet is constant, while the
second normalized jet changes by a nonzero quadratic polynomial in `h` unless
the two columns coincide.  Hence a two-jet block separates every distinct
pair on a slope-three diagonal after the common zeroth and first rows are
removed.

This is exactly the local role expected of the joint Casimir row: the first
amplitude symbol separates generic Ferrers edges, and the next spectral row
resolves the unique rational collision direction.

## 4. Consequence for the terminal lift

The amplitude convolution is not an arbitrary column perturbation at its
first two filtered levels.  Its possible cancellation locus is a finite
union of rational slope diagonals, and the second normalized coefficient
separates those diagonals locally.  A filtered amplitude--Casimir lift that
uses one extra Casimir row on each such diagonal would preserve the local
Ferrers pivot.

This does not yet prove global saturation: higher jets and crossings between
different collision classes still require a compatible mapping-cone or
unitriangular ordering.  It does, however, reduce the first obstruction to a
finite explicit slope stratification rather than an unrestricted determinant
cancellation problem.

## Status

`THEOREM`: the first amplitude-jet formula and the exact slope-three
first-order collision locus.

`REDUCTION`: two filtered amplitude jets separate every local pair on that
locus under the stated collision coordinates.

`TARGET`: globalize the slope-stratified two-jet/Casimir elimination across
all Ferrers blocks and radial crossings.
