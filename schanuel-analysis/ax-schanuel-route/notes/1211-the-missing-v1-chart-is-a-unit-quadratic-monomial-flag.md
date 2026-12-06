# The missing `v=1` chart is a unit quadratic-monomial flag

The full missing chart of Note 1206 has an integral normal form relative to
the interior spine.  It is compatible with the reciprocal-factorial tensor
once columns are aligned by the slope coordinate `lambda=u-a`.

## 1. Interior spine quotient

After clearing the common denominator `(1+z)^(2s+1)`, the interior spine
polynomials are

\[
 z^a(1+z)^{2s+1-a},\qquad0\le a\le2s-3.              \tag{1}
\]

Their lowest coefficients on rows `0,...,2s-3` form a unit lower triangle.
Thus these rows eliminate the interior spine without changing signs.

For arm depth `m`, the upper and lower missing polynomials are

\[
 A_m=z^{2s-1}(2+z)^{m-1}(1+z)^{m+1},                 \tag{2}
\]

\[
 B_m=z^{2s-2}(2+z)^{m-1}(1+z)^{m+2}.                 \tag{3}
\]

Put

\[
                         Y=(1+z)(2+z).                \tag{4}
\]

Then

\[
 B_m-A_m=z^{2s-2}(1+z)^2Y^{m-1},
 \qquad
 A_m=z^{2s-1}(1+z)^2Y^{m-1}.                         \tag{5}
\]

## 2. Unit quadratic-monomial theorem

After removing the common factor `z^(2s-2)(1+z)^2`, the transformed columns
are

\[
 1,z,Y,zY,\ldots,Y^{s-1},zY^{s-1}.                  \tag{6}
\]

Because `Y=z^2+3z+2` is monic quadratic, (6), in the displayed order, has
leading degrees

\[
                         0,1,2,3,\ldots,2s-2,2s-1   \tag{7}
\]

with leading coefficient one.  Hence its coefficient matrix on these rows
is triangular with determinant one.

Returning from each transformed pair `(B_m-A_m,A_m)` to the original order
`(A_m,B_m)` contributes one factor `-1`.  Therefore

\[
 \boxed{
 \det([z^d](A_1,B_1,\ldots,A_s,B_s))_{
       2s-2\le d\le4s-3}=(-1)^s.}                    \tag{8}
\]

This proves the missing-chart/interior-spine quotient is primitive and has
no hidden arithmetic factor.

## 3. Source-diagonal alignment

The Hankel tensor of Note 1208 uses

\[
                         \lambda=u-a.                 \tag{9}
\]

For a fixed `lambda`, the sources of the paired columns are

\[
 u_+=2s-m+\lambda,
 \qquad
 u_-=2s-m-1+\lambda=u_+-1.                           \tag{10}
\]

Thus the subtraction in (5) is an exact one-step radial source alignment,
not a formal mixing of different Hankel coefficients: both aligned columns
have the same factorial index `alpha+lambda`.

For a source prefix `0<=u<=U`, their `lambda` intervals are

\[
 I_{m,+}=[m-2s,\ U-2s+m],                             \tag{11}
\]

\[
 I_{m,-}=[m+1-2s,\ U-2s+m+1]=I_{m,+}+1.              \tag{12}
\]

On the overlap, (5)--(8) give the unit quadratic-monomial flag.  Exactly one
upper endpoint remains unmatched on the left and one lower endpoint remains
unmatched on the right.  As `m` varies, these endpoints form the nested
arm-tail Ferrers staircase of Note 1202.

## 4. Consequence

The attachment matrix now has the following proved interior factors:

1. the rational `v=0` two-sided Ferrers pivots of Note 1210;
2. the missing/interior `v=1` unit flag (8);
3. the reciprocal-factorial Hankel kernel of Note 1208;
4. strict sign regularity of every Hankel Ferrers minor from Note 1106.

Therefore the balanced Krylov theorem has been reduced to counting the
finite endpoint intervals (11)--(12) after the rational quotient.  No
unproved analytic or determinant nonvanishing remains in the interior.
