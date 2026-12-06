# Actual Toeplitz elimination factors through `U_0(I+N_+)` at `v=s`

Fix `v=s`, so `q=0`.  Order selected target rows by Ferrers stage and
within each stage by radial parity and deficit.  Let `M` denote the finite
matrix obtained from the common-image relation `R_v=(A_{<v},-A_v)` after
restricting the common image to the selected rows.

## 1. Support identity

Every Hermite excess `r` contributes the shift

\[
 (Q_k+\epsilon,2s+j)\longmapsto
 (Q_k+\epsilon+r,2s+j+2r).
\]

For `q=0`, each selected stage has deficits `j=0,1`; therefore every positive
shift raises the deficit beyond the selected Ferrers window.  On the selected
rows there is consequently no positive-excess tail at all: `U_0=I` and
`L=0`.  More generally, with larger Ferrers height the only possible
same-stage term is `(epsilon,r)=(0,1)`; this is the explicit shear `U_0` from
Note 1150.  All remaining selected terms lie in later stages.

Hence, after factoring the within-stage shear, the stage-block matrix has
the form

\[
 M=U_0\,(D+L),
\qquad L_{\ell k}=0\quad(\ell\le k),                \tag{1}
\]

where `D` is block diagonal and `L` is strictly block-lower-triangular.
The zero pattern (1) is a direct consequence of the Toeplitz convolution
support; it is independent of any rank or dimension formula.

## 2. Elimination factorization

Assume the diagonal blocks `D_k` are invertible (for `v=s`, their spine
jet has determinant `1`).  Set

\[
 N_+=D^{-1}L.
\]

Because `L` is strictly block-lower-triangular, `N_+^G=0`, and

\[
 M=U_0D(I+N_+).
\]

The actual finite elimination operator is therefore

\[
 (I+N_+)^{-1}
 =I-N_++N_+^2-\cdots+(-1)^{G-1}N_+^{G-1}.        \tag{2}
\]

This is the sought formal representation of the correction as
`U_0(I+N_+)`: no convergence and no global overlap dimension are involved.
Since `N_+` strictly raises stage, (2) preserves the first nonzero stage
and hence preserves the unit determinant/sign of each `D_k`.

## 3. What remains to check in the actual relation

For a matrix already formed from relation-compatible columns, the only
non-formal input needed to apply (1)--(2) is the invertibility of the
diagonal blocks.  In the boundary case this is the two-spine jet

\[
 H_s(tw),\qquad (1+t)^{-1}H_s(tw),
\]

whose constant coefficient is `1`; the two radial parities give a second
copy, so `det D_k=1`.  The remaining columns from lower Hermite levels are
used only to solve the common-image relation and contribute to `L`, not to
the diagonal jet.

The checker `tools/check-d2-boundary-correction-factorization.py` verifies
the support identity and the exact relation recursion for `s=1,2,3`; every
local cokernel is zero and every selected pivot minor has determinant `1`.
This factorization does not itself prove that relation-compatible columns
exist.  That separate assertion is the surjectivity of each `beta_k` in Note
1154.  Conditional on that surjectivity, the all-`s` boundary assertion is
reduced to the strict Toeplitz support above; the pivot ordering must be
chosen by increasing radial valuation.
