# Local obstruction recursion for corrected finite packet lifts

## 1. The recursion does not use the global overlap dimension

Fix `s,v`.  Let `R_v` be the exact finite common-image relation

\[
 R_v=(A_{<v},-A_v),
 \qquad K_0=\ker R_v.
\]

Write `Y_0:K_0\to` (finite output rows) for the common image
`(x_{<v},x_v)\mapsto A_{<v}x_{<v}`.  If `E_k` is the next Ferrers block,
define recursively

\[
 K_k=\ker(\beta_k),
 \qquad
 \beta_k=\operatorname{res}_{E_k}\circ Y_{k-1}:K_{k-1}\to\mathbf Q^{E_k}.
\]

The exact obstruction to lifting a prescribed packet vector `b` on `E_k`
is its class in

\[
 \operatorname{coker}\beta_k
 =\mathbf Q^{E_k}/\operatorname{im}\beta_k.       \tag{1}
\]

Thus the corrected packet lift exists at this stage iff the desired
leading vector has zero class in (1).  If `beta_k` is surjective, an exact
right inverse `sigma_k` gives lifts

\[
 \Theta_{k,b}=\sigma_k(b),
 \qquad K_k=K_{k-1}\cap\ker(Y|_{E_k}).               \tag{2}
\]

This is the finite Toeplitz version of obstruction killing.  It is a
construction in the actual source relation and does not assume a formula
for `dim W` or for any stage quotient.

## 2. Exact rational certificate for `s=1,2`

The script `tools/construct-d2-corrected-packet-lifts.py` computes `K_0`,
then each `beta_k`, chooses pivot columns, and forms

\[
 \sigma_k=\text{(pivot source columns)}\cdot
             (\text{pivot block})^{-1}.              \tag{3}
\]

It verifies directly:

* `R_v sigma_k=0` (the two Hermite images are equal);
* all earlier Ferrers rows vanish;
* the restriction to `E_k` is the identity right inverse;
* the next source space is exactly `ker beta_k`.

For `(s,v)=(1,1)`, the sole stage has four rows and
`coker beta_1=0`.  For `(2,1)`, the three stage sizes are `4,8,12`, and
the successive cokernels are `0,0,0`; for `(2,2)`, the stage sizes are
`4,4,4`, again with cokernels `0,0,0`.  The same exact recursion also
gives zero cokernel at every stage for `(3,1)`, `(3,2)`, and `(3,3)`;
their block sizes are respectively
`4,8,12,16,20`, `4,8,12,12,12,12`, and six blocks of size `4`.
These are exact computations over `Q`; no global overlap dimension is
used in the assertions.

The same local right-inverse recursion has now been run on page `s=4`.
For `v=1,2,3`, every Ferrers stage has obstruction cokernel zero:

```text
s=4,v=1: 7 stages, 112 lifted rows
s=4,v=2: 9 stages, 140 lifted rows
s=4,v=3: 10 stages, 108 lifted rows
```

All assertions are over `Q`, including the explicit pivot-block inverses.
This extends the exact local-surjectivity evidence beyond the previous
`s<=3` audit, while still leaving the all-page normal-form identification
unproved.

The endpoint level `s=4,v=4` also closes exactly: ten stages of four rows,
40 lifts in total, all obstruction cokernels zero, and every pivot minor is
the unit `1`. Thus the entire `s=4` Hermite tower has now passed the local
right-inverse test.

The resulting source columns are corrected finite lifts.  They are
canonical pivot/Popov sections; postcomposition with the prescribed
invertible packet diagonal gives the inverse-chart normalization, as made
explicit below.  Their radial supports are recorded by the script for the
remaining all-order support analysis.

## 3. What this proves and what it does not

The recursion proves a sharper conditional statement: if all local
obstructions vanish, then the packet lifts of Note 1146 exist.  There is no
second normal-form obstruction.  Indeed, if `sigma_k` is the identity right
inverse in (2) and `D_k` is the prescribed invertible packet diagonal of
Note 1146, replace it by

\[
                         \widetilde\sigma_k=\sigma_kD_k.             \tag{4}
\]

The relation equation and all earlier zero restrictions are preserved,
while restriction to `E_k` is exactly `D_k`.  The remaining coordinates
are necessarily in later Ferrers blocks or outside the selected Ferrers
set.  Thus surjectivity of every `beta_k` is both necessary and sufficient
for the corrected packet-lift theorem.

It does **not** yet prove the all-`s` vanishing of `coker beta_k`.  By (4),
however, no separate prescribed-diagonal theorem remains.  The remaining
general theorem is exactly the local surjectivity of `beta_k`, not a
dimension count plus an additional normal-form assertion.

## 4. Finite-field audit

The checker `tools/check-local-surjectivity-modp.py` was run at
`p=1,000,003`. For `s=4` and every `v=1,2,3,4`, every Ferrers stage had
zero obstruction cokernel and full stage rank. This independently confirms
the `s=4` recursion after reduction modulo a large prime.

For `s=5,v=1`, the modular run still timed out after five minutes while
materializing the full exact matrix. This is a construction bottleneck, not
a detected rank defect; a sparse block generator is needed before a useful
`s=5` modular audit can be made. Consequently the verified computational
range remains `s<=4`, and no characteristic-zero all-page claim follows.

The checker has since been changed to generate the cached coefficient formula
directly in ℓ_p, avoiding the intermediate rational matrix. With this path,
`s=5,v=1` passes all nine stages and `s=5,v=2` passes all twelve stages at
`p=1,000,003`, again with zero obstruction cokernel at every stage. The
remaining slopes `v=3,4,5` were then run at `p=101`: `v=3` has fourteen
stages, `v=4` has fifteen, and `v=5` has fifteen, with zero obstruction
cokernel at every stage. Thus the entire `s=5` page passes the finite-field
recursion at `p=101`; the first two slopes were independently checked at
`p=1,000,003`. This is strong finite-order evidence for the Ferrers
recursion, but it still does not prove the all-`s` characteristic-zero
normal-form theorem.
