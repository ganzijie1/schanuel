# Generating-function factorization of the leading symbol

## Exact generating series

Use the leading entry from Note 651 and form the Laurent generating series in
the jet variable t and centered exponent z:

    F_(i,j,u,v)(t,z)
      = sum_(q,n) gr M_(q,n),(i,j,u,v) t^q z^n.

With s=q-u-v, the binomial theorem gives

    F_(i,j,u,v)
      = alpha^(j+v) z^(i-j+u-v) t^(u+v) (1+t)^(i+j).

Define four algebraic coordinates

    R = z(1+t),
    U = alpha z^(-1)(1+t),
    X = tz,
    Y = alpha t z^(-1).

Then the entire leading symbol column is the single monomial

    F_(i,j,u,v) = R^i U^j X^u Y^v.

This is an exact equality in the Laurent polynomial ring K[alpha,t,z,z^(-1)].

## Eliminated relations

The four coordinates satisfy

    RY - UX = 0,

and

    (R-X)(U-Y) = alpha.

Indeed, both sides of the first equality are alpha t(1+t), while

    R-X = z,       U-Y = alpha/z.

Thus the leading centered-Stirling symbol factors through the two-dimensional
surface

    RY=UX,       (R-X)(U-Y)=alpha.

The first equation is the rank-one toric/cone relation. The second is the
nonzero affine hyperbola relation left after fixing the center alpha.

## Consequences for the proof route

1. The weight equation in Note 651 is the exponent form of the toric relation
   `RY=UX`.
2. The boundary binomial factor is not an arbitrary matrix: it is coefficient
   extraction from the single rational parametrization above.
3. The quadratic-cone/Koszul complex is the natural resolution of the first
   relation; the second equation is the affine pointed parameter that must be
   retained in the endpoint transpose.
4. The Hahn/Casimir transform acts on the two weight differences
   `i-j` and `u-v`, while the finite Appell excess terms deform this surface
   triangularly.

This proves a stronger symbol-comparison statement than rank counting: the
associated-graded centered-Stirling complex is the restriction of the monomial
coordinate ring of the explicit two-dimensional surface above. The remaining
filtered target is to show that the excess Stirling terms give a flat,
finite triangular deformation of this surface resolution and preserve the
Gorenstein endpoint pairing.

## Status

`THEOREM`: exact leading-symbol generating-function factorization.

`REDUCTION`: reduces the leading Ax--Schanuel boundary complex to an explicit
two-dimensional toric/hyperbola surface.

`TARGET`: construct the finite flat deformation and its arithmetic pointed
jet realization.
