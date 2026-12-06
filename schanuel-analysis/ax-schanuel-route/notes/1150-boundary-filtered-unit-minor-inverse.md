# Boundary filtered unit-minor inverse (`v=s`)

Fix `v=s`, hence `q=0`. There are `G=s(s+1)/2` Ferrers stages, each with
four rows

\[
 E_k=\{(Q_k+\epsilon,2s+j):\epsilon=0,1, j=0,1\},
 \qquad Q_k=B-2G+2(k-1).
\]

Define the target filtration by

\[
 F^{\ge k}Y=\{y:y|_{E_1\sqcup\cdots\sqcup E_{k-1}}=0\}.
\]

The two current-level spine symbols are

\[
 g_0=H_s(tw),\qquad g_1=(1+t)^{-1}H_s(tw),
 \qquad H_s(0)=1.
\]

Their excess-zero jet is unimodular; including the two radial parities,
the stage diagonal is a `4 x 4` unit block

\[
 D_k=I_2\otimes\begin{pmatrix}1&0\\ *&1\end{pmatrix},
 \qquad \det D_k=1.
\]

## Positive-excess valuation

The Hermite shift satisfies

\[
 (Q_k+\epsilon,2s+j)\mapsto(Q_k+\epsilon+r,2s+j+2r).
\]

Except for `(epsilon,r)=(0,1)`, a selected target lies in a strictly
later stage, because

\[
 \ell-k=\left\lfloor(\epsilon+r)/2\right\rfloor\ge1.
\]

The exceptional term is precisely the explicit within-stage shear. After
factoring it off, every remaining correction operator `N_+` satisfies

\[
 N_+(F^{\ge k}Y)\subseteq F^{\ge k+1}Y.
\]

Therefore `N_+^G=0` on the finite Ferrers target.

## Finite inverse

For `U_+=I+N_+`, nilpotence gives the finite identity

\[
 U_+^{-1}=I-N_++N_+^2-\cdots+(-1)^{G-1}N_+^{G-1}.
\]

If `y` first appears in stage `k`, every positive power of `N_+` vanishes
on `E_k`; hence

\[
 (U_+^{-1}y)|_{E_k}=y|_{E_k}.
\]

Thus the correction inverse cannot alter the leading `4 x 4` block `D_k`.
The full inverse is obtained by preceding this finite sum with the inverse
of the explicit within-stage shear.

> **Filtered unit-minor lemma.** In the boundary case `v=s`, if the
> common-image correction operator factors as `U_0(I+N_+)`, where `U_0`
> is the within-stage shear and `N_+` strictly raises the Ferrers-stage
> filtration, then corrected packet columns retain the unit diagonal block
> `D_k`; their inverse correction is finite and preserves its determinant
> and sign.

This proves the algebraic preservation step without a global dimension
identity. The remaining existence question is whether the finite
common-image equations admit corrections with this positive-excess factor.
The exact recursion in `tools/construct-d2-corrected-packet-lifts.py`
verifies that factorization and determinant `1` for `s<=3`, but does not
yet prove it for all `s`.
