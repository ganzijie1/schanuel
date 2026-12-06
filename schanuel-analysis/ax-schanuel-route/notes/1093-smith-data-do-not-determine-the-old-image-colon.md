# Smith data do not determine the old-image colon

Status: this note asks whether the proved lower-rectangle Smith/PHF results
determine the initial module `L_old` in the toric normal-vertex space of
Note 1092.  They do not.  Smith exponents determine lengths and memory, and
the PHF cofactor fixes one maximal-pole direction, but the wall colon also
depends on the right Smith basis.  An explicit three-dimensional example
has identical Smith data and the same unique top inverse pole but different
wall colons.  A non-circular Schur-complement/filtered-colon criterion is
given; applying it still requires an initial basis of the old row image.

## 1. What the earlier lower-rectangle results give

Let `G(t)` be the square saturated-chart coefficient matrix and let the
width-`B` lower Toeplitz rectangle be `L_-`.  Notes 1061 and 1069 give

\[
 \operatorname {rank}L_-=BR-F_s               \tag{1}
\]

from the Smith exponents `e_1,...,e_R`, using

\[
 \operatorname {rank}L_-
 =BR-\sum_i\min(B,e_i).                         \tag{2}
\]

The largest exponent gives the finite-tail cutoff.  PHF additionally
identifies one unique maximal inverse-pole position and its nonzero pointed
cofactor.  These are strong statements about the length, the last pole, and
one adjugate coordinate.

Write a Smith decomposition schematically as

\[
 U(t)G(t)V(t)=\operatorname {diag}(t^{e_1},\ldots,t^{e_R}).       \tag{3}
\]

Equations (1)--(2) depend only on the exponents.  The embedded row lattice
inside the declared source coordinates depends on `V(t)`.  It is that
embedded lattice, transported through the boundary Toeplitz layers and the
toric path contraction, which becomes

\[
 L_{old}\subset N.                              \tag{4}
\]

Neither the exponent multiset nor one maximal cofactor determines (4).

## 2. Explicit counterexample

Work over `k[[t]]` and put

\[
 D=\operatorname {diag}(1,t,t^2),
 \qquad
 V=\begin{pmatrix}0&1&0\\1&0&0\\0&0&1\end{pmatrix}.            \tag{5}
\]

Consider

\[
 G_1=D,
 \qquad
 G_2=DV=
 \begin{pmatrix}0&1&0\\t&0&0\\0&0&t^2\end{pmatrix}.          \tag{6}
\]

Both have Smith exponents

\[
 (0,1,2).                                         \tag{7}
\]

Their inverses are

\[
 G_1^{-1}=\operatorname {diag}(1,t^{-1},t^{-2}),
 \qquad
 G_2^{-1}=
 \begin{pmatrix}0&t^{-1}&0\\1&0&0\\0&0&t^{-2}\end{pmatrix}. \tag{8}
\]

In both cases the unique pole of maximal order two is the `(3,3)` entry,
with the same leading coefficient.  Thus even the Smith profile plus the
unique PHF-style top pole agrees.

But the initial row images modulo `t` are

\[
 \operatorname {in}\operatorname {row}(G_1)=k e_1,
 \qquad
 \operatorname {in}\operatorname {row}(G_2)=k e_2.             \tag{9}
\]

For the fixed wall line `W=ke_1`,

\[
 W\cap\operatorname {in}\operatorname {row}(G_1)=W,
 \qquad
 W\cap\operatorname {in}\operatorname {row}(G_2)=0.           \tag{10}
\]

Hence the wall direction is killed in the first quotient and survives in
the second.  This proves that the known invariant-factor and top-pole data
cannot determine the old-image colon or its initial module.

The example is not an artifact of changing the invariant factors: only a
constant right Smith basis inside the lower two valuation directions was
changed, while the unique largest-pole direction was fixed.

## 3. The exact relative intersection

After contracting all internal toric paths as in Note 1092, let `N` be the
normal-vertex space.  Let

\[
 V_n=T_n\oplus W_n,                             \tag{11}
\]

where `T_n` is the proved triangular `Z,Q` chain space and

\[
 W_n=\operatorname {span}
 \{Q^aP^b\rho:1+a+2b\le n\}.                   \tag{12}
\]

Let `nu` denote toric contraction and let `partial_old` be the transpose
coefficient map on all old rows.  The actual old image is

