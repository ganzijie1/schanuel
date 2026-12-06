# The source kernel of (M_TU_L) is fixed and does not carry (T)-depth

## Status

- **THEOREM:** over the fraction field, (ker(M_TU_L)=ker(U_L)) for every
  (T), because (M_T=C^T) is invertible there.
- **THEOREM:** over the integral domain, the torsion-free source kernel is the
  same saturated kernel; its primitive minor vector has height controlled by
  the Padé frame, not by (T).
- **CORRECTION:** the (T\log q) source-kernel height in the long Cartan
  presentation (J_q(0)) must not be charged to the three-channel source of
  (M_TU_L).
- **CONSEQUENCE:** the boundary complement (R_L) in Note 896 removes the
  only source relation without a depth-growing cost.

## 1. Kernel equality

Let (A) be the arithmetic domain, (K=\operatorname{Frac}(A)), and assume
(M_T\in M_2(A)) has nonzero determinant. Then (M_T) is invertible over
(K). For (v\in A^3),

  (M_TU_Lv=0) in (A^2)

if and only if (U_Lv=0) in (K^2), hence in (A^2) because (A) is a
domain. Therefore

  (\ker_A(M_TU_L)=\ker_A(U_L).                         \tag{1.1})

The equality is exact; it is not merely an equality of generic ranks.

## 2. Primitive generator and height

The two-row matrix (U_L) has a primitive right-kernel vector given by its
signed (2\times2) minors. Its entries are polynomials in the fixed Padé
channels, so their degree and height are (O_m(L)) and (O_m(L\log L)).
The matrix (M_T) changes the row lattice and its Fitting ideals, but cannot
change this source kernel.

The vector of height (T\log 7) in Note 875 is the cleared right kernel of
the long Cartan presentation (J_q(0)). It is a different presentation and
should not be charged to (M_TU_L).

## 3. Boundary completion

Since (R_L) complements (U_L) in (S_L), its pairing with the primitive
kernel vector is (pm\det(S_L)), a unit on the etale open. Therefore

  (G_{L,T}=[M_TU_L;R_L+h_TM_TU_L])

has full generic rank and removes the fixed source relation. The lower
unipotent term preserves the filtered quotient and is invisible there by
Note 898.

