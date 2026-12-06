# Unimodular finite-jet exponential coordinate change

## One frequency coordinate

Let x be a formal variable and put X=exp(x)-1. For a cutoff B, define the
coefficient matrix E_B by

    (E_B)_(u,k) = u! S(k,u)/k!,       0 <= u,k < B.

The exponential generating identity gives

    X^u = sum_(k>=u) (E_B)_(u,k) x^k.

Since S(k,u)=0 for k<u and S(u,u)=1, E_B is upper unitriangular. Hence

    det(E_B)=1,

and the substitution X=exp(x)-1 induces an isomorphism

    K[[X]]/(X^B)  ~=  K[[x]]/(x^B).

Its inverse is the triangular substitution x=log(1+X), whose coefficients are
the signed Stirling numbers of the first kind divided by factorials.

## Two frequency coordinates

Put x=tz and y=alpha*t/z. The full centered-Stirling frequency factors are

    X=exp(x)-1,       Y=exp(y)-1.

On the finite box 0<=u,v<B the coefficient change is E_B tensor E_B. Its
determinant is

    det(E_B tensor E_B)=det(E_B)^B det(E_B)^B=1.

Thus the exponential Stirling change is unimodular on every finite frequency
jet box. It cannot create or remove a rank defect in the frequency factor.

## Pairing preservation

The one-variable socle element transforms as

    X^(B-1) = x^(B-1) h(x)^(B-1),
    h(0)=1.

Therefore the coefficient-of-socle pairing changes only by multiplication by a
unit with nonzero constant term. After normalizing the socle generator, the
Macaulay pairing is exactly preserved. The same holds for the tensor product
pairing in x and y.

## Consequences for the Ax--Schanuel boundary complex

1. The frequency part of the full centered-Stirling matrix can be transported
   to the linear variables x=tz and y=alpha*t/z without changing finite rank.
2. The Casimir/Hahn determinant and its Gorenstein transpose may be computed in
   the linear frequency coordinates, then pulled back by E_B tensor E_B.
3. The pullback has determinant one and preserves the normalized endpoint
   pairing, so it does not alter the controlled column-reversal sign.

This closes the finite frequency-unit portion of the filtered symbol lift. The
remaining amplitude issue is the interaction of x=tz and y=alpha*t/z with the
rectangle variables R and U, together with the arithmetic realization of the
selected point.

## Exact checks

For B=1,...,8, direct rational construction of E_B gives determinant one and
unit diagonal. The tensor matrices have determinant one as well.

## Status

`THEOREM`: unimodular finite-jet exponential coordinate change and pairing
preservation.

`REDUCTION`: frequency Stirling excess is removed without changing the finite
Casimir/Ferrers rank or endpoint pairing.

`TARGET`: prove compatibility of this pullback with the amplitude cone
quotient and the finite arithmetic jet certificate.
