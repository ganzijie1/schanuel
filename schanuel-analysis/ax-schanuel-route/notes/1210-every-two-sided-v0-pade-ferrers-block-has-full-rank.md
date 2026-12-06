# Every two-sided `v=0` Padé/Ferrers block has full rank

The finite source condition imposes both `a>=alpha` and `a<=A` in a fixed
slope sector.  Note 1137 treated the upper prefix.  The actual two-sided
Ferrers block also has full possible rank, with explicit witness signs.

Put `D=2s+1` and

\[
 F_{a,r}(z)=z^{a+r}(2+z)^r(1+z)^{D-a}.               \tag{1}
\]

The active chart consists of spine columns `F_(a,0)`, `2<=a<=D`, and arm
pairs

\[
 U_r=F_{D-r,r},\qquad L_r=F_{D-r-1,r},
 \quad1\le r\le s.                                   \tag{2}
\]

For integers `alpha<=A`, take the columns with

\[
                         \alpha\le a\le A             \tag{3}
\]

and coefficient rows

\[
                         \max(2,\alpha)\le d\le A.    \tag{4}
\]

## 1. The theorem

The coefficient matrix

\[
 ([z^d]F_{a,r})_{d,(a,r)}                              \tag{5}
\]

on (3)--(4) has rank equal to the minimum of its number of rows and
columns.  In particular every rational source/slope Ferrers block occurring
in the finite attachment problem has no accidental rank loss.

## 2. Low rows: the spine flag

For `r=0`,

\[
 F_{a,0}=z^a(1+z)^{D-a}.                              \tag{6}
\]

Its lowest term is `z^a` with coefficient one.  Hence the spine columns
`a=max(2,alpha),...,min(A,D)` on the matching rows form a lower triangular
matrix with diagonal one.  If `A<=D`, these columns alone give full row
rank.

## 3. High rows: paired arm flags

Set

\[
                         Y=(1+z)(2+z)=z^2+3z+2.        \tag{7}
\]

Then

\[
 U_r=z^D Y^r,
 \qquad L_r=z^{D-1}(1+z)Y^r,                         \tag{8}
\]

and the exact difference is

\[
                         L_r-U_r=z^{D-1}Y^r.          \tag{9}
\]

Thus, on rows above `D`, the ordered transformed pair

\[
                         (L_r-U_r,U_r)                \tag{10}
\]

has distinct top degrees `D+2r-1,D+2r`, both with leading coefficient one.
For the first `2k` high rows and the first `k` arm pairs, (10) is triangular
with determinant one.  Returning to the original pair order `(U_r,L_r)`
gives

\[
 \boxed{\det H_{2k}=(-1)^k.}                          \tag{11}
\]

For the first `2k+1` high rows, append `U_(k+1)`.  Its coefficient at degree
`D+2k+1`, one below its top degree, is `3(k+1)`.  Hence

\[
 \boxed{\det H_{2k+1}=(-1)^k\cdot3(k+1).}            \tag{12}
\]

Both witnesses are nonzero over `Q`, and (11)--(12) include the sign caused
by sorting the original arm columns.

## 4. Assembly for arbitrary lower cut

If `A>D`, the spine columns vanish on every high row.  The complete selected
minor is therefore block upper triangular:

\[
 \begin{pmatrix}
  \text{unit spine triangle}&*\\
  0&\text{arm prefix minor}
 \end{pmatrix}.                                      \tag{13}
\]

The lower bound `a>=alpha` retains either

1. all `s` arm pairs; or
2. the first `k-1` complete pairs and the single column `U_k`; or
3. no arms.

These are exactly the even/odd prefix configurations of (11)--(12).
Restricting the number of high rows selects the corresponding shorter
prefix.  Therefore the high block has rank equal to the minimum of its row
and column counts.  Combining it with the unit spine triangle proves the
theorem.

## 5. Consequence for the attachment proof

The rational Popov projection in every slope sector can now be chosen with
explicit Ferrers pivots and known signs.  Together with the exact Hankel
tensor formula of Note 1208, this removes the main ambiguity in identifying
the actual quotient with reciprocal-factorial Ferrers blocks: the rational
elimination cannot create a hidden zero or an uncontrolled column-order
sign.
