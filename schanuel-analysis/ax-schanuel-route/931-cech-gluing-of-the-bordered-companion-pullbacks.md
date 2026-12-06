# Cech gluing of the bordered companion pullbacks

## Status

THEOREM for the module-theoretic gluing criterion; REDUCTION for the
arithmetic/global chart hypotheses.

## 1. Local framed extensions

On each etale chart U_i, the boundary pullback of Note 925 has a local
framed extension

    Phi_i = [ 1  h_i
              0  C_i ].                                  (1.1)

where C_i is the Airy quotient companion in the chosen local basis and h_i
is the framed Yoneda row. The boundary line transition from Note 926 is a
unit u_ij, and the Airy basis transition is an integral matrix V_ij.

Set

    G_ij = diag(u_ij,V_ij).                                (1.2)

The endpoint compatibility condition is exactly

    Phi_j = G_ij Phi_i G_ij^(-1).                         (1.3)

In particular, h_j=u_ij h_i V_ij^(-1) and
C_j=V_ij C_i V_ij^(-1).

## 2. Cocycle gluing

On triple overlaps, the cofactor determinant formula and the Airy basis
changes give

    G_ij G_jk = G_ik.                                      (2.1)

Therefore the local free modules and their framed Frobenius maps glue to a
global extension. The upper-right Yoneda entry is preserved as a class,
although its coordinate changes by the boundary unit.

The block-conjugation identity is checked in
tools/check_bordered_companion_cech_gluing.py.

## 3. Compatibility with the Plucker boundary packet

The algebraic cokernel line B_L, its Plucker packet, and the companion
boundary line all use the same scalar transition u_ij. Hence the local maps
from the Pade/Hermite packet to the framed extension commute with the
transition functions and glue together. The fixed divisor twist absorbs the
nonunit factors of det(S_L); after that twist all G_ij are integral units.

The resulting global extension has:

1. finite localization equal to the framed companion block;
2. complex realization equal to the algebraic Pade/Plucker packet;
3. intrinsic quotient metric with only the fixed-L transition cost; and
4. no scalar Smith generator.

## 4. Consequence for the Schanuel route

Under the stated endpoint compatibility, the adelic line morphism of Note
923 is now the determinant-line map of this glued extension, rather than an
additional object that must be postulated. Notes 927 and 930 then give the
nonzero specialization and the final degree/exceptional-intersection
dichotomy.

The remaining verification is arithmetic: prove the overlap matrices V_ij
and the fixed-divisor twists are integral on the entire selected congruence
grid with total height O(L log L). This is a finite chart and transition
calculation, not a new transcendence estimate.
