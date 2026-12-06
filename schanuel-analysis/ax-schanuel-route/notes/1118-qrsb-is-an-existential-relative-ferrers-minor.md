# QRSB projection criterion; correction to the old relative-minor claim

> **Correction (Note 1131).**  The original version confused row and
> column spaces of `E_m`.  Since `K_m=ker(E_m^T)`, kernel nesting is
> equivalent to `col(E_m) subset col(E_(m+1))`, not to the untransposed
> row-space inclusion formerly displayed as (4).  Consequently Sections
> 3--5 below do **not** give an equivalent relative Ferrers minor: their
> Schur reduction modulo `row(E_m)` has no justification, and the actual
> chart already violates that row-space inclusion at `s=2`.  Sections 1--2
> remain valid after the correction below, conditional on the still-open
> all-order kernel nesting.  The correct mixed bordered-*vanishing*
> criterion for nesting is in Note 1131.

Status: the high-coordinate projection criterion and its rank formula are
correct once kernel nesting is assumed.  The former nonvanishing relative
minor and one/two-border recurrence are retracted because they used the
wrong untransposed row-space inclusion.

There is also an unconditional improvement of the safe strip: the entire
first old wall `q=B` is commutator-free in every deficit, and every current
row is already in the low-deficit strip.  Thus only high-deficit rows on
the intermediate old walls can obstruct WCA.

## 1. Inverse-system realization of the relation spaces

Let `P` be the normalized lower rectangle and let `X` be any full-column
matrix spanning `ker P`.  One may take the explicit principal-part matrix
of Note 1094,

\[
 X_{i,k}=\pi_B\left(t^{B+k}G(t)^{-1}e_i\right).                \tag{1}
\]

For the normalized boundary block `C_m`, put

\[
 E_m=C_mX.                                                     \tag{2}
\]

The perfect pairing with the lower cokernel gives

\[
 \boxed{K_m=\ker(E_m^T).}                                     \tag{3}
\]

The desired inclusion `K_(m+1) subset K_m` is equivalent to

\[
 \operatorname {col}E_m\subseteq\operatorname {col}E_{m+1},   \tag{4}
\]

or, equivalently,
`row(E_m^T) subset row(E_(m+1)^T)`.  It is presently verified only in
finite charts, not proved on every page.

All matrices in (1)--(2) are finite.  By the adjugate formula in Note
1094, every entry is an explicit coefficient of
`delta(t)^(-1) adj(G(t))` paired with an actual wall row.

## 2. QRSB is equality of high-coordinate projections

Split the boundary coordinates into a safe set `L` and its complement
`H`.  Initially take

\[
 L=\{(q,d):d<B-(m+1)\}.                                      \tag{5}
\]

Let `pi_H` denote coordinate projection of relation vectors.  Then

\[
 K_m=K_{m+1}+(K_m\cap k^L)
\]

if and only if

\[
 \boxed{\pi_H(K_m)=\pi_H(K_{m+1}).}                           \tag{6}
\]

The forward implication is immediate.  Conversely, for `lambda in K_m`,
choose `lambda' in K_(m+1)` with the same high coordinates; then
`lambda-lambda'` lies in `K_m cap k^L`.

Writing `E_(m,L)` for the rows of `E_m` indexed by `L`, rank-nullity gives

\[
 \dim\pi_H(K_m)=|H|-\operatorname {rank}E_m
                       +\operatorname {rank}E_{m,L}.           \tag{7}
\]

Therefore QRSB is also exactly

\[
 \boxed{
 \operatorname {rank}E_{m+1}-\operatorname {rank}E_m
 =\operatorname {rank}E_{m+1,L}
  -\operatorname {rank}E_{m,L}.}                              \tag{8}
\]

Thus the dimension gained on passing from `m` to `m+1` must already be
accounted for by safe wall rows.  Equality of dimensions implies equality
of the projected spaces here only under the nesting hypothesis above.

## 3. Retracted: the proposed relative Ferrers minor

The construction in this section is retained only to document the failed
route.  It is not an equivalent formulation of QRSB: reduction modulo
`row(E_m)` would require the false inclusion
`row(E_m) subset row(E_(m+1))`.

Put `r=rank E_m` and

\[
 c=\operatorname {rank}E_{m+1}-\operatorname {rank}E_m
   =n+\lceil n/2\rceil,qquad n=s-m.                            \tag{9}
\]

Choose row indices `I` and inverse-system probe columns `J`, both of size
`r`, such that

\[
 A=E_m[I,J]
\]

is nonsingular.  For a row vector `v`, reduction modulo `row(E_m)` in this
chart is

\[
 \rho_A(v)_T=v_T-v_JA^{-1}E_m[I,T].                            \tag{10}
\]

Equations (4) and (8) show that QRSB is equivalent to the existence of
safe rows `R subset L` and additional probe columns `T`, with
`|R|=|T|=c`, for which

