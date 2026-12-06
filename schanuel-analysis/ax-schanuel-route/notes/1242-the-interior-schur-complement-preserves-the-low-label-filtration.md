# The interior Schur complement preserves the low-label filtration

The filtration property observed in Note 1241 is an all-order identity.
Moreover every associated-graded diagonal block of the Schur complement has
full possible rank.  Both facts follow from one coefficient calculation and
the strict sign regularity of the reciprocal-factorial kernel.

## 1. Universal row and column labels

Put

\[
                         L_0=D-1=2s.
\]

Represent a cleared-denominator `v=1` column by a slope `lambda` and a
polynomial

\[
 P(z)=\gamma z^\mu+\text{higher terms},
 \qquad\gamma\ne0.                                  \tag{1}
\]

Define its low label by

\[
                         H_c=2\lambda+\mu-L_0.       \tag{2}
\]

For an actual target row `(q,d)`, put

\[
                         H_r=2q-L_0-d.               \tag{3}
\]

The Hermite level and requested polynomial degree are

\[
 n=d-q+\lambda=q-L_0-H_r+\lambda,                   \tag{4}
\]

\[
 k=d-2n=L_0+H_r-2\lambda.                           \tag{5}
\]

Subtracting (1)--(2) from (5) gives the key identity

\[
 \boxed{
                         k-\mu=H_r-H_c.}             \tag{6}
\]

Hence the entry is zero whenever `H_r<H_c`.

## 2. The associated-graded blocks are Hankel blocks

On `H_r=H_c=H`, equation (6) selects the least coefficient `gamma`, and
the entry is

\[
 \boxed{
 {\gamma\over(q-L_0-H+\lambda)!}.}                  \tag{7}
\]

Within one label block, distinct rows have distinct `q`, and normalized
columns have distinct `lambda`.  Therefore, after nonzero row and column
scalings and an order reversal, (7) is a minor of

\[
                         \left({1\over(r_i+c_j)!}\right)_{i,j}.     \tag{8}
\]

Note 1106 proves that every square minor of (8) is nonzero with controlled
sign.  Thus every diagonal label block has full possible rank.

## 3. Application to the explicit interior minor

For an interior column `(u,a)`, one has

\[
 \lambda=u-a,qquad \mu=a,qquad
 H_c=2u-a-2s.                                       \tag{9}
\]

For its selected row from Note 1236,

\[
 q=D+u_0,qquad d=2D+b,
\]

and therefore

\[
                         H_r=2u_0-b-2s.              \tag{10}
\]

Equations (9)--(10) are exactly the chain labels used in the block-Hankel
proof of Note 1236.  The interior square matrix `A` is block lower
triangular in `H`, with invertible Hankel diagonal blocks.  Consequently
`A^{-1}` is lower triangular in the same filtration.

## 4. Schur complementation

Write the combined high-tail matrix in blocks

\[
 \begin{pmatrix}A&C\\ B&D\end{pmatrix},
 \qquad S=D-BA^{-1}C.                               \tag{11}
\]

Every block map in (11) satisfies the support rule `H_r>=H_c`, and so does
`A^{-1}`.  Their composition therefore satisfies the same rule.  This
proves

\[
 \boxed{S[H_r,H_c]=0\quad\text{for }H_r<H_c}         \tag{12}
\]

at every order.

On a fixed label `H`, the diagonal block `S_H` is the Schur complement of
the interior pivot subminor inside the combined reciprocal-factorial
Hankel block (7).  Every minor of the latter is nonzero.  By the Schur
determinant identity, every maximal minor of `S_H` is a quotient of two
such nonzero Hankel minors.  Therefore

\[
 \boxed{
 \operatorname{rank}S_H
 =\min\{\#\text{remaining rows of label }H,
         \#\text{missing columns of label }H\}.}     \tag{13}
\]

This proves both all-order assertions in Section 2 of Note 1241.

## 5. What remains

The only remaining issue for missing-prefix independence is the mixed-label
splice: when a label has more columns than rows, the excess columns move to
larger labels through their higher polynomial coefficients.  The paired
staircase and the closed main Ferrers boundary are already explicit in
Notes 1240--1241.  It remains to exhibit the noncrossing path family across
those labels, or equivalently prove its interval Hall inequalities together
with the strict network minor.

The identities (4)--(6) and (9)--(10) are formalized in
`lean_checks/SchurFiltrationLabelCheck.lean`.
