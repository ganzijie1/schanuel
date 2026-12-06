# Packet strictness is a lifting-existence theorem

## 1. A necessary correction

The fixed-`q` chart packets of Notes 1134--1135 give unimodular polynomial
coefficient matrices.  They do not by themselves define elements of the
finite common-image source quotient

\[
 \mathcal S_k=\mathcal P^{(k-1)}/\mathcal P^{(k)}.
\]

To obtain such an element one must specify:

1. the radial source position `u` of every chart column;
2. correction columns in the current and earlier Hermite levels;
3. equality of the two complete finite images, not just their leading
   symbols;
4. vanishing on all earlier Ferrers blocks.

None of these data is supplied by merely saying “the first `m` chart
pairs.”  Thus the relative-shear packet strictness statement in Note 1145
is a precise proof target only after the lifts below are constructed; it
is not yet a theorem.

## 2. The exact lift that is needed

Put `m_k=min(k,2q+1)`.  Let

\[
 \Lambda_k={(\epsilon,t,\sigma):
 \epsilon\in\{0,1\},\ 1\le t\le m_k,\
 \sigma\in\{0,1\}}.                                  \tag{1}
\]

It has `4m_k` elements.  A **packet lift at stage `k`** is a collection

\[
 \Theta_{k,\lambda}=[x_{<v,\lambda},x_{v,\lambda}]
 \in\mathcal P^{(k-1)},
 \qquad\lambda\in\Lambda_k,                            \tag{2}
\]

satisfying the following exact conditions.

### Common-image condition

\[
 A_{<v}x_{<v,\lambda}=A_vx_{v,\lambda}                \tag{3}
\]

on every finite lower row.

### Earlier-block condition

The common image in (3) vanishes on

\[
 E_1\sqcup\cdots\sqcup E_{k-1}.                       \tag{4}
\]

### Packet diagonal condition

Order `Lambda_k` by radial parity and chart-packet order.  On `E_k`, the
matrix of the common images is

\[
 \boxed{
 D_k=U_{v,m_k}(I_2\otimes G_{q,m_k}),}                 \tag{5}
\]

with `U` and `G` as in Note 1145.

### Later-support condition

Every remaining output lies in

\[
 E_{k+1}\sqcup E_{k+2}\sqcup\cdots                    \tag{6}
\]

or outside the selected Ferrers rows.  Formula (11) of Note 1145 gives
the required support order for every Hermite-excess term.

Conditions (2)--(6) are a well-defined all-`s` statement in the actual
finite source and target spaces.  They include precisely the information
that was absent from the informal “first pairs” formulation.

## 3. Packet-lifting theorem

Assume packet lifts (2)--(6) exist for every stage, and assume the required
all-order filtered-overlap dimension identity

\[
 \dim W=|F|=\sum_k4m_k.                                \tag{6a}
\]

Then

\[
 \boxed{
 \mathcal S_k\simeq\mathbb Q^{\Lambda_k},
 \qquad\dim\mathcal S_k=4m_k,}                         \tag{7}
\]

and restriction to the complete Ferrers row set is an isomorphism.

### Proof

By (4), every `Theta_(k,lambda)` defines a class in `S_k`.  Its restriction
matrix is `D_k`.  Both factors in (5) are invertible:

\[
 U_{v,m}^{-1}=
 \begin{pmatrix}I_{2m}&0\\-{v\over2}S_m&I_{2m}\end{pmatrix}, \tag{8}
\]

and `G_(q,m)` is a product of integer unit blocks.  Hence the `4m_k`
classes are independent in `S_k`.

Order all stages increasingly.  Conditions (4)--(6) make their complete
Ferrers restriction matrix block lower triangular, with diagonal blocks
`D_k`.  It is therefore invertible.  The assumed dimension identity (6a)
(equivalently, the corresponding all-order injectivity statement for the
complete Ferrers restriction) now implies that their common images form a basis of the full
common-image space.  Consequently the classes at stage `k` span `S_k`.
This proves (7).  No stage dimension is assumed. `QED`

## 4. Explicit finite-difference left inverse

The proof gives an actual recovery algorithm.  Let `B_(k,i)` be the
off-diagonal restriction of the stage-`i` lifts to `E_k`, for `i<k`.
For a common image `y`, recover its packet coordinates recursively by

\[
 c_1=D_1^{-1}y|_{E_1},                                 \tag{9}
\]

\[
 \boxed{
 c_k=D_k^{-1}
 \left(y|_{E_k}-\sum_{i<k}B_{k,i}c_i\right).}          \tag{10}
\]

Here

\[
 D_k^{-1}=(I_2\otimes G_{q,m_k}^{-1})
 \begin{pmatrix}I&0\\-{v\over2}S_{m_k}&I\end{pmatrix}. \tag{11}
\]

Thus the desired left inverse consists only of:

* subtraction of previously recovered excess tails;
* one finite difference in the two radial parities;
* the integral inverses of the local chart blocks.

This is the promised finite-difference/block-Gaussian proof once the
source lifts have been constructed.

## 5. Why the raw packet columns are not the lifts

The strongest naive version of the existence claim is false.  If one uses
the inverse-packet source columns themselves, with no finite-radial
corrections, page `s=1` contains the exact lower relation

\[
 3C_1-6C_2-4C_3-C_4=0.                                \tag{12}
\]

The missing unit pivot first appears at the omitted wall row `(B,5)`.
Therefore the raw packet columns do not have a lower unitriangular minor
and cannot satisfy (5) as finite source lifts.  This is the exact
counterexample of Note 1136.

It does not disprove the corrected theorem above, because (2) permits the
necessary Popov/radial correction terms and works modulo the pure kernels.
It does prove that those corrections are essential.

## 6. What is proved and what remains conditional

The following are proved:

1. the exact source quotients `P`, `P^(k)`, and `S_k`;
2. the universal lower-triangular Hermite support law;
3. invertibility and explicit inverse of every proposed diagonal (5);
4. the packet-lifting theorem and the left inverse (9)--(11), conditional
   on existence of the lifts and the all-order identity (6a);
5. failure of the uncorrected raw-packet construction at `s=1`.

The remaining assertions are exactly:

> construct the corrected finite packet lifts (2) satisfying (3)--(6) for
> every `s,v,k`.

and prove the all-order filtered-overlap dimension identity (6a), whose
current exact minor verification reaches only the audited finite pages.

This is not a determinant calculation any longer.  It is a finite Toeplitz
lifting theorem.  Equivalently, one must give a packet-compatible
Popov/Smith section of the common-image equation whose correction tails
obey the Ferrers support order.

The page-two and page-three RREF calculations prove that some such classes
exist as vector-space elements, but they do not yet show that they possess
the prescribed chart-packet leading terms uniformly in `s`.
