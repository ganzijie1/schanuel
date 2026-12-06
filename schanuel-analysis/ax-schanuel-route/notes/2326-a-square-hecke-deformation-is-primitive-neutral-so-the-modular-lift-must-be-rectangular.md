# A square Hecke deformation is primitive-neutral, so the modular lift must be rectangular

The factor `(1-q)^{b_m}` in Note 2325 is a genuine determinant factor, but
it is not automatically arithmetic gain.

Let a target matrix be affine in the hypothetical rational period,
\[
 M(c)=M_0+cM_1,                                      \tag{1}
\]
and let `U,V` be invertible rational square matrices independent of `c`.
Then
\[
 \det(UM(c)V)=\det(U)\det(V)\det M(c).               \tag{2}
\]
After clearing the common denominator of the two affine coefficients and
dividing their gcd, multiplication by the rational scalar in (2) changes
neither primitive coefficient.  Thus
\[
 \boxed{\operatorname {Prim}(\det(UM(c)V))
       =\operatorname {Prim}(\det M(c)).}             \tag{3}
\]

In particular, applying the full-rank Hecke operator `A_m(q_m)` as a square
row transformation makes its Fermat factor divide every coefficient for the
trivial reason that it multiplies the whole determinant.  That factor is
removed by primitive normalization.  This is exactly the basis-change
obstruction found for the completed Bernstein block in Note 2310.

Therefore Note 2325 should be read as a finite-state **local model**, not as
an irrationality gain.  A useful realization must violate the hypotheses of
(2) in a controlled way.  There are only two viable mechanisms:

1. start with more orbit/Hermite columns than rows, apply a Hecke transition,
   and take a noninvertible quotient or selected maximal minor;
2. build the cusp border and the two modular orbits in one complex so that
   `(1-q)` divides the evaluated determinant more deeply than it divides the
   affine coefficient.

Both mechanisms require an arithmetic saturation surplus in the maximal-
minor ideal.  This refines the next target to a **rectangular Hecke--Ferrers
complex with bordered orientation**, combining the lessons of Notes 2306,
2310, and 2323.  Any future candidate must be audited by primitive affine
pairs, not by its raw determinant valuation.

Checker: `tools/check-note2326-square-hecke-transforms-are-primitive-neutral.py`.

