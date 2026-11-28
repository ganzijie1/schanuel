# Unfiltered operator-space mapping-cone barrier

## 1. The tempting dimension count

For additive degree two, the orbit-column operator spaces at two distinct
nondegenerate spectral ratios each have dimension 18. Their joint span has
dimension 24, so their intersection has dimension 12, numerically equal to
the dimension of the additive-degree-one operator space.

This numerical equality does **not** identify the intersection with the old
layer.

## 2. Exact obstruction

`computations/operator_space_layer_audit.py` computes the intersection and
the natural block constraints exactly. The 12-dimensional intersection acts
nontrivially on both highest-degree coefficient inputs and highest-degree
curve outputs.

At fixed ratio `q=2`, impose the conditions expected of a block-embedded old
layer:

1. annihilate the two highest additive-degree input coefficients;
2. have zero image in the two output rows inaccessible to lower-degree
   coefficients.

The resulting subspace of the 18-dimensional operator space has rank six,
not 12. Hence there is no naive exact sequence

```text
0 -> E_(A-1) -> E_A -> six-dimensional quotient -> 0
```

in the unfiltered operator coordinates.

## 3. Corrected target

The six-new-directions dimension count remains useful only after passing to
the additive-degree Rees filtration. The required exact sequence must be
constructed for initial symbols or associated-graded determinant modules,
where lower-degree contamination is discarded. This returns the problem to
filtered strictness, but now with a precise flag ideal and Casoratian
structural blocks.

Accordingly, the next proof must:

1. define the Rees operator module and its exterior-power coefficient map;
2. identify its associated graded with the nested-tail transversal module;
3. use the `q(q-1)` Casoratians to prove graded surjectivity;
4. prove Rees flatness/strictness to lift surjectivity to the original packet.

Skipping step 4 would repeat the general DVR Bezout-cutoff error.

Even the associated-graded proof cannot invert its `2 x 2` blocks separately:
their integer maximal-minor contents acquire extra primes, while complete
global Plucker spans cancel those primes. See
`GRADED-BLOCK-CONTENT-CANCELLATION.md`.
