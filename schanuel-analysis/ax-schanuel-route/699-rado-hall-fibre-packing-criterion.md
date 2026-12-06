# 699. Rado--Hall criterion for collision-fibre packing

## 1. Row-coordinate matroid model

Fix an allowed row universe `R` (for example, rows before the cutoff). For
each collision fibre `F`, specify a candidate row set `A_F subset R`. The
candidate set must consist of actual row coordinates from its leading-cone /
Ferrers block; arbitrary linear combinations are not allowed.

Each `rho in R` has an actual global row vector `v_rho`. The target is to
choose `|F|` distinct coordinates from `A_F` for every fibre, with all chosen
row vectors linearly independent.

Local Ferrers nonvanishing says that each fibre can be handled separately. It
does not say that the row coordinates can be shared by several fibres.

## 2. Independent-representative criterion

Create `|F|` copies of every fibre `F`. Each copy may choose one element of
`A_F`. Let `M` be the linear matroid on the row coordinates, where independence
is linear independence of the actual vectors `v_rho`.

> **Rado--Hall criterion.** There is a distinct independent representative for
> every copy if and only if, for every set `I` of copies,
>
> ```text
> rank_M(union_(i in I) A_i) >= |I|.
> ```

Because copies of one fibre have the same candidate set, it is enough to test
the compressed conditions

```text
rank_M(union_(F in S) A_F) >= sum_(F in S) |F|
```

for every fibre subset `S`.

The forward implication is immediate from the chosen independent rows. The
reverse implication is the standard matroidal SDR theorem, proved by
induction using either a strict subset or an equality subset and contraction.

## 3. Relation with the bicone filtration

By Note 696, the candidate rows `A_F` lie in the coordinatewise upper cone of
the fibre's leading label `(X0,Y0)`. By Note 693, each individual Ferrers block
has full rank. The remaining global statement is therefore the rank
inequality

```text
cone-Hall(S): rank_M(union of candidate rows for S)
             >= total size of the fibres in S.
```

This is the correct version of the Hall target: it preserves both the actual
row-coordinate restriction and the no-duplicate-row condition.

## 4. Finite verification interface

For fixed `L`, construct all candidate row sets from the finite bicone cones,
then compute the linear matroid rank of their unions. Cone inclusion permits
antichain compression, so one need not enumerate every fibre subset. Passing
all compressed inequalities yields a global nonzero minor by the criterion;
Note 694 then supplies the determinant factorization and sign ledger.

## 5. Current status

- Individual fibre rank: proved in Note 693.
- Bottom layer `c=d=0` disjoint packing: proved in Note 697.
- All fibre-subset cone-Hall inequalities: open.
- `L=1,2` finite instances: verified by the band checker.
- `L=3`, fixed greedy seed 19: local fibres succeed but global rank is `583/588`.

Thus the high-layer problem is now a precise matroidal rank theorem, rather
than a search for a lucky processing order.
