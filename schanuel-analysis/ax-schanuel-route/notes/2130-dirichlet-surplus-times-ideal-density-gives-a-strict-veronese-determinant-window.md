# Note 2130. Dirichlet surplus times ideal density gives a strict Veronese determinant window

> **Correction boundary.**  The window derived below is a conditional
> numerical ledger, not an instantiated determinant.  Note 2131 proves
> that applying Dirichlet approximation directly to the rational Veronese
> relation makes the residual exactly zero for all sufficiently good
> approximants; forcing it to be nonzero loses the (1/S) surplus.  Thus
> the small block required in Section 4 cannot be the constant relation
> residual.  The block lemma and density inequality remain correct, but a
> different small quantity (for example a tangent or Veronese defect) is
> required.

## 1. The lower Taylor tensor is finite

This note first treats the positive-real logarithm case (L\in\mathbf R^n),
which includes the concrete target ((\log 2,\log 3)).  Extending the same
ledger to arbitrary complex branches requires a Gaussian/number-field
simultaneous-approximation normalization and is not counted as proved here.

Keep the rational relation (P(L)=0) of Note 2129, of degree (d), and
its homogenization (\widetilde P).  Taylor expansion in the logarithmic
increment (u) gives

\[
 \widetilde P(s,sL+u)
 =\sum_{0<|\kappa|\le d}
   s^{d-|\kappa|}C_\kappa(L)u^\kappa,                       \tag{1.1}
\]

where

\[
 C_\kappa(L)={1\over\kappa!}\partial^\kappa P(L).            \tag{1.2}
\]

The constant term is absent exactly because (P(L)=0).  There are at most

\[
 S=\binom{n+d}{n}-1                                           \tag{1.3}
\]

nonconstant coefficients.  They are fixed complex numbers once the
hypothetical least-degree relation is fixed.

Real simultaneous Dirichlet approximation supplies arbitrarily large integers
(q) and algebraic/rational approximants (p_\kappa/q) with

\[
 \max_\kappa\left|C_\kappa(L)-{p_\kappa\over q}\right|
 \ll q^{-1-1/S}.                                             \tag{1.4}
\]

Clearing this common denominator costs one factor (q) per occurrence,
whereas replacing an exact Veronese row by its arithmetic approximation
gains (q^{-1-1/S}).  A strict norm contradiction is therefore possible
if the determinant is forced to use approximation errors in a proportion
greater than

\[
 {S\over S+1}.                                                \tag{1.5}
\]

## 2. The block determinant lemma

Let a square matrix have an ideal-column block (I) and a quotient-column
block (Q), with (|Q|=s_0).  Let (U) be (u) selected return rows.
Suppose that at the exact logarithmic tensor

\[
 A_{U,I}=0.                                                   \tag{2.1}
\]

Perturb every entry of this block by quantities of order (\varepsilon),
leaving all other blocks bounded.  In every determinant permutation, at
most (s_0) rows of (U) can select quotient columns.  Hence at least
(u-s_0) rows must select an entry in the small block.  Therefore

\[
 \boxed{
 \det A(\varepsilon)=O\bigl(\varepsilon^{\max(0,u-s_0)}\bigr).} \tag{2.2}
\]

This is a purely combinatorial vanishing-order statement.  It does not
require the small entries to share a common scalar perturbation.

For the relation ideal in total degree (D),

\[
 N_D=\binom{n+D}{n},\qquad
 R_D=\binom{n+D-d}{n},\qquad
 S_D=N_D-R_D.                                                \tag{2.3}
\]

The ideal block has (R_D) columns and the quotient block only (S_D)
columns.  If an LVLI packet supplies (u) exact return rows, then its
perturbative order is at least

\[
 r_D=u-S_D.                                                   \tag{2.4}
\]

## 3. A finite strict parameter window

Assume the arithmetic chart uses at most one common (q)-denominator per
return row, so its (q)-clearing exponent is at most (u).  Combining
(1.4) and (2.2), the net (q)-exponent is strictly negative whenever

\[
 (1+1/S)(u-S_D)>u,                                           \tag{3.1}
\]

or equivalently

\[
 \boxed{{S_D\over u}<{1\over S+1}.}                          \tag{3.2}
\]

Take the maximal square choice (u=N_D).  Since

\[
 {S_D\over N_D}=1-{\binom{n+D-d}{n}\over\binom{n+D}{n}}
 ={nd\over D}+O(D^{-2}),                                     \tag{3.3}
\]

condition (3.2) holds for every sufficiently large finite (D); roughly
(D>nd(S+1)) is enough.  Thus the common-factor density that was only
capacity-scale in Note 2125 becomes useful after the all-place Dirichlet
gain: its deficit is (O(D^{n-1})), while the ideal block occupies
(1-O(1/D)) of all columns.

## 4. What is proved and what remains conditional

The following pieces are exact as an abstract ledger:

1. rational norm-homogenization and exact returns (Note 2129);
2. the finite Taylor tensor and the unconstrained Dirichlet exponent
   (1+1/S);
3. the block determinant order (u-S_D);
4. existence of degrees (D) satisfying the strict inequality (3.2).

In addition to the lattice obstruction of Note 2131, an LVLI construction
would have to prove three facts simultaneously:

1. **row supply:** (u) return rows with (u/N_D\to1), while retaining a
   square nonzero minor after rational perturbation;
2. **denominator linearity:** total (q)-clearing exponent at most (u+o(u)),
   rather than one factor for every Taylor coefficient occurrence;
3. **uniform bounded blocks:** all non-small entries and the conjugate-label
   collision factors contribute only the already budgeted height terms.

If these hold, (3.1) is the strict all-place surplus absent from Notes
2125--2126.  It is also the arithmetic analogue of the one-unit excess
conormal sought in the Ax--Schanuel formulation: simultaneous Dirichlet
approximation contributes the fractional surplus (1/S), and high-degree
ideal density amplifies it past the norm threshold.

## 5. Next concrete construction

Build the LVLI matrix with columns split by the Macaulay basis

\[
 \widetilde P\,\mathbf Q[X_0,\ldots,X_n]_{D-d}
 \ \oplus\ \mathcal B_D,                                    \tag{5.1}
\]

and rows indexed by conjugate-tuple labels, torus characters and a
Ferrers set of logarithmic jets.  The row order must put zero-grade
label-relative evaluations first, so (2.1) is literal.  Uniform
interpolation then has to select a nonzero minor without discarding more
than (S_D) of these rows.

Run: `python tools/check-note2130-dirichlet-ideal-density.py`
