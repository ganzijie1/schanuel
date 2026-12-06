# The framed-block cofactor is the companion adjugate row

## Status

THEOREM for the block-adjugate identity; REDUCTION for the global
Plücker-to-Hermite identification.

## 1. The full framed return block

After the fixed endpoint gauges, the algebraic framed companion return has
the block form

    Mhat_T = [ 1  h_T
               0  C^T ],                               (1.1)

where h_T is the accumulated upper-right Yoneda row and C^T is the Airy
quotient return. The upper-left boundary factor is one.

## 2. Block adjugate identity

For any two by two matrix M and row h, direct block multiplication gives

    adj([1 h; 0 M])
      = [ det(M)  -h adj(M)
          0         adj(M) ].                            (2.1)

Consequently the boundary cofactor/Plücker row of the full framed block,
restricted to the Airy channels, is exactly the row h adj(M). No
principalization or Smith basis is used.

The symbolic identity is checked in
tools/check_framed_block_adjugate_alignment.py.

## 3. Unit Yoneda endpoint

At the normalized endpoint the Yoneda row is the primitive unit row

    h=(1,0).

The selected Airy cofactor row is therefore the first row of adj(C^T).
For the companion recurrence of Note 928 this is

    (u_(T+1), -u_T),

which generates the full first Fitting ideal of C^T. Thus the cofactor
Plücker boundary row and the framed adjugate presentation are the same
ideal-valued object, up to the fixed overlap unit of Note 926.

## 4. Consequence for the global pullback

The pullback construction of Note 925 now has an explicit finite
localization: its boundary Plücker coordinate is the framed adjugate row,
and its two consecutive return differences are C^T. The cofactor row
transformation law carries this identification across etale overlaps.

The only remaining global input is the Padé-small complex norm of the same
row and the bounded-shift nonzero specialization of Note 927. No independent
Katz-to-companion scalar comparison is required.
