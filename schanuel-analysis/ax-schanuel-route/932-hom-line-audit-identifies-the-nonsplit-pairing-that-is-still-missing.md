# The Hom-line audit identifies the nonsplit pairing that is still missing

## Status

THEOREM for the Hom-line calculation; BARRIER for the split identification;
TARGET for the framed pairing.

## 1. Correct Hom-line

Let \(I_L\) be the saturated Plucker packet ideal and

    Q_T = D_T J_T^(-1),
    J_T = Fitt_1(C^T),
    D_T = (det C^T).

For invertible rank-one ideals, the proposed adelic morphism

    phi_(L,T): I_L^(-1) -> Q_T

is equivalent to a section of

    Hom(I_L^(-1),Q_T)
       = Q_T tensor I_L
       = D_T J_T^(-1) I_L.                             (1.1)

This is the exact line in which the nonsplit pairing must live.

## 2. The split no-go

If the finite comparison identifies \(I_L\) with \(J_T\) by a split
isomorphism, then (1.1) becomes

    D_T J_T^(-1) J_T = D_T.

Every integral section is then a multiple of the determinant ideal. Its
finite order and archimedean weight are both the balanced total slope, so
the positive \(T/6\) quotient surplus disappears. This is the ideal-valued
version of the scalar-principalization no-go in Note 905.

Likewise, the canonical element \(D_T\) in Q_T is not a high-quotient
selector; it carries the full determinant slope.

## 3. Exact nonsplit target

The desired construction must instead provide a framed pairing

    I_L  -->  J_T

which is not an isomorphism of split ideals but is realized inside the
bordered companion extension. Equivalently, it must produce a section of
\(D_T J_T^{-1} I_L\) whose local finite order is the high layer \(b_T\) and
whose complex norm is the Padé-small Plücker norm.

The companion adjugate row of Note 928 supplies the presentation of J_T and
the unit Yoneda relation

    r_T C^T=(D_T,0),

but this relation alone does not construct the required map \(I_L\to J_T\).
The cofactor/Plücker boundary row must be shown to induce that map after the
Note 925 pullback.

## 4. Consequence for the proof route

The local block-adjugate alignment of Note 929 is necessary but not
sufficient. The final global theorem must exhibit the nonsplit pairing in
(1.1), not merely glue the boundary line and companion line separately.

Once such a pairing is constructed, the separated-scale degree ledger of
Note 930 applies unchanged. Without it, the companion determinant can be
globally balanced even though its local Smith quotient has slope \(2T/3\).
