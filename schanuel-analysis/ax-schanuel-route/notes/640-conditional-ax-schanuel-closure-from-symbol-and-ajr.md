# Superseded conditional closure audit: Ax--Schanuel, symbols, and AJR

## Status

**CORRECTED REDUCTION/TARGET.** This note does not prove Schanuel. In the
original version the failure threshold was mistakenly written as `2m`
instead of `m`, and the role of (SYM) was overstated. The (AJR) package as
defined in Note 616 already contains the finite jet-vanishing statement and
hence implies Schanuel by itself. A proof still needs a non-circular
construction of (AJR), or a theorem deriving it from genuinely weaker data.
The preferred non-circular closure interface is now FDDP in Note 2279; the
present file is retained to document why the earlier AJR/SYM packaging was
too strong.

## Setup

Assume Schanuel fails and choose a counterexample of minimal arity (m): a tuple

\[
a=(a_1,\ldots,a_m),\qquad \dim_{\mathbb Q}\langle a_i\rangle=m,
\]

with

\[
\operatorname{trdeg}_{\mathbb Q}\mathbb Q(a,e^a)<m.
\]

Let (p=(a,e^a)) and let (W\subseteq \mathbb G_a^m\times\mathbb G_m^m) be the irreducible algebraic locus of (p). Minimality of the arity gives the defect-one equality `dim W=m-1`: every proper subtuple satisfies Schanuel, hence contributes at least `m-1`, while failure gives at most `m-1`. Differential Ax--Schanuel can analyze positive-dimensional analytic intersections, but it does not provide invariance in the transverse Tate directions. Moreover, an affine exceptional relation `u dot X=c` with transcendental `c` is not eliminated by lower-arity Schanuel alone; Note 2266 records this separate relative gap.

## The two missing inputs

### (SYM) pointed Casimir--Ferrers symbol normality

Pass first to the cone/Koszul homology of the two chart complexes. On each collision Ferrers block (D), assume that the induced associated-graded central-row map is, after nonzero row and column units, the translated Casimir matrix

\[
A_D=\bigl(P_i(\lambda_{k_0+j})P_j(\mu_{\ell_0+r})\bigr)_{(i,j),(r,s)\in D},
\quad \lambda_k=k(k+1),\quad \mu_\ell=\ell(\ell+1),
\]

with the Newton ordering from Note 630. Assume also that this symbol comparison is faithful at the selected point (p), i.e. the first nonzero symbol of the pointed residual is not killed by the chart gluing or the vertex Koszul map.

Note 630 proves the required nonvanishing once this comparison is established:

\[
\det A_D=
\prod_{(i,j)\in D}\prod_{r<i}(\lambda_{k_0+i}-\lambda_{k_0+r})
\prod_{s<j}(\mu_{\ell_0+j}-\mu_{\ell_0+s})>0.
\]

Thus (SYM) is a symbol-identification/faithfulness statement, not a remaining determinant calculation. Notes 633--639 show why it must be formulated after homology: the unreduced central Taylor flag is not Casimir-invariant, and a strict lift on the raw leading block is impossible.

### (AJR) finite arithmetic jet realization

For the finitely many relation generators and degree boxes occurring in the minimal defect, assume a branch-labelled integral horizontal lattice with comparison sections whose finite Tate jets realize the required translated residuals. The package must include:

1. a chosen logarithm branch and its deck cocycle;
2. integral horizontal operators for the finitely many Tate directions used by the degree boxes;
3. comparison sections whose jets are algebraic over a fixed number field;
4. a faithful finite-grid interpolation certificate, so that vanishing on the finite Tate grid forces the residual symbol at the selected branch to vanish.

This is exactly the finite package isolated in Note 616. It is weaker than infinite coideal stability and therefore does not collapse the residual to a unit. Notes 617--622 record why pure Kummer, ordinary connections, theta levels, and dilation packets do not supply (AJR) by themselves.

## Correct conditional closure

**Theorem (conditional, isolated case).** Note 2282 excludes the
affine-constant positive-dimensional branch. Assume (AJR) for every remaining isolated
hypothetical minimal counterexample. Then Schanuel's conjecture holds.

**Proof.** Let `f_j` generate the ideal of `W`, and use their finite degree
boxes. Conditions (3)--(4) of AJR give
`per(delta^alpha f_j)=0` throughout every box. Finite Taylor expansion gives
\[
 f_j(a+2\pi i k,e^a)=0
\]
on the interpolation grid. Hence `W` contains
`A^m x {e^a}` and has dimension at least `m`, contradicting
`dim W=m-1`. This is exactly the finite-coideal argument of Note 610.
\(\square\)

(SYM) may still help construct faithful comparison sections, but the current
notes contain no implication `(SYM) => (AJR)` and no implication from symbol
nonvanishing to Tate-jet vanishing. It cannot be counted as a completed part
of the conditional proof.

## Exact remaining tasks

1. Replace full first-jet AJR by the weaker discrete-orbit target of Note 2270, or supply a genuinely global arithmetic theorem strong enough to imply AJR; local defect-one geometry cannot satisfy the AJR first jets.
2. If (SYM) is retained, prove a new arithmetic comparison theorem converting its nonzero Ferrers symbols into AJR vanishing certificates; no such theorem is currently present.
3. Instantiate the elementary finite-grid lemma for the chosen relation generators and their actual degree boxes.

Until these targets are proved, this is only the finite-coideal reduction,
not an Ax--Schanuel proof of Schanuel.
