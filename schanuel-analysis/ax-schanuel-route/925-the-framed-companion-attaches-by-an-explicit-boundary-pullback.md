# The framed companion attaches by an explicit boundary pullback

## Status

THEOREM for the module-theoretic pullback; REDUCTION for the global
Padé/Hermite realization.

## 1. The algebraic boundary line

On the etale chart where det(S_L) is a unit, Note 845 gives the exact
sequence

    0 -> A^3 --Sigma_L--> A^4 --beta_L--> B_L -> 0,       (1.1)

with \(B_L\) an invertible rank-one A-module. The period functional lambda is
another framing of the same line, and Note 920 gives

    (det S_L) lambda - beta_L

as the Padé remainder packet. Thus the algebraic line \(B_L\) is defined
without adjoining exp(x).

## 2. The framed Airy extension

The algebraic companion model of Note 844 is the exact extension

    0 -> A^2_Airy -> E_fr -> A_bdry -> 0,                 (2.1)

with normalized matrix

    Phi_hat = [ 1  1  0
                0  0  1
                0 -delta tau ].

The upper-right entry 1 is the primitive Yoneda class. The quotient and
kernel are the boundary and Airy modules, respectively.

## 3. Pullback along the Padé boundary line

Use the normalized isomorphism \(B_L\simeq A_{\rm bdry}\) induced by beta_L
and form the pullback

    E_L = B_L x_(A_bdry) E_fr

where the map from E_fr to A_bdry is the quotient in (2.1). Then there is an
exact sequence

    0 -> A^2_Airy -> E_L -> B_L -> 0.                     (3.1)

Exactness is formal from pullback of a short exact sequence. In a local
trivialization of B_L, the matrix of E_L is still Phi_hat, so the Yoneda
entry remains the unit 1. Changing the trivialization multiplies the
boundary row and the upper-right column by the same unit; it cannot split or
create a scalar Smith factor.

The two consecutive return differences in E_L are therefore exactly the
companion block C^T, up to the fixed endpoint gauges already bounded in
Notes 876 and 919.

## 4. Complex and finite realizations

At the complex embedding, replace beta_L by lambda. The difference is the
Padé remainder from Note 920, and the resulting boundary Plücker packet is
the algebraic small-jet section of Note 842. At the selected finite
realization, beta_L and lambda have the same normalized endpoint unit, so
the pullback is the framed algebraic companion of Note 844.

Thus the pullback supplies one algebraic module whose two realizations are:

    finite: primitive framed companion and C^T;
    complex: beta_L plus the Padé-small Plücker remainder.

## 5. Remaining descent condition

The construction is canonical on each etale chart. To obtain the global
Schanuel certificate, one must still verify that on overlaps the
trivialization changes of B_L, the Plücker packet, and the companion
endpoint are the same unit. The cofactor-row transformation law of Note 845
and the residual-compatible elimination criterion of Note 916 reduce this to
an explicit unit cocycle calculation.

Once that cocycle is shown to have height O(L log L), the pullback module is
the desired bordered integral complex; no scalar Smith selector is required.
