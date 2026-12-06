# The boundary-complement row completes the full-rank filtered map

## Status

- **THEOREM:** the first row of the Pade lift is an explicit complement to
  the two Airy rows on the etale open.
- **REDUCTION:** adjoining this row to the companion-transformed Airy rows
  gives a generically invertible `3 by 3` matrix with the desired filtered
  high quotient; the framed Yoneda term is a unipotent row gauge.
- **OPEN:** identify the resulting filtered determinant section with the
  cross-Fitting Plucker section globally.

## 1. Boundary complement

Write the lift matrix in row blocks

  Sigma_L = [ R_L ; U_L ],

where `R_L` is its first row and `U_L` its two Airy rows. On the etale open
of Note 845, `det(S_L)` is a unit, so the three rows are a basis. In
particular, `R_L` detects the one-dimensional kernel of `U_L`; the cofactor
row `beta_L` cannot do this because `beta_L Sigma_L=0`.

## 2. Full-rank filtered candidate

Let `h_T` be the `1 by 2` upper-right block of the full framed power
`Phi_hat^T` in Note 895. Define

  G_(L,T) = [ M_T U_L ; R_L + h_T M_T U_L ].             (2.1)

The lower row is a unipotent framed modification of `R_L`. Therefore

  det(G_(L,T)) = det(M_T) det([U_L;R_L])
                 = +/- det(M_T) det(S_L).               (2.2)

The matrix is generically invertible, so the one-dimensional source kernel of
the two-row map `M_T U_L` has been removed by the boundary complement.

## 3. Filtered Fitting data

Filter the target by its last (boundary) row. The associated Airy quotient is
the two-row matrix `M_T U_L`, and the right inverse of `U_L` from Note 849
gives

  Fitt_1(M_T U_L)=J_T,
  Fitt_2(M_T U_L)=D_T.                                   (3.1)

The lower row operation involving `h_T` is filtered-unipotent, so it does
not change these ideals or the quotient metric. The finite high quotient is
therefore still `Q_T=D_T J_T^(-1)`, while the full matrix is generically
invertible and has no residual source kernel.

## 4. Relation to the cofactor line

The line `coker(Sigma_L)` is dualized by `beta_L`, and the boundary complement
`R_L` supplies the missing source direction in (2.1). The desired global
chain map must show that the determinant section obtained from the filtered
matrix `G_(L,T)`, after replacing the boundary row by the cofactor line, is
exactly the cross-Fitting Plucker section of Note 885. This is the remaining
same-period identification; no new local Smith calculation is needed.

