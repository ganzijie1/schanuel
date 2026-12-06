# The cofactor Hasse packet maps unimodularly to the boundary Plücker line

## Status

THEOREM for the coefficient-level chain map; REDUCTION for the
Farey/Hermite comparison; TARGET for identifying the selected global minor.

## 1. The coefficient map

Let U be a free rank-s module over an integral ring R and let t be the
cofactor etale coordinate. Define

    H_t : U direct-sum U -> U direct-sum U,
          (u,v) |-> (t u + v, u).                         (1.1)

In each rank-one summand its matrix is

    [ t  1 ]
    [ 1  0 ],

so det(H_t)=(-1)^s. This is exactly the value/first-Hasse-jet packet of the
scalar section t u+v.

## 2. Embedding into the Plücker packet

Let e0 be the boundary basis vector and let e1,e2 be the ordered Airy
quotient basis. Map the two Hasse outputs to the boundary wedges by

    (b0,b1) |-> (e0 wedge e1) b0 + (e0 wedge e2) b1.     (2.1)

The coefficient matrix in the ordered basis
(boundary-first Airy, boundary-second Airy) is H_t itself. Consequently the
map from the separated two-channel coefficient module to this boundary
Plücker submodule is unimodular; it has no centre-distance or denominator
factor.

If the two Farey/Sylvester operators are S_A and S_B on the two channels,
then the composed local map is

    (u,v) --H_t--> (b0,b1) --(S_A,S_B)--> (S_A b0,S_B b1),

with determinant equal to (-1)^s det(S_A) det(S_B). The resultant product is
therefore preserved at the coefficient level.

## 3. Compatibility with the Airy exterior slopes

After applying the Airy return matrix, the boundary Plücker line has the
Smith profile inherited from the two quotient coordinates. In the local
normal form

    F_T ~ diag(1, pi^(a_T), pi^(b_T)),

the two coordinates in (2.1) acquire the first and second slopes
\(a_T\) and \(b_T\), while the pure Airy wedge acquires \(a_T+b_T\).
Because H_t is unimodular, it cannot change these slopes or introduce an
untracked scalar content.

Thus the Hasse packet is the explicit bridge between the channel-separated
Farey determinant and the primitive Airy Plücker line.

## 4. What remains to identify the actual Hermite minor

The construction proves a commutative coefficient-level square:

    separated Farey sources -> Hasse packet -> boundary Plücker packet.

To make it the desired Ax--Schanuel section, one must still prove:

1. the two recovered Hasse channels are exactly the two ordered Kummer
   channels in every Farey edge;
2. eliminating the Farey certificate variables gives the selected Hermite
   minor rather than an external direct-sum determinant; and
3. the cofactor poles and transition functions have total height
   O(L log L)+o(T).

The first algebraic map is now explicit and unimodular. The remaining
statement is a geometric same-line identification, not a rank or sign
problem. The exact matrix and sign checks are in
tools/check_hasse_plucker_chain_map.py.
