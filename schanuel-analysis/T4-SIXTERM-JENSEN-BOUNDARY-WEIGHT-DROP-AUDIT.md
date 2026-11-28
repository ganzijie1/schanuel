# Six-term Jensen boundary weight-drop audit

## 1. Exact result

The rigorously SPD six-term family is

```
P_(a,b)(X,Y,Z)=Q_(a,b)(X,Y)+Z,
Q_(a,b)=16+X-aX^-1+Y-bY^-1.
```

For `(a,b) in {1,2} x {1,3}` and the unit two-torus,

```
|Q_(a,b)| >= 16-(1+a+1+b) >= 9 > 1.
```

Jensen's formula in the `Z` variable therefore gives pointwise

```
integral_(|Z|=1) log|Q+Z| dtheta/(2 pi)=log|Q|,
```

and hence the exact identity

```
m_3(P_(a,b))=m_2(Q_(a,b)).                         (1.1)
```

Every derivative in `log(a),log(b)`, including the certified SPD Hessian, is
therefore inherited from the two-variable five-term polynomial `Q`.

## 2. Support explanation

The support

```
(0,e1,-e1,e2,-e2,e3)
```

is a lattice pyramid: the first five points lie in a two-dimensional affine
hyperplane and `e3` is an apex.  Its two circuit relations are already the
two circuits of the five-point base.  The apex creates affine rank three but
creates no new circuit modulus.  Thus the dimension count
`6-(3+1)=2` is correct while the weight-three interpretation is misleading.

This yields a reusable lint:

```
rank-two coefficient moduli + three variables
does not imply a genuinely three-dimensional period;
first test whether the support is a pyramid and Jensen eliminates the apex.
```

## 3. Motivic boundary residue

On the hypersurface `P=0`, one has `Z=-Q`.  In a toric compactification, the
boundary divisor `Z=0` meets the closure along the curve `Q=0`.  The Milnor
symbol has tame residue

```
partial_(Z=0){X,Y,Z}={X,Y}.                         (3.1)
```

Indeed `X,Y` are units along the generic point of that divisor and `Z` has
valuation one.  Consequently the displayed coordinate symbol does not
define an unramified interior weight-three class unless the boundary symbol
`{X,Y}` is killed by an additional temperedness/torsion theorem.  No such
theorem is available for these coefficients.

Equation (1.1) is the analytic counterpart of (3.1): the measured period is
entirely a lower-dimensional boundary contribution.  It may still define a
useful elliptic or weight-two regulator problem, but it is not evidence for
an independent weight-three owner.

## 4. Revised six-term target

A replacement family must satisfy all of:

1. two saturated coefficient circuits attached to `2,3`;
2. support not a lattice pyramid after monomial changes;
3. no Jensen elimination of a variable on the relevant torus chamber;
4. finite SPD circuit Hessian;
5. vanishing/torsion of every tame boundary residue, or a charged relative
   motivic theory retaining them;
6. the four-step self-dual height and theta/Roy return.

Interior coefficient placement may repair the boundary, but positivity and
the all-place ledger must then be reproved.

## 5. Status

```
SUPPORT_IS_LATTICE_PYRAMID: TRUE
JENSEN_REDUCTION_TO_TWO_VARIABLES: EXACT
SPD_HESSIAN_IS_BOUNDARY_INHERITED: TRUE
TAME_RESIDUE_AT_Z_ZERO: {X,Y}
UNRAMIFIED_WEIGHT3_COORDINATE_SYMBOL: NOT_PROVED
GENUINE_WEIGHT3_MAHLER_OWNER: NOT_SUPPLIED
SCHANUEL_PROVED: FALSE
```

