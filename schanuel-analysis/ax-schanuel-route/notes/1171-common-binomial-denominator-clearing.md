# Common binomial denominator clearing at (t=2)

Formula (1) of Note 1170 has a common negative-power factor
\((1+2w)^{-a}).  Since (0\le a\le D=2s+1), multiply every column by
the same formal unit

\[
 C_D(w)=(1+2w)^D.
\]

The transformed column is

\[
 \widetilde G_{a,r,v}(w)=
 4^r w^{a+r}(1+w)^r(1+2w)^{D-a}
  (e^{2w^2}-1)^v,                            \tag{1}
\]

whose coefficients are all nonnegative.  Multiplication by (C_D) is a
unit lower-triangular Toeplitz operator with diagonal (1).  Therefore it
does not change a packet determinant after the preceding packet eliminations
have made the residual columns vanish on all earlier rows: on that residual
quotient, the operator restricts to an invertible triangular map.

This reduces the exact packet lifting problem to a nonnegative coefficient
matrix built from the factors in (1).  The remaining issue is strictness of
its selected minors.  Entrywise nonnegativity is insufficient by itself;
one still needs either an LGV network for the packet columns or an explicit
unitriangular factorization into Pascal/Stirling blocks.  The formula does,
however, remove the alternating binomial denominator from the exact
specialized problem and is compatible with the relative-shear filtration.

