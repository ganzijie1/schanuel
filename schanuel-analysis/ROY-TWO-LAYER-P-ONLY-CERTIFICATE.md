# Two-layer Roy-box certificate at additive rank four

## 1. Fixed-layer defect

On the curve `U=V^2-1`, a fixed horizontal layer

```text
Z=mU+tV,       m=0,1,2,3
```

has sampled p-only Borel rank `54/55` for both `t=1` and `t=2`.  After
normalization, the same null functional occurs on both layers:

```text
18 p^(1,3,2,2) + 9 p^(2,1,3,2) + 2 p^(2,2,1,3).    (1)
```

Thus changing the common value of `t` does not repair the defect.

## 2. Mixed-layer chart

Use the eight-node rectangle

```text
(m,t) in {0,1,2,3} x {1,2}.
```

Columns are numbered by

```text
column = 2(4 node + jet) + epsilon.
```

The mixed chart

```text
(8,16,24,25,32,41,43,49)                           (2)
```

has the following three integer coordinates occurring in `(1)`:

```text
(144,-528,432).
```

Consequently `(1)` evaluated on `(2)` is exactly

```text
18*144 + 9*(-528) + 2*432 = -1296 != 0.             (3)
```

The fixed-layer scan supplies 54 independent integer vectors modulo
`1000003`; adjoining `(2)` gives rank 55.  Therefore the same 55 vectors
are independent over `Q`.  A second check modulo `1000033` gives the same
residue `-1296`.

## 3. Meaning

The transverse direction required at `n=4` is already present in Roy's
actual two-flow box.  It is not obtained by taking the union of separate
horizontal-layer spans: one maximal minor must mix columns from different
`t` layers.  This replaces the provisional use of a second quadratic curve
at this rank.

It does not yet prove all-rank strictness.  The all-rank compression must
show that a bounded rectangle of `(m,t)` nodes and the available invariant
jets realize the independent-slot polarization theorem after exterior
straightening.  The main remaining issue is repeated `(color,jet)` labels:
they cannot be duplicated at one node, and their node separation must be
preserved until the alternating product is formed.

Reproducible computations:

```text
computations/growing_node_p_only_span.py
computations/mixed_layer_chart_certificate.py
```