\[
 L_{old}=\nu(\operatorname {im}\partial_{old})\subset N.         \tag{13}
\]

The wall-injection statement is exactly

\[
 \boxed{V_n\cap L_{old}=0.}                    \tag{14}
\]

This is a linear intersection in the declared source coordinates.  It is
not determined by the dimensions of either side.

Modulo the already separated triangle, put

\[
 \bar N=N/T_n,
 \qquad
 \bar L_{old}=(L_{old}+T_n)/T_n.                \tag{15}

Then the half-staircase part of (14) is

\[
 W_n\cap\bar L_{old}=0.                         \tag{16}

## 4. Filtered colon formulation

Let `A=k[Q,P]` with weights `1,2`, and regard `A rho` as the formal free
wall module.  At a finite wall, `bar L_old` need not be an `A`-submodule:
multiplication by `Q` or `P` can leave the rectangle.  The correct object is
therefore the degree-filtered colon

\[
 \mathcal C_n=
 \{f\in A: \deg f\le n-1, f\rho\in\bar L_{old}\}.              \tag{17}
\]

Then

\[
 \boxed{\text{half-wall injection through degree }n
 \iff\mathcal C_n=0.}                          \tag{18}

Equation (18) is not circular once `bar L_old` is computed independently.
It says exactly which calculation is needed.  It is generally a filtered
linear colon, not an ideal colon, because finite-wall stability under `A`
has not been proved.

A tempting replacement is

\[
 \operatorname {in}(A\rho)\cap
 \operatorname {in}(\bar L_{old})=0.           \tag{19}
\]

For a common term order, (19) is a sufficient non-circular condition for
(16).  But the Smith exponents determine only the Hilbert length of the
second initial space, not its monomial generators.  As (5)--(10) show,
different right Smith bases give different answers to (19).

## 5. Schur-complement lemma

There is an exact finite-matrix version which avoids the word `colon`.
Let `P` be the actual old-row matrix in the fixed honest source order, and
let `E` be a matrix whose rows are the proposed classes (11).  Choose any
full-rank old pivot minor `P_I`; let `J` be the complementary columns.  Put

\[
 E^{rel}=E_J-E_I(P_I)^{-1}P_J.                 \tag{20}
\]

### Relative Schur lemma

\[
 \boxed{
 \operatorname {row}(E)\cap\operatorname {row}(P)=0
 \iff \operatorname {rank}E^{rel}=\operatorname {rows}(E).}     \tag{21}
\]

Indeed, subtracting `E_I(P_I)^(-1)` times the old pivot rows kills the
`I` coordinates of every row of `E`.  The result is zero exactly for a row
combination already in `row(P)`.  This is ordinary Gaussian elimination,
so no rank conclusion is assumed in its proof.

If the rows of `E` are ordered by wall degree, Note 1092 gives distinct
candidate leading columns for their toric initial parts.  Thus a sufficient
all-page statement is:

\[
 \boxed{\text{the correction term }
 E_I(P_I)^{-1}P_J\text{ never enters those wall columns.}}       \tag{22}

This is exactly the non-circular Schur form of no-backflow.  It requires an
explicit pivot minor or an initial module for the old rows; it cannot be
deduced from (1)--(2).

## 6. What PHF contributes, and what is missing

PHF singles out the source coordinates

\[
 J_s=\{(u,(s,s,0)):B-2s\le u<B\}               \tag{23}
\]

and verifies the corresponding projected candidate through the audited
small pages.  It also controls the high-deficit tail.  But Notes 1070 and
1073 already show that it does not provide an old pivot set `I`, the full
right Smith basis, or the initial form of the rectangular Schur correction
in (22).  Multiple equal-weight Toeplitz paths remain.

Therefore the existing results imply:

* the dimension and finite cutoff of the lower old image;
* one distinguished maximal-pole direction;
* an explicit candidate set of wall columns;

but not:

* the monomial initial module of `L_old` in `N`;
* vanishing of the filtered colon (17);
* the support exclusion (22).

The next genuinely new datum must be either a closed right Smith basis
`V(t)` compatible with the toric contraction, or an explicit old pivot
minor whose Schur correction satisfies (22).  Reusing only the Smith
partition or the PHF top cofactor would not advance the wall-injection
proof.
