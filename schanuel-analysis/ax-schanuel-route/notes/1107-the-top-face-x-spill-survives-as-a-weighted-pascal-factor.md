# The top-face x-spill survives as a weighted Pascal factor

Status: the first nontrivial top-face spill has been computed over the
rationals in the actual endpoint relation quotient.  The calculation uses
the full lower row image, not deletion of old labels.  At `s=n=3`, the
top-face coefficient `-2` survives after the triangular `T_3` relations
are included, so the `(1+x)^2` spill is not absorbed by `T_n`.  The complete
three-point component is exactly `(1,-3,-2)`, the first row of a general
weighted Pascal array.  That array is invertible after a diagonal scaling.
Thus the viable factorization is

\[
 \text{weighted Pascal top-face factor}
 \quad\times\quad
 \text{reciprocal-factorial Ferrers factor},
\]

not deletion of the top face.  Extending the factorization to all shells
requires proving that old-row Schur elimination does not merge distinct
quadratic components.

## 1. The exact quotient used in the experiment

Fix a page `s` and a shell distance `n`; its Stirling level is

\[
 m=s-n.                                                       \tag{1}
\]

Let `A_m` be the complete rational endpoint matrix at level `m`, using the
decreasing-`a` saturated chart, all lower rows, all old boundary layers,
and the current layer.  Let

\[
 P=(A_m)_{q<B}                                                 \tag{2}
\]

be the actual lower Toeplitz row matrix.  The source Stirling matrix is
removed by the exact block change of Note 1084, so the lower block is the
same at levels `m` and `m+1`.

The boundary-relation space is computed as

\[
 K_m=\operatorname {pr}_{boundary}\ker(A_m^T).                 \tag{3}
\]

This is equivalent to

\[
 K_m=\{\lambda:\lambda C_m\in\operatorname {row}P\}.           \tag{4}
\]

No boundary label is deleted.  Gaussian elimination is performed on the
source vectors, and only then is the relation projected to its boundary
coordinates.  The shell is the genuine quotient

\[
 \mathcal S_{s,n}=K_m/K_{m+1}.                                 \tag{5}
\]

For `n<=3`, normalize (5) on the proved Ferrers coordinates

\[
 T_{n,j}=(J-j,n+2-j),\quad0\le j<n,                            \tag{6}
\]

\[
 H_{n,b}=(J-(n-1)-b,2+b),\quad0\le b<\lceil n/2\rceil.         \tag{7}
\]

The first `n` normalized rows are the actual triangular family; the last
`ceil(n/2)` rows are the actual half family.  All calculations below occur
inside (5).

## 2. The top-face projection

For a half index `b`, put

\[
 q_0=J-(n-1)-b,\qquad d_0=2+b.                                 \tag{8}
\]

The quadratic component of Note 1091 has vertices

\[
 v_{\ell,r}=(q_0+2\ell+r,d_0+2\ell+r),
 \qquad0\le\ell\le b,\quad0\le r\le\ell.                      \tag{9}
\]

The branch `r=0` is the pure `Ty=x^2` branch.  Define the top face by

\[
 \partial_x\mathcal P_{n,b}
 =\{v_{\ell,r}:1\le r\le\ell\le b\}.                          \tag{10}
\]

Let `pi_top` be coordinate projection to (10).  The statement that the
`x` spill is absorbed by the triangular family would imply

\[
 \pi_{top}(H_{n,b})
 \in\operatorname {span}\{\pi_{top}(T_{n,j}):0\le j<n\}.       \tag{11}
\]

Because (6)--(7) are rows of the actual quotient (5), failure of (11) is a
valid obstruction to absorption.  It is not a comparison of raw labels.

## 3. First nontrivial exact result

For `s=2`, and for `s=3,n<=2`, one has `b=0`; the set (10) is empty, so
absorption is vacuous.  The first nontrivial case is

\[
 s=n=3,\qquad b=1,qquad J=22.                                \tag{12}
\]

The exact rational shell has dimension five and is normalized at

\[
 (22,5),(21,4),(20,3),(20,2),(19,3).                           \tag{13}
\]

