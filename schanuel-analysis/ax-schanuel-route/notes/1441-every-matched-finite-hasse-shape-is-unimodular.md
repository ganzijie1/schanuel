# Every matched finite Hasse shape is unimodular

## 1. Arbitrary finite monomial shapes

Let `R` be a commutative ring, let `x in R`, and let

\[
                         G(t)\in tR[[t]].
\]

For a finite set \(W\subset\mathbf Z_{\geq0}^2\), use the same set for Hasse rows
and monomial columns:

\[
 M_W=\left([u^\beta t^s](x+u+G(t))^i(1+t)^j\right)_
 { (\beta,s)\in W,\ (i,j)\in W}.                     \tag{1.1}
\]

Order both sets first by their first coordinate and then by their second.
Then

\[
                         \boxed{\det M_W=1.}            \tag{1.2}
\]

In particular this holds for every finite Ferrers shape or monomial order
ideal.  In fact, downward closure is unnecessary.

To prove (1.2), group rows by `beta` and columns by `i`.  An entry vanishes
when `beta>i`, so the matrix is block upper triangular.  On the diagonal
`beta=i`, dependence on `x` and `G` disappears and the block on the fibre

\[
                         W_i=\{j:(i,j)\in W\}           \tag{1.3}
\]

is

\[
                         \left({j\choose s}\right)_{s,j\in W_i}. \tag{1.4}
\]

With the selected integers in increasing order, (1.4) is upper triangular
with diagonal one.  The product of the diagonal-block determinants is one.

Thus Note 1437 is not special to the total-degree simplex.  Its mechanism
is a matched-coordinate statement valid on every finite shape.

## 2. Nested lower sets and Fitting layers

Let `V subset W` be finite sets; in particular they may be nested monomial
lower sets.  Form the rectangular map with rows `V` and columns `W`.  Its
columns indexed by `V` are the unit matrix `M_V`, hence the map is split
surjective.  Its cokernel is zero, its kernel is free of rank `|W|-|V|`,
and all standard Fitting layers are the trivial zero/unit layers dictated
by rank.

Likewise, the full map on `W` is an isomorphism.  Under this isomorphism,
restriction to any nested chain

\[
                         V_0\subset V_1\subset\cdots\subset W \tag{2.1}
\]

is just a split coordinate flag.  Every successive kernel quotient is
free.  For a taller target containing the matched `W` rows, the first
rank-allowed Fitting ideal contains the unit minor `M_W`.

Consequently a complete lower-set restricted source cannot create a
nontrivial ordinary Fitting ideal.  The conclusion is stronger than “one
needs holes”: holes in a shape still do nothing if rows and columns retain
the same holed index set.  A genuine candidate must break the matched
packet, for example by:

1. using source and row shapes with no complete matched row subset;
2. imposing a weighted or non-coordinate lattice not related by a
   unimodular basis change;
3. quotienting by an additional algebraic relation; or
4. studying a normed/small-value invariant rather than ordinary rank and
   Fitting data.

## 3. Deleting holes and the exact Schur remainder

Fix a matched pivot shape `W`, put `U=M_W`, and let `b_e` be the jet column
of an extra monomial `e`.  Delete a pivot column `h in W` and insert `e`.
The replacement determinant is exactly

\[
                         c_{h,e}=(U^{-1}b_e)_h.         \tag{3.1}
\]

For hole sets `H` and equally many extra columns `E`, the determinant is
the corresponding minor

\[
                         \det (U^{-1}B_E)_{H,E}.        \tag{3.2}
\]

Equations (3.1)--(3.2) are the minimal Schur remainders.  They are
coordinates of the extra columns in the unit Hasse frame, not by
themselves height savings.

This distinction is invariantly visible: replacing `b_e` by
`b_e+a U_h` changes (3.1) by `a`.  Thus an unmatched deletion determinant
depends on the chosen lift of the extra column.  Only after a source
lattice and its allowed column operations are fixed can its index or norm
carry arithmetic content.

## 4. Small finite examples

Take the total-degree shapes `S_D`, an extra shell `i+j=D+1`, and work over
`Z[x,g_1,g_2,...]`.  For `D=1`, in the column order

\[
                         1,\ Y,\ X,
\]

the shell coordinates in the unit frame are

\[
\begin{array}{c|ccc}
 e&1&Y&X\\ \hline
 Y^2&-1&2&0\\
 XY&-x&x&1\\
 X^2&-x^2&0&2x
\end{array}                                             \tag{4.1}
\]

Hence deleting the `X` pivot and inserting `XY` still gives determinant
one.  Deleting `Y` and inserting `Y^2` gives determinant two; deleting `X`
and inserting `X^2` gives `2x`.  The latter two are nonunits over
`Z[x]`, but they are precisely the coordinate coefficients in (4.1), not
new common-vanishing orders.

For `D=2`, selected shell coordinates include

\[
\begin{aligned}
 Y^3&=1-3Y+3Y^2,\\
 XY^2&=x-2xY+xY^2-X+2XY,\\
 X^2Y&=x^2-x^2Y-2xX+2xXY+X^2,\\
 X^3&=x^3-3x^2X+3xX^2
\end{aligned}                                           \tag{4.2}
\]

at the level of their degree-at-most-two jet interpolation coordinates.
Again several possible hole replacements have unit determinant.

An exhaustive small audit gives:

\[
\begin{array}{c|c|c|c|c|c}
D&|H|&\text{cases}&0&\pm1&\text{nonunit}\\ \hline
1&1&9&2&2&5\\
1&2&9&0&1&8\\
2&1&24&8&3&13\\
2&2&90&26&3&61
\end{array}                                             \tag{4.3}
\]

Thus holes can yield zero, a unit, or a coordinate-dependent nonunit.
Nonunit does not mean useful: it may be an integer binomial coefficient or
a power of the moving centre `x`, and no archimedean contraction follows
from it.

The coefficients of `G` cancel from (4.1)--(4.2).  This reflects that the
adapted Hasse map is a unit change of local coordinates.  Specializing
`G` to a logarithm may introduce off-diagonal denominators in other bases,
but it does not alter the unit pivot or convert these coordinate
coefficients into surplus vanishing.

## 5. Verdict

For every finite matched shape, not merely every Ferrers shape,

\[
                         \det M_W=1.                   \tag{5.1}
\]

Complete lower-set source restrictions and all nested standard Fitting
layers therefore split.  Deleting holes only becomes a new problem when
the row/source mismatch and the integral lattice are fixed in a way that
forbids restoring a matched unit packet.  The determinant of a chosen
replacement is otherwise a coordinate coefficient of a Schur remainder,
not evidence of lower height or analytic smallness.

`tools/check-arbitrary-shape-hasse-unimodularity.py` verifies arbitrary
lower and holed shapes, nested split surjectivity, the one- and two-hole
Schur formulas, the tables (4.1)--(4.3), and invariance of the unit pivot
from the coefficients of `G`.
