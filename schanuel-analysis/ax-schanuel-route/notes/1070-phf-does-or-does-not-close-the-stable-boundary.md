# PHF does not yet close the stable boundary, but it selects a concrete candidate minor

Status: audit of Note 1068 against the proved pointed cofactor theorem in
Notes 1065--1066.  The Gram reduction in Note 1068 is correct as a rank
equivalence.  PHF supplies its finite cutoff.  It does **not**, with the
comparison maps presently written, prove the Gram determinant nonzero.
There is nevertheless a natural source-indexed `2s`-minor, verified below
for `s=1,2,3`, which is the precise next all-parameter target.

## 1. Two matrices called `C_s` must not be identified

The PHF matrix and the stable-boundary matrix have different dimensions and
different index sets.

* In Notes 1064--1066, let `G_s(t)` denote the matrix there called `C_s`.
  It is an `R_s x R_s` matrix over `Q[[t]]`, with columns indexed by one
  saturated chart of endpoint **types** and rows indexed by
  `w`-jets `d=0,...,R_s-1`.
* In Note 1068, let `C_s^bd` denote the matrix in (9).  It is a
  `2s x n_s` rational matrix, where
  \[
  n_s=B_s|\mathcal F_s|,
  \]
  and its columns are indexed by honest source pairs `(u,c)` with
  `0<=u<B_s` and `c in F_s`.

PHF proves that the unique top inverse-pole position of `G_s` is the pair

\[
 (d_*,c_*)=(R_s-1,(s,s,0)),                       \tag{1}
\]

and the highest odd jet has chart coefficient `-3s`.  This controls the
high-deficit recurrence and proves the cutoff used in Note 1068.  It does
not by itself provide `2s` independent vectors in `ker A_s`, because (1)
contains one type direction and no source-shift index.

## 2. The source-indexed Cauchy--Binet formula

Put `P=P_s` and `C=C_s^bd`.  Since `P=P^T=P^2`, one should write

\[
 \Gamma_s=CPC^T=(CP)(CP)^T.                       \tag{2}
\]

If the source coordinates are kept in the declared order, ordinary
Cauchy--Binet gives the genuinely source-indexed identity

\[
 \boxed{
 \Delta_s=
 \sum_{\substack{J\subset\{(u,c)\}\\|J|=2s}}
       \det((CP)_{:,J})^2.}                       \tag{3}
\]

This corrects one ambiguity in (21) of Note 1068.  If `Z` is an arbitrary
orthonormal basis of `ker A_s`, then

\[
 \det((CZ)(CZ)^T)=\sum_{|I|=2s}\det((CZ)_{:,I})^2,
\]

but `I` indexes columns of the chosen orthonormal basis, not honest source
columns and not canonically sorted Ferrers columns.  That formula proves
the rank equivalence, but it cannot identify a Ferrers minor.  Formula (3)
is the appropriate starting point for such an identification.

## 3. The candidate selected by PHF

The unique PHF type (1) and the number of current rows select the following
honest source-coordinate set:

\[
 \boxed{
 J_s=\{(u,(s,s,0)):B_s-2s\le u<B_s\}.}            \tag{4}
\]

It is already sorted in the source order: increasing `u`, with the type
fixed.  Therefore no column permutation sign occurs in
`det((CP)_:,J_s)` under that convention.

The exact Newton-coordinate interface was constructed for `s=1,2,3`, the
rational orthogonal projector was reduced modulo each of `1000003` and
`1000033`, and (4) was tested directly.  The results are:

| `s` | `B_s` | shifts in `J_s` | old rank | kernel dimension | quotient rank | candidate minor |
|---:|---:|:---|---:|---:|---:|:---|
| 1 | 5  | `3,4` | 34 | 6 | 2 | nonzero at both primes |
| 2 | 11 | `7,8,9,10` | 160 | 60 | 4 | nonzero at both primes |
| 3 | 19 | `13,...,18` | 466 | 294 | 6 | nonzero at both primes |

