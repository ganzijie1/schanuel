# Gorenstein duality identifies the top kernel with an interior cokernel

## Multiplication maps

Use the notation of Note 645:

    mu_b : V_b -> (A_L)_(b+2),   f |-> ru f.

The Artinian complete intersection (A_L) has the perfect socle pairing

    <f,g> = coefficient of r^L u^L in f g.

It identifies the dual of the degree-d piece with the degree-((2L-d))
piece.

## Theorem

For (L\ge 2), the transpose of the top map

    mu_L : V_L -> (A_L)_(L+2)

is, under the socle pairings, the interior map

    mu_(L-2) : V_(L-2) -> V_L.

Consequently

    (ker mu_L)^*  is isomorphic to  coker mu_(L-2).

Both spaces have dimension two, and the two endpoint lines are paired by

    r^L <-> u^L.

### Proof

The dual of ((A_L)_{L+2}) is ((A_L)_{L-2}), while the dual of (V_L) is
again (V_L), because (L+L=2L). For (g\in(A_L)_{L-2}) and (f\in V_L),

    <mu_L(f),g> = <ru f,g> = <f,ru g>.

The last expression is the pairing with the image of (g) under
(mu_{L-2}). Hence the transpose is exactly (mu_{L-2}). Taking kernels
and cokernels of a finite-dimensional transpose gives the displayed duality.
Note 645 computes both dimensions and identifies the endpoint monomials.
\(\square\)

## Consequence for the endpoint symbol

The top self-reflection block should not be assigned an independent new
Ferrers determinant. Its two kernel classes are the Gorenstein duals of the
two interior extremal classes at (b=L-2). Therefore the correct construction
is:

1. construct the (b=L-2) interior filtered lift and its Casimir--Ferrers
   nonzero symbol;
2. apply the finite socle transpose/reflection to obtain the top kernel-side
   class;
3. compare that reflected class with the actual top centered-Stirling rows.

For (L=5), this means the (b=3) lift, which passed the exact check in Note
643, is the relevant source for the top (b=5) endpoint. The failed direct
(P^7) lower-tail candidate in Note 644 is therefore the wrong endpoint
normal form, not evidence that the interior (b=3) class disappears.

The (L=3) pass is explained by the same mechanism with (L-2=1). The
special case (L=1) has zero target degree (L+2>2L) and must be treated as
the initial endpoint separately.

## Status

`THEOREM`: top-kernel/interior-cokernel Gorenstein duality.

`REDUCTION`: endpoint comparison reduces to the already nondegenerate
interior block (b=L-2), plus one finite reflected-row identity.

`TARGET`: prove that the centered-Stirling top rows realize this transpose
identity in characteristic zero with controlled integral normalization.
