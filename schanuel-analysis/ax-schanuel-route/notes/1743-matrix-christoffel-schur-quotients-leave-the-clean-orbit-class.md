# Note 1743. Matrix-Christoffel Schur quotients leave the clean orbit class

## 1. Verdict

The clean `T=r-1` theorem is hereditary under consecutive row windows only
in a larger class of **matrix-Christoffel transformed weights**.  It is not
hereditary inside the original orbit class

\[
 \beta_{i,j}=i+\alpha j,\qquad y_{i,j}=b^i\Theta^j.       \tag{1.1}
\]

Eliminating one paired jet block sends `y` to a fractional linear function

\[
 y'={q_{10}(\beta)+q_{11}(\beta)y
        \over q_{00}(\beta)+q_{01}(\beta)y},             \tag{1.2}
\]

where the `q_ab` are polynomials determined by the pivot columns.  This is
an exact Schur-quotient identity, not a dimension count.  Generically (1.2)
is not `b'^i Theta'^j`; an explicit `r=3` clean-grid pivot already violates
the geometric progression identity on the next layer.

Thus the proved clean coefficient-rank theorem cannot be iterated as a
black box.  A precise iterable replacement would have to prove the same
rank theorem uniformly along the matrix-Christoffel orbit (1.2), or find a
pivot rule for which every matrix polynomial below is diagonal-scalar.

## 2. Paired Hermite jets

Put

\[
 g_T(x,y)=
 (1,x,\ldots,x^{T-1},y,yx,\ldots,yx^{T-1})^t.           \tag{2.1}
\]

The augmented Hermite column of Note 1728 is `g_T` together with the extra
top entry `x^T`.  Fix `2m` pivot pairs
`P={(x_p,y_p):1<=p<=2m}` and assume

\[
 B_P=(g_m(x_p,y_p))_{p\in P}                             \tag{2.2}
\]

is invertible.  Consider

\[
 \mathcal N_P=\{(a,c):\deg a,\deg c\le m,
                 \ a(x_p)+y_pc(x_p)=0\ (p\in P)\}.      \tag{2.3}
\]

The `2m` independent conditions leave dimension two.  There is a unique
basis whose degree-`m` coefficient vectors are `(1,0)` and `(0,1)`.  Write
it as the rows of

\[
 Q_P(x)=\begin{pmatrix}q_{00}(x)&q_{01}(x)\\
                        q_{10}(x)&q_{11}(x)
        \end{pmatrix},                                  \tag{2.4}
\]

so that

\[
 Q_P(x_p)\binom1{y_p}=0.                                \tag{2.5}
\]

This is the two-component analogue of the scalar nodal polynomial in the
ordinary Vandermonde Schur identity.

## 3. Exact Schur-quotient identity

Let `T>m`.  In

\[
 h_T(x,y)=(1,x,\ldots,x^T,y,yx,\ldots,yx^{T-1})^t,      \tag{3.1}
\]

use the `2m` rows of `g_m` and the pivot columns `P` as the first Schur
block.  Put

\[
 \binom{\rho_0(x,y)}{\rho_1(x,y)}
 =Q_P(x)\binom1y.                                       \tag{3.2}
\]

Then the Schur quotient is related by one invertible row transformation,
independent of the remaining column, to

\[
 (\rho_0,x\rho_0,\ldots,x^{T-m}\rho_0,
   \rho_1,x\rho_1,\ldots,x^{T-m-1}\rho_1)^t.            \tag{3.3}
\]

Where `rho_0 != 0`, this is a column scaling by `rho_0` of