Thus (4) is not merely a dimensional guess.  It is the first concrete
candidate compatible with both the PHF pointed type and the actual stable
boundary quotient.  These are finite certificates only; they do not prove
the statement for arbitrary `s`.

## 4. The missing comparison identity

To close the stable boundary from PHF, one still needs an all-`s` theorem of
one of the following equivalent strengths.

1. **Projector form.**  Prove directly that
   \[
   \det((C_s^{bd}P_s)_{:,J_s})\ne0.               \tag{5}
   \]
2. **Kernel-lift form.**  Construct a matrix `X_s` with `2s` columns such
   that
   \[
   A_sX_s=0,
   \qquad \det(C_s^{bd}X_s)\ne0.                  \tag{6}
   \]
   This is sufficient for `Delta_s>0`, even if `X_s` is not the orthogonal
   lift `P_sE_(J_s)`.
3. **Schur-complement form.**  Give an explicit old pivot minor disjoint
   from `J_s`, eliminate those old columns, and show that the resulting
   `2s x 2s` Schur complement has a triangular diagonal whose factors are
   the pointed coefficient `-3s` and nonzero confluent-Vandermonde factors.

Notes 1065--1066 establish the scalar cofactor entering the hoped-for
diagonal, but no displayed identity currently constructs `X_s`, identifies
the old pivot set, or equates the Schur complement in (6) with the PHF
cofactor.  This is the exact logical gap.  The fact that both calculations
contain Ferrers boards and confluent Vandermonde determinants does not
supply the missing chain map.

## 5. Changes of basis and signs that must be tracked

The following transformations have different invariance properties.

* Replacing `A_s` by any row-equivalent matrix leaves `P_s` unchanged,
  because it leaves the old row space unchanged.
* A nonorthogonal source-coordinate change `S` sends `(A,C)` to `(AS,CS)`.
  The orthogonal projector does **not** transform by naive conjugation, and
  a fixed source minor `J_s` need not be preserved.  The Newton and Toeplitz
  column changes therefore have to be retained explicitly in any proof of
  (5).
* Changing the saturated local chart of `G_s(t)` mixes type columns over
  `Q[[t]]`.  PHF's minimum valuation is invariant, but the actual column
  `(s,s,0)` and its sign are statements in the declared decreasing-`a`
  chart.  Transport to the honest rectangular source requires the induced
  block-Toeplitz determinant.
* Adding or deleting redundant source coordinates can change the numerical
  Gram determinant, although it preserves the rank question when the
  redundancy is transported compatibly.  For example `A=0,C=[1]` gives
  Gram determinant `1`, while duplicating the source coordinate gives
  `A=0,C=[1,1]` and determinant `2`.  Thus Note 1068's claim of numerical
  independence from redundant honest types is too strong; only
  nonvanishing/rank is intrinsic.

For the actual PHF minor in its declared ordering, Note 1067 audits the
leading determinant sign

\[
 (-1)^{\lfloor s/2\rfloor}.                       \tag{7}
\]

No sign formula for the unsquared determinant in (5) follows yet: it also
contains the chart-to-honest transformation, the source-shift Toeplitz
ordering, and the old-row Schur-complement orientation.  In (3) that sign
is squared and hence irrelevant to positivity.  A claimed term-by-term
PHF identification, however, must supply these three missing signs rather
than citing (7) alone.

## 6. Verdict

PHF closes the Smith-memory and finite-tail part of the stable problem.  It
does not presently close the stable-boundary rank.  The best precise next
statement is

\[
 \det((C_s^{bd}P_s)_{:,J_s})\ne0
 \quad\text{for }J_s\text{ in (4)}.               \tag{8}
\]

Proving (8), or constructing the kernel lift (6), would immediately imply
`Delta_s>0` through (3).  Until that comparison is proved, Notes 1065--1066
and 1068 cannot be concatenated into an all-`s` stable-boundary theorem.

The finite candidate audit is run by

```text
python tools/check-phf-stable-boundary-candidate.py
```

It uses the full cutoff of Note 1068, the exact Newton substitution, all
honest source types, and two primes.  Its role is to identify (4), not to
replace the missing all-parameter comparison.
