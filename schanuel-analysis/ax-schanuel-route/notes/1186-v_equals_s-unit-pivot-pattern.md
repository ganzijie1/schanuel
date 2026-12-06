# The `v=s` local obstruction has unit pivots in the exact recursion

The exact common-image lift recursion was inspected over `Q` for `s=1,2,3`
with `v=s`. Every Ferrers stage has obstruction cokernel zero, and every
selected pivot block has determinant exactly `1`:

```text
s=1: 1 stage, determinant 1
s=2: 3 stages, determinants 1,1,1
s=3: 6 stages, determinants 1,1,1,1,1,1
```

The pivot columns are not given by a single stable source-coordinate formula
(their chart labels change with `s`), but the determinant is invariant under
the relation-compatible row operations used by the recursion. This supports
the following sharper all-order sublemma:

> For `v=s`, the stage restriction `beta_k` admits a relation-compatible
> right inverse whose pivot minor is unimodular over `Z`.

If proved, this gives local surjectivity and closes the `v=s` boundary
subcase: the Hermite support identity makes all positive excess strictly
stage-raising, so the correction is `D(I+N_+)` with `D` unimodular and
`N_+` nilpotent.

This is still a conjectural all-order statement. The current evidence is
exact rational, not modular, but only through `s=3`; `s=4` exact
materialization is currently dominated by coefficient-matrix construction.

To separate the mathematical statement from that construction bottleneck, the
new lightweight checker `tools/check-vs-local-beta-modp.py` computes only the
relative common-image recursion modulo a good prime. It gives, at
`p=1,000,003`, ten successive full-rank stages for `s=4`, with every pivot
determinant equal to `1`. Thus the unit-pivot pattern survives the fourth
page in the actual relative recursion; the remaining missing step is the
characteristic-zero/all-order derivation, not a page-four numerical failure.

In the declared chart, the `s=4` run uses the same four previous-layer
columns at all ten stages: `u=11` with
`(a,r,v)=(5,2,1),(4,2,1),(4,3,1),(3,3,1)`. The labels are chart-dependent,
but this stage-independence is consistent with a fixed unitriangular right
inverse followed by successive kernel updates.
