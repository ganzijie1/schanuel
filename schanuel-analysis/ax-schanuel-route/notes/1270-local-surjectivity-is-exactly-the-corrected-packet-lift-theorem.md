# Local surjectivity is exactly the corrected packet-lift theorem

The finite obstruction recursion of Note 1147 can be sharpened.  The
previous formulation left two apparent tasks: prove that every local map
`beta_k` is onto, and normalize a right inverse to the chart-packet matrix.
The second task is automatic.

## 1. Equivalence

Let `K_(k-1)` be the source relations whose common image vanishes on the
earlier blocks, and let

\[
 \beta_k:K_{k-1}\longrightarrow \mathbf Q^{E_k}
\]

be restriction of that common image to the next block.  Let `D_k` be the
invertible matrix

\[
 D_k=U_{v,m_k}(I_2\otimes G_{q,m_k})
\]

specified in Note 1146.

If a corrected packet lift exists, its restriction is `D_k`, so `beta_k`
is onto.  Conversely, if `beta_k` is onto, choose a right inverse
`sigma_k`.  Then

\[
                         \Theta_k=\sigma_kD_k                 \tag{1}
\]

satisfies the complete relation equation, vanishes on every earlier
block, and restricts to `D_k` on `E_k`.  After the earlier and current
blocks are removed, every other selected coordinate is by definition in a
later block.  Hence (1) also has the later-support property of Note 1146.

Therefore

\[
 \boxed{\text{corrected packet lifts exist at every stage}
 \iff \operatorname{coker}\beta_k=0\text{ at every stage}.}       \tag{2}
\]

## 2. Consequence for the peeling proof

The positivity and terminal-cap arguments of Note 1267 can now be invoked
as soon as (2) is proved.  No packet-compatible Popov normalization remains
after local surjectivity.  Thus the all-height gap is a single all-order
rank theorem:

> the complete ordered Ferrers restriction of the finite common-image
> relation is successively onto.

The exact computations prove this through `s=4` over `Q`; the complete
page `s=5` passes the modular recursion described in Note 1147.  These are
certificates at fixed order, not an all-order proof.

## 3. The next determinant target

Successive surjectivity is equivalent to a block lower-triangular minor
whose `k`-th diagonal block has `|E_k|` columns and nonzero determinant.
The useful construction must choose those columns before row reduction.
The natural candidate is the translated two-sided rational Ferrers section
of Note 1210, augmented by the two exceptional level-one spines.  The
remaining work is consequently an interval/Hall theorem: at every stage,
the required rational columns must lie inside the finite source interval,
and the chosen intervals for earlier stages must leave enough columns for
the later blocks.

This is narrower than the earlier ``surjectivity plus normal form'' target,
but it is still unproved.  In particular, Note 1269 shows that one cannot
obtain the needed columns merely by shifting smaller-page relation kernels.
