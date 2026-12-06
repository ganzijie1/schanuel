# The level nesting is an explicit vanishing-border condition

## 1. Audit result

The nesting used as (12) in Note 1130,

\[
 K_{m+1}\subseteq K_m,
\]

does not yet have an all-page proof.  Note 1084 has status "exact
computation over `F_1000003`" and verifies the inclusion only on the
audited pages through `s<=4`.  Later notes reuse the phrase "established
inclusion", but do not add a uniform argument.

The canonical source transport is not by itself such an argument.  It
makes the lower block common, but leaves two different boundary blocks
`C_m` and `C_(m+1)`.  In general

\[
 \lambda C_{m+1}\in\operatorname{row}P
\]

does not imply

\[
 \lambda C_m\in\operatorname{row}P.
\]

## 2. Exact inverse-system reformulation

Let `X` have full column span `ker P` and put

\[
 E_j=C_jX,
 \qquad K_j=\ker(E_j^T).
\]

Here `E_j` has boundary rows and inverse-system probe columns.  Therefore
finite-dimensional duality gives the exact equivalence

\[
 \boxed{K_m\subseteq K_h
 \iff \operatorname{col}E_h\subseteq\operatorname{col}E_m.} \tag{1}
\]

Thus the inverse system makes every entry explicit, but it does not prove
(1).  Separate rank formulas for `E_h` and `E_m` are not enough: the
relative position of their column spaces is essential.  Equivalently one
may write

\[
 \operatorname{row}(E_h^T)\subseteq\operatorname{row}(E_m^T),
\]

but the transposes cannot be omitted.  The untransposed row-space inclusion
stated in Note 1118, equation (4), is not equivalent to kernel nesting.

This is already visible in `2 x 2` matrices.  Take

\[
 E_m=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad
 E_h=\begin{pmatrix}0&0\\1&0\end{pmatrix}.
\]

Their untransposed row spaces are equal, but
`ker(E_m^T)=span(e_2)` and `ker(E_h^T)=span(e_1)`, so neither kernel is
contained in the other.  Conversely, with three probe columns,

\[
 E_m=\begin{pmatrix}1&0&0\\0&1&0\end{pmatrix},\qquad
 E_h=\begin{pmatrix}0&0&1\\0&0&0\end{pmatrix},
\]

one has `ker(E_m^T)=0 subset ker(E_h^T)`, while
`row(E_h)=span(e_3)` is not contained in
`row(E_m)=span(e_1,e_2)`.

The distinction is not merely abstract.  In the actual modular matrices at
`s=2`, consecutive levels `h=0,m=1` give

\[
 \operatorname{rank}E_0=31,
 \qquad \operatorname{rank}E_1=34.
\]

Exact elimination over `F_1000003` gives

\[
 \operatorname{col}E_0\subseteq\operatorname{col}E_1,
 \qquad
 \operatorname{row}E_0\not\subseteq\operatorname{row}E_1.
\]

The same row-space failure occurs at every adjacent pair audited for
`s=3,4`.  Thus `s=2,m=1` is already an actual-chart counterexample to the
untransposed row-space sentence, while still supporting the correct finite
column-space nesting.

## 3. The missing bordered-minor identities

Put `r=rank(E_m)`.  Choose row and column sets `I,J`, both of cardinality
`r`, such that

\[
 A=E_m[I,J],\qquad \det A\ne0. \tag{2}
\]

The columns `E_m[:,J]` form a basis of `col(E_m)`.  Hence (1) is equivalent
to the entrywise identity

\[
 \boxed{
 E_h-E_m[:,J]A^{-1}E_h[I,:]=0.} \tag{3}
\]

After clearing the old pivot denominator, the exact polynomial condition is

\[
 \boxed{
 (\det A)E_h
 -E_m[:,J]\operatorname{adj}(A)E_h[I,:]=0.} \tag{4}
\]

Equivalently, for every boundary row `a` outside `I` and every probe column
`t`,

\[
 \boxed{
 \det\begin{pmatrix}
 A&E_h[I,t]\\
 E_m[a,J]&E_h[a,t]
 \end{pmatrix}=0.} \tag{5}
\]

Therefore a complete all-page proof of nesting requires two logically
different ingredients:

1. one nonzero maximal pivot minor (2), with the asserted value of `r`;
2. all relative bordered minors (5) vanish.

The nonzero Ferrers minors studied for shell rank do not imply the vanishing
family (5).  Conversely, (2) and (5) prove the desired column-space inclusion
immediately, with no appeal to finite experiments.

For the consecutive nesting used in Note 1130 take `h=m-1`.  Proving this
for every `m` gives `K_m subset K_h` for every `h<m` by transitivity.

## 4. What the Ferrers mask does and does not force

Let `S_j` be the set of boundary rows on which `E_j` is nonzero.  The
finite actual matrices have monotone activation

\[
 S_h\subseteq S_m\qquad(h<m). \tag{6}
\]

Thus `E_h[a,:]=0` on every newly activated row
`a in S_m setminus S_h`.  In the border formula (5), this makes the final
entry zero.  It does not by itself make the determinant zero: the Schur
term

\[
 E_m[a,J]A^{-1}E_h[I,t] \tag{7}
\]

could still be nonzero.  It vanishes by support triangularity precisely
when the expression of every nonpivot new row through the pivot rows uses
only other new rows.  Equivalently, the row-dependence space of `E_m` has
no backflow from `S_m setminus S_h` into `S_h`.  This is the exact extra
relative-minor condition; monotonicity of the zero pattern alone is
insufficient.

The first nontrivial finite border occurs at `s=4,h=0,m=1`.  With the
canonical RREF chart over `F_1000003`, the unique nonzero nonpivot row is
the current row `(33,6)`, and exact modular coefficients reconstruct as

\[
 E_1(33,6)={1\over2}E_1(30,3)-{3\over2}E_1(32,5). \tag{8}
\]

Both right-hand rows are newly activated, so

\[
 E_0(30,3)=E_0(32,5)=E_0(33,6)=0. \tag{9}
\]

Accordingly its border identity is the support-triangular cancellation

\[
 0-{1\over2}0+{3\over2}0=0. \tag{10}
\]

For `s=2,3`, and for the later audited levels where every nonzero row of
`E_m` is a pivot row, all borders outside the pivot set are already zero
rows.  Equation (8) is therefore the smallest actual nonzero row relation
whose border must be checked.

The deficit-two symbol of Note 1130 does not prove the all-deficit
no-backflow assertion.  It controls one low-deficit endpoint chain and the
single logarithmic probe.  Conditions (3)--(5) quantify over every probe
column and every Ferrers row, including high-deficit rows.  An all-page
proof must establish (7)=0 for those rows, or prove a uniform block-
triangular pivot theorem whose new-row relations are confined to the new
activation block.

## 5. Consequence for the deficit-two result

The endpoint-logarithm vector of Note 1130 still proves unconditionally

\[
 Py_0=0,
 \qquad
 \widehat C_my_0=\sum_{j=0}^m b_j(B-1)e_{(B+j,2)}. \tag{11}
\]

For `m=0` this proves the base deficit-two coloop.  For `m>0`, (11) gives
only one triangular linear relation among the first `m+1` deficit-two
coordinates of a vector in `K_m`.  Killing the earlier coordinates uses
nesting, or an independent family of inverse-system probes.  Thus the
higher-level coloop theorem is presently conditional precisely on (3),
equivalently (5); the finite `s<=4` audit must not be substituted for that
identity.
