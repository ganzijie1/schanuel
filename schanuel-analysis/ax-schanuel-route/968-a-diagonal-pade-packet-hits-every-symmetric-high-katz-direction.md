# A diagonal Pade packet hits every symmetric high Katz direction

Status: THEOREM for the selector-free DVR hitting packet and its complex
overhead; TARGET for realizing all diagonal entries by the actual
full-staircase Hasse remainder channels.

The primitive-component Katz block

    K=F J_Q F^t

is symmetric.  This symmetry removes the need to know its highest Smith
direction in advance.

## 1. Symmetric Smith coordinates

Let `O` be a complete DVR of odd residue characteristic.  Every nondegenerate
symmetric matrix over `O` is congruent to a diagonal matrix

    U^t K U=diag(epsilon_i pi^a_i),
    epsilon_i in O^times,
    a_1<=...<=a_r.                                    (1.1)

This is the usual Gram--Schmidt diagonalization over a DVR with 2 invertible,
applied successively at the minimal valuation.  Let `h` be a nonzero
residual vector in the highest Smith direction.

## 2. The diagonal hitting packet

In the congruence coordinates (1.1), retain the `r` cross blocks

    R_a=rho_a E_(a,a),  1<=a<=r,                     (2.1)

where every `rho_a` is a unit at the selected finite endpoint.  The highest
vector `h` is supported on the indices with `a_i=a_r` and has at least one
unit coordinate there.  Therefore

    { h^t R_a h : 1<=a<=r }

generates the unit ideal: for an index with `h_a!=0 mod pi`, the value is
`rho_a h_a^2!=0 mod pi`.

Applying Note 967 to the complete packet, the filtered coordinate ideal of

    { adj(K) R_a adj(K) }_a                         (2.2)

is exactly `J_K^2`.  Hence the packet retains the doubled highest quotient
`(det K)^2 J_K^(-2)` without selecting a Smith vector or principalizing
`J_K`.

The statement is invariant when the packet is transported with the
congruence change in (1.1): `E_(a,a)` becomes the rank-one symmetric form
defined by the corresponding row of `U`.  A unimodular change replaces the
diagonal packet by another primitive rank-`r` packet.  Keeping the diagonal
matrices fixed while changing only `K` would not be invariant and is not the
claim.

## 3. Complex norm overhead

Suppose every scalar remainder satisfies `|rho_a|<=epsilon` at the selected
complex place.  Give the direct-sum packet its Euclidean norm.  Then

    ||(R_1,...,R_r)|| <= sqrt(r) epsilon.             (3.1)

After the two adjugate coordinate ideals are divided out as in Note 967,
the same estimate holds for the normalized cross-adjugate packet.  Its extra
logarithmic cost is only

    (1/2)log r,                                        (3.2)

which is negligible on the quadratic ledger.

## 4. Remaining realization test

Note 779 gives a determinant-one Hasse carrier for `r` coefficient channels,
so carrying the full diagonal packet has no Vandermonde or factorial cost.
What remains is not a selector problem but the endpoint assertion

    rho_a is a 7-adic unit for every a,                (4.1)

for the actual transported full-staircase remainder coordinates.  A weaker
version suffices: their reductions need only span the diagonal coefficient
packet.  Once (4.1) is proved, Notes 967--968 give a canonical local
filtered cross-Fitting morphism with `O(log r)` selector overhead.

The checker `tools/check_symmetric_high_direction_hitting_packet.py` verifies
the unit-ideal and valuation statements over finite exact models.
