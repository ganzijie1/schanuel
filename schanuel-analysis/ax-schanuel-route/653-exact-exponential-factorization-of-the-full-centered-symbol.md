# Exact exponential factorization of the full centered-Stirling matrix

## Full generating series

Keep the exact row entry before taking the Stirling associated graded. For a
source column (i,j,u,v), sum over all jet orders q and centered exponents n.
The binomial part contributes `(1+t)^(i+j)`. The two Stirling factors use the
exponential generating identity

    (exp(x)-1)^u = u! sum_(p>=u) S(p,u) x^p / p!.

Therefore the full generating series is exactly

    F_(i,j,u,v)(t,z)
      = alpha^j z^(i-j) (1+t)^(i+j)
        (exp(tz)-1)^u (exp(alpha*t/z)-1)^v.

Define

    R = z(1+t),
    U = alpha*z^(-1)(1+t),
    X = exp(tz)-1,
    Y = exp(alpha*t/z)-1.

Then, without passing to an associated graded,

    F_(i,j,u,v) = R^i U^j X^u Y^v.

Thus the complete centered-Stirling row map is the coefficient map of a
monomial substitution into four explicit analytic coordinates.

## Relation with the leading symbol

The leading terms of X and Y are

    X = tz + higher Stirling excess,
    Y = alpha*t/z + higher Stirling excess.

Replacing X,Y by these linear terms recovers exactly the toric surface and
the leading factorization of Note 652. The higher terms are not arbitrary:
they are the exponential coordinate change itself.

## Exact analytic surface

The four coordinates are functions of only two parameters (t,z). They obey
the formal relations

    R/U = z^2/alpha,
    log(1+X)/log(1+Y) = z^2/alpha,

and hence

    R log(1+Y) - U log(1+X) = 0.

Also

    log(1+X) log(1+Y) = alpha*t^2,
    R U = alpha*(1+t)^2.

These equations describe the exponential deformation of the leading
toric/hyperbola surface. Every finite jet truncation is a polynomial
coefficient problem on this two-parameter formal surface.

## Consequences for the proof

1. The amplitude/Stirling corrections can be handled by a single explicit
   formal coordinate change `(tz, alpha*t/z) -> (exp(tz)-1, exp(alpha*t/z)-1)`.
2. The change is unitriangular in jet degree because each new coordinate has
   linear term a unit times t.
3. The Gorenstein/Hahn endpoint transpose should therefore be transported by
   this coordinate change, rather than guessed as a new annihilator power.
4. The arithmetic jet-realization target can be stated directly for the two
   exponential coordinates X and Y; no unspecified higher Stirling terms are
   needed.

This is an exact finite-jet reduction of the centered-Stirling complex to an
explicit formal surface. It does not by itself provide the arithmetic Tate
stability needed for the final Ax--Schanuel contradiction.

## Status

`THEOREM`: exact full generating-function factorization.

`REDUCTION`: all Stirling excess corrections are one explicit exponential
coordinate change.

`TARGET`: prove that this coordinate change transports the finite
Gorenstein/Hahn endpoint pairing and the arithmetic pointed jet certificate.
