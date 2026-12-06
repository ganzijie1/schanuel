# Finite jet relations are a truncated-kernel intersection

## Infinite versus finite evaluation

Let S be the formal source ring and let

    rho:S -> K[[t]][z,z^(-1)]

be the exact centered-Stirling evaluation. The full exponential column family
is linearly independent on the finite source box, so its intersection with the
infinite kernel is zero:

    V_(L,B) intersect ker(rho) = 0.

The finite matrix uses the truncated evaluation

    rho_T = pi_(<T) o rho,

where pi_(<T) keeps t-orders 0,...,T-1. Its actual relation space is

    Rel_(L,B,T)
      = V_(L,B) intersect rho^(-1)(t^T K[[t]][z,z^(-1)]).

Equivalently,

    rho_T(V_(L,B)) ~= V_(L,B)/Rel_(L,B,T).

## Correct geometric meaning

Rel_(L,B,T) is the space of bounded source functions having contact order at
least T with the two-parameter exponential symbol surface at t=0. It is a
finite intersection-multiplicity problem, not a kernel of the untruncated
formal parameterization.

The Koszul generators from Note 666 still provide the formal equations of the
surface. To compute Rel_(L,B,T), one must add the target contact equation

    t^T = 0

in the associated graded/jet module and then perform bounded-degree Koszul
reduction. This is the correct source of the high-frequency tail and endpoint
classes.

## Consequence for the proof

The sharp finite theorem is precisely:

> No nonzero element of the bounded source box has contact order at least
> T=(L+1)(2L+1), except for the explicitly prescribed boundary/Koszul classes.

The Newton defect filtration of Notes 661--664 computes the initial contact
forms. The remaining terms are higher contact order and are handled by the
finite mapping cone of the contact equation t^T.

## Status

`THEOREM`: exact description of finite relations as a truncated-kernel
intersection.

`REDUCTION`: the local problem is a bounded contact-order/intersection
multiplicity theorem on the explicit exponential surface.

`TARGET`: compute the contact mapping cone universally and prove that only the
two Gorenstein endpoint classes reach order T.