\[
 \boxed{
 \det\left(E_{m+1}[R,T]
 -E_{m+1}[R,J]A^{-1}E_m[I,T]\right)\ne0.}                     \tag{11}
\]

Clearing the old pivot denominator turns (11) into the bordered minor

\[
 \boxed{
 \det\begin{pmatrix}
 E_m[I,J]&E_m[I,T]\\
 E_{m+1}[R,J]&E_{m+1}[R,T]
 \end{pmatrix}\ne0.}                                         \tag{12}
\]

Because `R` lies in the deficit initial strip (5), and the columns are the
principal parts (1), (11) is an existential relative Hermite--Ferrers
minor.  It is completely explicit and finite for each `(s,n)`.

## 4. Comparison with full WI

Full `WI` chooses in advance the `n` triangular rows `E_T` and the
`ceil(n/2)` half-wall rows `E_H`, then requires their combined relative
minor to be nonzero.  QRSB only asks that **some** `c` safe rows give
(11).  Hence

\[
 \boxed{WI(s,n)\Longrightarrow QRSB(s,m).}                    \tag{13}
\]

The converse is not formal.  QRSB may be witnessed by a different safe
row set even when the prescribed `E_T,E_H` determinant vanishes.  In
abstract linear algebra this is strict: take a one-dimensional shell with
a low representative `e_1`, but prescribe `e_2 in K_(m+1)` as the formal
WI generator.  Equation (6) holds while the prescribed generator maps to
zero in the shell.

For the actual chart, QRSB becomes equivalent to WI only after adding the
extra assertion that the formal `T_n direct-sum W_n` representatives span
the safe shell quotient.  That assertion is the missing no-backflow/FCL
statement, so it cannot be inserted for free.

## 5. A one/two-border determinant recurrence

Order the new source probes by the intrinsic word `Pi_n` of Note 1113.
Its exact recursion is

\[
 \Pi_{2k+1}=[(1,k+2,0,0)]+\Pi_{2k}+[(1,0,0,k)],               \tag{14}
\]

\[
 \Pi_{2k+2}=\Pi_{2k+1}+[(1,1,0,k+1)].                        \tag{15}
\]

Choose compatible safe row sets whenever possible and let `D_n` be the
relative determinant (11) in these ordered rows and probes.  Ordinary
bordered elimination gives the exact recurrence

\[
 \boxed{D_{2k+1}=\pm D_{2k}\det\Sigma_{2k+1},}                \tag{16}
\]

where `Sigma_(2k+1)` is the `2 x 2` Schur complement of the two new arms,
and

\[
 \boxed{D_{2k+2}=D_{2k+1}\sigma_{2k+2},}                     \tag{17}
\]

where `sigma_(2k+2)` is the scalar Schur complement of the new
`(1,1,0,k+1)` arm.  The sign in (16) only records moving the prepended
probe past the old word.

Note 1113 proves that the unreduced local diagonal coefficients in these
borders are one.  It does **not** prove that `det Sigma` or `sigma` remains
nonzero after the old-row reduction (10).  Equations (16)--(17) isolate
the smallest possible inductive targets: alternating `2 x 2` and `1 x 1`
relative cofactor identities.

## 6. The first unconditional all-order safe sector

The strip (5) can be enlarged.  At `q=B` the window removes only source
node `u=0`, and `b_h(0)=0` for every `h>0`.  Hence

\[
 \Gamma_m(B,d)=0                                               \tag{18}
\]

for every `m` and every deficit `d`.  Define

\[
 \widetilde L={d<B-(m+1)\}\cup\{q=B\}.                       \tag{19}
\]

Every shell class admitting a representative in `k^\widetilde L` satisfies
WCA, with no relative determinant on the `q=B` sector.  This is a genuine
all-order enlargement, not a finite-page observation.

Moreover current rows have `d<=2s+1`, while

\[
 B-(m+1)=s^2+2s+n>2s+1.                                      \tag{20}
\]

Thus all current rows are safe.  Combining (18)--(20), the only genuinely
unsafe coordinates are

\[
 \boxed{
 q=B+r\ (1\le r\le s-1),\qquad d\ge s^2+2s+n.}                \tag{21}
\]

This is the first nontrivial all-order subcase: the complete first old
wall and complete current wall require no QRSB determinant at all.  Future
Schur recurrences need control only the intermediate-old/high-deficit
rectangle (21).

## 7. Verification

`tools/check-tail-jnb-rank-profile.py` now reports

* ranks of `pi_H(K_m)` and `pi_H(K_(m+1))`, verifying (6);
* ranks after removing the all-order safe `q=B` sector;
* dimensions of `K_m cap k^L` and the direct QRSB sum test.

For every audited shell through page five, both high projections have rank
zero, so the strong RSB happens to hold.  The checker verifies the exact
criteria above; it does not promote those finite computations to an
all-order determinant proof.
