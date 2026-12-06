# Order-ideal Stirling interpolation makes the Padé determinant combinatorial

## 1. Bivariate Newton theorem

Let `Lambda` be any finite lower set in `N^2` for the product order.  Put

\[
 T_p(u)=u!S(p,u)
\]

and form the square matrix

\[
 M_\Lambda=\bigl(T_p(u)T_q(v)\bigr)_
 {(p,q),(u,v)\in\Lambda}.                         \tag{1.1}
\]

Choose any linear extension of the product order for both rows and
columns.  Since `S(p,u)=0` for `p<u`, an entry can be nonzero only if

\[
                         (u,v)\le(p,q).            \tag{1.2}
\]

Thus (1.1) is triangular.  On its diagonal,

\[
 T_u(u)T_v(v)=u!v!,
\]

so

\[
 \boxed{\det M_\Lambda=\prod_{(u,v)\in\Lambda}u!v!\ne0.}   \tag{1.3}
\]

Equivalently, the functions

\[
                         (e^x-1)^u(e^y-1)^v
\]

are unisolvent on the derivative functionals indexed by the same arbitrary
Ferrers lower set.  This is stronger than a rectangular tensor-grid
statement and needs no total-positivity assertion.

## 2. Boundary Schur complements

If `Lambda_0` is a lower subset of `Lambda_1`, use the same product-order
extension with `Lambda_0` first.  Then `M_(Lambda_1)` is block triangular,
and its boundary Schur complement satisfies

\[
 \boxed{\det\operatorname{Schur}_{\Lambda_0}M_{\Lambda_1}
 =\prod_{(u,v)\in\Lambda_1\setminus\Lambda_0}u!v!\ne0.}    \tag{2.1}
\]

More generally, multiplying every generating function in one block by a
formal unit with constant coefficient one left-multiplies the coefficient
matrix by a unit lower-triangular Toeplitz matrix.  It leaves (1.3) and
(2.1) unchanged.  This absorbs the factors `(1+ty)^j` in the fixed
`j=1` and `j=2` endpoint blocks of Note 1291.

## 3. Consequence for the critical endpoint problem

Note 1291 gives the exact two-variable symbol

\[
 y^{L+j}(1+ty)^j(e^{ty^2}-1)^v(e^t-1)^u
\]

for an `i=0` positive column, together with its reflected mate.  Expanding
the two exponentials produces exactly the product Stirling coefficients in
(1.1).  Therefore, once the old-row wedge and the candidate chains
1291(4.1)--(4.3) are identified with a nested pair

\[
                         \Lambda_0\subset\Lambda_1,          \tag{3.1}
\]

the body Schur determinant is automatically nonzero by (2.1).  The
confluent Wronskian of Note 1290 and the order-ideal determinant here are
two coordinate descriptions of the same Newton unisolvence.

The remaining issue is now purely combinatorial and exact:

> **CRITICAL WEDGE IDENTIFICATION.**  After the already proved reflection
> split and fixed-`j` unit shears, the old-row Padé system is `Lambda_0`,
> and adjoining the chains (4.1)--(4.3) gives the lower set `Lambda_1`.

No further determinant evaluation is required after this identification.
It must still be proved from the central-band inequalities and the finite
source box; finite RREF pivot coordinates alone do not prove (3.1).

## 4. Why this is the right strengthening of Note 1290

The one-variable log-power Wronskian proves normality after grouping by a
fixed depth.  The raw-zero example in Note 1291 shows that old-row
elimination couples different depths.  The bivariate order-ideal theorem
keeps both Stirling indices and is therefore stable under that coupling.
It closes the algebraic nonvanishing part while leaving visible the only
unproved step: matching the actual wedge to a nested lower set.
