# Boundary case `v=s`: a unit-minor surjectivity target

## 1. Toeplitz form when `q=s-v=0`

For `v=s`, the active chart at level `v` has only the two spine symbols

\[
 g_0(t,w)=H_s(tw),\qquad
 g_1(t,w)=(1+t)^{-1}H_s(tw),
 \qquad H_s(z)=((e^z-1)/z)^s .                       \tag{1}
\]

Every source column is a radial translate `t^u g_i`.  Since
`H_s(0)=1`, the coefficient of the least radial/least Hermite term is a
unit, and the pair `(g_0,g_1)` has the two-term unit-triangular jet

\[
\begin{pmatrix}1&0\\ *&1\end{pmatrix}                \tag{2}
\]

after ordering by radial parity and then Hermite degree.

## 2. Local surjectivity proposition (boundary target)

Let `K_{k-1}` be the exact common-image relation space after imposing
vanishing on `E_1,...,E_{k-1}` and let

\[
 \beta_k:K_{k-1}\longrightarrow \mathbf Q^{E_k}
\]

be restriction to the next four-row block.  The structural statement to
prove in the boundary case is:

> **Boundary unit-minor lemma.** For `v=s`, every `beta_k` has a four-column
> minor of determinant `+1` or `-1`.  The columns can be chosen
> recursively by taking the two radial translates of the two symbols in
> (1), followed by the unique corrections in `K_{k-1}` that kill the
> earlier blocks.  In the parity/degree order, the resulting matrix is
> block lower triangular with diagonal (2), hence unimodular.

If true, this proves `coker beta_k=0` for all stages at `v=s`, without any
global dimension formula.  It also identifies the only possible
obstruction: failure of the correction step to preserve the unit jet.

## 3. Exact small-page evidence

The checker `tools/construct-d2-corrected-packet-lifts.py` constructs the
corrections from the actual finite relation and records the selected minor.
For `(s,v)=(1,1),(2,2),(3,3)`, every stage has four rows, every local
cokernel is zero, and every selected determinant is exactly `1` over
`Q`.  The source radial supports are finite and the correction equations
are solved successively; no global overlap dimension is used.

These computations verify the boundary unit-minor lemma through `s=3`, but
they do not prove the all-`s` correction-preservation assertion.  A proof
would need to show that the earlier-block elimination matrix is itself
unit lower triangular in the radial Toeplitz order, so that multiplying by
its inverse cannot alter the leading unit jet in (2).

## 4. Relation to the wall obstruction

The `s=1` raw-packet failure is not a contradiction: it uses uncorrected
columns and loses its pivot at the first wall row.  The present lemma
allows the finite radial corrections before taking the `E_k` restriction;
the correction is precisely what moves the missing wall residue back into
the chosen common-image class.  Thus the wall residue is an obstruction to
the naive lift, not to the corrected boundary recursion.

