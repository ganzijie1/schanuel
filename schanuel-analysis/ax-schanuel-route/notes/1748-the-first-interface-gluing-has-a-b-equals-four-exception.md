# Note 1748. The first interface gluing has a `b=4` exception

## 1. Verdict

The rank-two local block of Note 1747 does not glue uniformly to the
single natural interface direction left by the preceding `m=1` block.
The actual `3` by `3` coefficient determinant is

\[
 \boxed{
 -b^6(b-1)^6(b-4)
 (\alpha+1)(\alpha+2)^3(\alpha+3).}                    \tag{1.1}
\]

Consequently it is nonzero for `b>1` and irrational real `alpha` except at
the genuine positive anchor `b=4`.  At `b=4` the interface polynomial is
an explicit constant combination of the two local residuals, so this is
not a loose factor introduced by normalization.

There is also a minimal local repair.  Retaining the next top interface
cofactor gives a `3` by `4` packet whose alternative maximal minor is

\[
 b^6(b-1)^6(\alpha+1)(\alpha+2)^3(\alpha+3),            \tag{1.2}
\]

with no extra positive-`b` root.  This proves that one additional interface
direction repairs the smallest packet.  It does not prove that the global
economic construction supplies that second direction with compatible
columns and height.

## 2. The real quotient rows

Keep the previous pivots `(0,1),(1,b)` and the matrix

\[
 Q(x)=\begin{pmatrix}
 x+1/(b-1)&-1/(b-1)\\
 b/(b-1)&x-b/(b-1)
 \end{pmatrix}.                                         \tag{2.1}
\]

For an orbit column `(x,y)`, put

\[
 (\rho_0,\rho_1)^t=Q(x)(1,y)^t.                         \tag{2.2}
\]

After eliminating the paired rows `1,y` and the two pivot columns from the
five-row Hermite column

\[
 (1,x,x^2,y,yx)^t,                                      \tag{2.3}
\]

the exact Schur row basis from Note 1743 is

\[
 R_0=\rho_0,\qquad R_1=x\rho_0,
 \qquad R_2=\rho_1.                                     \tag{2.4}
\]

Here `R_0` is the shared top endpoint of the first block; `R_1,R_2` are
the new top and bottom rows.  Thus the phrase “interface direction” has a
literal row meaning in this packet.

## 3. High columns and their interface cofactors

Use the two high columns of Note 1747,

\[
 H_2=C(2+\alpha,b^2\Theta),\qquad
 H_3=C(3+\alpha,b^3\Theta),                              \tag{3.1}
\]

where

\[
 C(x,y)=(\rho_0,x\rho_0,\rho_1)^t.                      \tag{3.2}
\]

Write their cross product as

\[
 W=H_2\mathbin\times H_3=(W_0,W_1,W_2)^t.              \tag{3.3}
\]

The first component

\[
 W_0=\det\begin{pmatrix}
 (R_1H_2)&(R_1H_3)\\(R_2H_2)&(R_2H_3)
 \end{pmatrix}                                          \tag{3.4}
\]

is exactly the cofactor dual to the retained interface row `R_0`.  This is
the missing direction which was not included in the `3` by `2` local
coefficient matrix of Note 1747.  The second component `W_1`, dual to the
next top row, will give the minimal repair.

For the two low alternatives

\[
 L_2=C(2,b^2),\qquad L_3=C(3,b^3),                      \tag{3.5}
\]

the local residuals are the actual contractions

\[
 p_s=W\mathbin\cdot L_s
     =\det(H_2,H_3,L_s),\qquad s=2,3.                   \tag{3.6}
\]

Thus all three columns used below arise from the same literal quotient
matrix: one interface cofactor and two adjacent residuals.

## 4. The `3` by `3` gluing determinant

Use the polynomial normalizations

\[
 I_0=(b-1)^2W_0,qquad
 \widehat p_s={b-1\over b}p_s.                          \tag{4.1}
\]

Each is in `Q(alpha,b)[Theta]_{<=2}`.  Define the actual gluing matrix

\[
 \mathcal G_0=
 \bigl([\Theta^d]F\bigr)_
 {0\le d\le2,\ F\in(I_0,\widehat p_2,\widehat p_3)}.   \tag{4.2}
\]

Exact expansion and factorization give (1.1):

\[
 \det\mathcal G_0
 =-b^6(b-1)^6(b-4)
 (\alpha+1)(\alpha+2)^3(\alpha+3).                     \tag{4.3}
\]

The factors `alpha=-1,-2,-3` are inherited abscissa collisions between
the new high pair and the preceding/low consecutive nodes.  The factors
`b=0,1` are orbit degeneracies.  The remaining `b=4` factor is new and is
not a node collision.

For `b>1` and irrational real `alpha`, every factor in (4.3) except `b-4`
is nonzero.  Therefore the answer to the proposed uniform gluing question
is negative.

## 5. The failure at `b=4` is exact

At `b=4`, coefficient-vector equality in `Q(alpha)^3` gives

\[
 \boxed{I_0=-12\widehat p_2+{4\over3}\widehat p_3.}     \tag{5.1}
\]

The coefficients are even independent of `alpha`.  Hence the single
interface direction lies in the transformed local span for every
noncollision `alpha`; the rank really drops from three to two.

This phenomenon could not be seen from the local rank-two theorem.  The
local columns remain independent at `b=4`; it is their transversality to
the inherited interface which fails.

## 6. The next minimal packet

Retain also the cofactor dual to `R_1` and normalize it by

\[
 I_1=(b-1)W_1.                                          \tag{6.1}
\]

The enlarged coefficient packet is

\[
 \mathcal G_{01}=
 \bigl([\Theta^d]F\bigr)_
 {0\le d\le2,\ F\in(I_0,I_1,\widehat p_2,\widehat p_3)}.
                                                               \tag{6.2}
\]

Its alternative maximal minor is

\[
 \boxed{
 \det\bigl([\Theta^d]F\bigr)_
 {0\le d\le2,\ F\in(I_1,\widehat p_2,\widehat p_3)}
 =b^6(b-1)^6
  (\alpha+1)(\alpha+2)^3(\alpha+3).}                   \tag{6.3}
\]

Thus `G_01` has row rank three for every `b>1` and irrational real
`alpha`, including `b=4`.  One extra interface direction is both necessary
at `b=4` for this choice and sufficient in the exact smallest packet.

Equation (6.3) is a local compound statement.  A global block induction
must still show that `I_1` is legally supplied by the preceding chart
family after its columns have been used, and that retaining it does not
reintroduce the resource or diagonal-specialization obstruction of Note
1734.  No such all-block theorem is claimed here.

## 7. Checker

`tools/check-first-interface-gluing.py` constructs the quotient columns,
cross product, residual contractions, and coefficient matrices directly.
It verifies (4.3), the exact relation (5.1), the repaired minor (6.3), and
nonvanishing at positive rational samples including `b=4`.  No formula is
inserted as an unverified input.