The final half row has component

\[
 \boxed{
 e_{(19,3)}-3e_{(21,5)}-2e_{(22,6)}.}                          \tag{14}
\]

The first two vertices are the pure branch `r=0`; `(22,6)` is the unique
top-face vertex.  Projection of the three actual triangular rows to that
coordinate has rank zero, while adjoining the half row raises the rank to
one.  Therefore

\[
 \boxed{
 -2e_{(22,6)}\notin
 \operatorname {span}\pi_{top}(T_3).}                           \tag{15}
\]

The top face is not absorbed by `T_3`.  This also explains why the exact
path in Note 1091 genuinely needs all three coefficients `(1,-3,-2)`.

## 4. The general weighted Pascal array

The coefficients of a depth-`ell` quadratic component are

\[
 c_{\ell,r}=-{\ell\choose r}3^{\ell-r}2^r,
 \qquad \ell\ge1,\quad0\le r\le\ell,            \tag{16}
\]

with `c_(0,0)=1`.  Removing the harmless row sign, define

\[
 W_{\ell,r}={\ell\choose r}3^{\ell-r}2^r.                       \tag{17}
\]

This is the coefficient array of

\[
 (3+2z)^\ell=\sum_{r=0}^\ell W_{\ell,r}z^r.                   \tag{18}
\]

For depths `0,...,h-1`, `W` is lower triangular with

\[
 W_{\ell,\ell}=2^\ell,
 \qquad
 \det W=2^{h(h-1)/2}.                                           \tag{19}
\]

After row scaling by `2^(-ell)`, it becomes the unit lower-triangular
matrix

\[
 \widetilde W_{\ell,r}
 ={\ell\choose r}\left({3\over2}\right)^{\ell-r}.              \tag{20}
\]

Its inverse is explicit:

\[
 (\widetilde W^{-1})_{\ell,r}
 ={\ell\choose r}\left(-{3\over2}\right)^{\ell-r}.            \tag{21}
\]

Thus the top face need not vanish.  If the actual Schur matrix preserves
the component indexing `(ell,r)`, multiplication by (21) removes all
`r>0` branches and leaves the pure `r=0` branch.  Note 1106 then applies
to the remaining nonuniform reciprocal-factorial Ferrers minor.

Equation (14) is exactly the `ell=1` row of (16), so the first genuine
old-row quotient agrees with the predicted weighted Pascal factor.

## 5. Why this is not yet the all-page factorization

The formal array (17) is invertible, but three relative issues remain.

1. Different half indices `b` translate the component origins (8).
   Vertices belonging to different translated components may coincide.
2. The lower cutoff `ell_0(b)` of Note 1104 removes a Ferrers prefix from
   some components.  One must use the corresponding Ferrers submatrix of
   (17), rather than the full consecutive block.
3. Old-row Schur elimination can mix components before top-face projection.
   It has not been proved to be block triangular in `(b,ell,r)`.

Consequently one may not simply multiply `det W` by the factorial minor.
The exact remaining statement is:

> **Pascal-component lemma `PCL(s,n)`.**  Order surviving quadratic
> vertices first by `b`, then by depth `ell`, then by top index `r`.
> In the actual old-row Schur quotient, the top-face block is related to
> the formal coefficient array (16) by unitriangular transformations which
> do not mix its pure `r=0` columns with earlier components.

If `PCL(s,n)` holds, (20)--(21) reduce the actual half-wall matrix to a
pure-branch Ferrers matrix.  The arbitrary-index strict sign regularity of
Note 1106 then proves its determinant nonzero.  The new experiment shows
that `PCL`, not absorption by `T_n`, is the correct target.

## 6. Verification

Run

```text
python tools/check-top-face-x-spill.py 2:1 2:2 3:1 3:2 3:3
```

The checker constructs every coefficient over `Q`, applies the exact
source normalization, computes (3)--(5), normalizes on (6)--(7), and tests
(11) by ranks of actual relation projections.  It also compares all
visible component coefficients with (16).  The nontrivial page-three case
returns triangle top rank zero, augmented rank one, and the exact
coefficients `(1,-3,-2)`.
