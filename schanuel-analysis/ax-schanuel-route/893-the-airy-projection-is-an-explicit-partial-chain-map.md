# The Airy projection is an explicit partial chain map

## Status

- **THEOREM:** the Padé lift matrix and the companion return matrix have an
  exact common source map; no comparison theorem is needed for this square.
- **REDUCTION:** the remaining mapping-cone construction is concentrated in
  the boundary/residual degree, not in the Airy rows.
- **OPEN:** add the residual-line morphism and prove the resulting cone has
  only the prescribed rank-one generic cohomology.

## 1. The common-source square

Let (pi_A:A^4\to A^2) select the two Airy coordinates (the second and
third rows in the ordering of Note 845):

  pi_A = [[0,1,0,0], [0,0,1,0]].

By definition of the lift matrix,

  U_L = pi_A Sigma_L.                                      (1.1)

Set

  F_(L,T) = M_T pi_A : A^4 -> A^2,
  d_(L,T) = M_T U_L : A^3 -> A^2.

Then the square

  A^3 --Sigma_L--> A^4
   | id              | F_(L,T)
   v                 v
  A^3 --d_(L,T)--> A^2

commutes exactly:

  F_(L,T) Sigma_L = M_T pi_A Sigma_L = M_T U_L = d_(L,T). (1.2)

This is an algebraic identity over the same coefficient ring. It holds before
localization, before choosing a Smith basis, and at every Hasse order after
the bounded horizontal gauge of Note 808.

## 2. Generic ranks

On the etale open, (Sigma_L) has rank three and (U_L) has rank two.
For a generic point, (M_T) is invertible, so (d_{L,T}) has rank two. Thus

  coker(Sigma_L) has rank one,
  coker(d_(L,T)) has rank zero,
  ker(d_(L,T)) has rank one.                              (2.1)

The square therefore identifies the only new generic obstruction with the
source kernel of the companion block and the residual cokernel line of the
Padé block. The missing degree in the full cone must pair these two lines
through the marked endpoint Yoneda entry.

## 3. Required residual completion

The full filtered map should extend the square by a line (B_L) and a map

  eta_(L,T): ker(d_(L,T)) -> B_L,

such that, after the marked endpoint trivialization,

  eta_(L,T)(v_T) is a unit for the residual kernel generator (v_T). (3.1)

The construction must retain this pairing as a module map, not replace
(v_T) by the integral source vector of height (T\log q). The Cartan
left-selector of Notes 875 and 878 is the proposed bounded realization of
the dual pairing.

## 4. Consequence

The Airy part of the determinant-functor chain map is no longer conjectural:
it is the explicit square (1.2). The remaining proof obligation is now a
single residual completion theorem: extend (1.2) across the boundary line,
verify (3.1), and check that the cone's generic cohomology is exactly the
one residual line required by the Ax--Schanuel exit.