\[
 h_{T-m}(x,y'),\qquad y'=\rho_1/\rho_0.                 \tag{3.4}
\]

To prove (3.3), identify a row with a pair `(a,c)` and its evaluation with
`a(x)+yc(x)`.  The Schur-quotient rows are exactly the pairs in the row
space of (3.1) which vanish on `P`.  The pairs

\[
 x^t(q_{00},q_{01}),\quad0\le t\le T-m,
 \qquad
 x^t(q_{10},q_{11}),\quad0\le t<T-m                    \tag{3.5}
\]

all vanish on `P`, obey the asymmetric degree bounds of (3.1), and are
linearly independent by the normalized leading coefficient matrix in
(2.4).  Their number is `2(T-m)+1`, exactly the quotient dimension.

This is genuine heredity, but in the larger class (1.2).  Successive
blocks multiply `2` by `2` polynomial matrices instead of reproducing the
original scalar orbit weights.

## 4. Why raw shifted windows looked clean

Before Schur complementation,

\[
 (x^a,\ldots,x^{a+m},yx^c,\ldots,yx^{c+m-1})^t
 =x^a h_m(x,yx^{c-a}).                                  \tag{4.1}
\]

Thus equally shifted windows are copies of the clean block, up to column
scalings.  The row intervals

\[
 [um,(u+1)m]\quad\hbox{and}\quad[um,(u+1)m-1]           \tag{4.2}
\]

tile the top and bottom jets with one shared top endpoint and preserve the
raw weights.  But that shared row is eliminated only once.  The actual
interface state is the Möbius transform (1.2), so raw window equality does
not prove Schur heredity inside the clean class.

Unequal shifts already change the weight to `yx^(c-a)`.  The finite
difference used in Note 1732 satisfies

\[
 \sum_{i=0}^m(-1)^{m+i}{m\choose i}b^{m-i}b^if(z+i)
 =b^m\Delta^m f(z).                                     \tag{4.3}
\]

It vanishes for `deg f<m`, but for `f(z)=zA(z)`, `deg A=m-1`, the right
side is `b^m m! [z^(m-1)]A`, generically nonzero.  Hence the zero-residue
elimination is not invariant under even a one-power contamination.

## 5. Generic two-pivot obstruction

For `m=1`, take pivots `(0,1)` and `(1,b)`, `b!=1`.  Then

\[
 Q_P(x)=
 \begin{pmatrix}
 x+1/(b-1)&-1/(b-1)\\
 b/(b-1)&x-b/(b-1)
 \end{pmatrix}.                                         \tag{5.1}
\]

On the rest of the bottom orbit `(x,y)=(i,b^i)`, (3.4) gives

\[
 y'_2=-b,\quad
 y'_3=-{b(2b+1)\over b+2},\quad
 y'_4=-{b(3b^2+2b+1)\over b^2+2b+3}.                   \tag{5.2}
\]

Their geometric-progression defect is

\[
 y'_2y'_4-(y'_3)^2
 =-{b^2(b-1)^3(b+1)\over
       (b+2)^2(b^2+2b+3)},                              \tag{5.3}
\]

nonzero for every real `b>1`.  No scalar-base renaming returns the quotient
to `b'^i`, even on one layer.

There is also a counterexample in the first genuinely iterable grid.  Take
`r=3`, `m=2`, `alpha=2/7`, `b=3` and pivots

\[
 P=\{(0,2),(1,2),(2,2),(1,0)\}.                        \tag{5.4}
\]

For the paired degree-`<2` matrix,

\[
 \det B_P={24\over7}\Theta^2(5\Theta^2-9),             \tag{5.5}
\]

so the quotient is defined generically.  Evaluating (3.4) on `(i,1)`,
`i=0,1,2`, gives

\[
 y'_{0,1}y'_{2,1}-(y'_{1,1})^2\ne0                     \tag{5.6}
\]

as a rational function of `Theta`.  Its numerator contains the nonzero
factor `-144 Theta^4(5Theta^2-9)^2` times a nonzero degree-eight polynomial.
This is an exact clean-grid counterexample, not an abstract block analogy.

## 6. The precise replacement theorem

Iteration to `T=s(r-1)` would follow from:

> **Matrix-Christoffel hereditary rank theorem.**  For every admissible
> sequence of paired pivot sets, apply (2.4) successively and replace the
> orbit weights by (3.4).  The corresponding clean adjacent-star
> coefficient determinant remains nonzero after each transform, and its
> selected minor is compatible with the next pivot deletion.

This target is narrower than arbitrary deleted-column heredity: the only
new weights are explicit products of the matrices `Q_P`.  It is strictly
stronger than Note 1740, since (5.3) prevents reduction by renaming `b` and
`Theta`.

A special pivot rule forcing `Q_P(x)=s_P(x)C_P` with constant invertible
`C_P` would also suffice.  But (2.5) would force `s_P(x_p)=0` at all `2m`
distinct pivot abscissae.  Since `deg s_P<=m`, this is impossible for a
nonzero normalized matrix polynomial.  The useful state space is genuinely
matrix-valued.

## 7. Checker

`tools/check-matrix-christoffel-schur-heredity.py` verifies the module-basis
Schur identity in an exact `m=2,T=4` packet, the two-pivot formula (5.1),
the defect (5.3), the finite-difference spill, and the genuine `r=3`
clean-grid defect (5.5)--(5.6).  The all-size identity is the
dimension-and-leading-term proof in Section 3.
