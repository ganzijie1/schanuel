# Six-block chart cover and the first mixed defect packet

In the falling/Pascal basis the source is the direct sum of six jet blocks
indexed by `(node,epsilon)`. For `A=2`, `n=3`, taking one of the three jet
columns from each block gives only `3^6=729` minors, versus `18564`
unrestricted minors. Modulo `1000003`, their generic rank is `208/211`.

Every fixed additive-multidegree projection is full rank. The three missing
directions are cross-multidegree extension classes, not failures of a local
color factor.

At `q=2`, exactly three further charts complete the rank:

```text
(1,6,7,8,12,13),
(1,6,7,8,12,15),
(1,6,7,8,13,14).
```

They all omit `(node 0,epsilon 0)`, double `(node 1,epsilon 0)` by taking
jets zero and one, and otherwise take one column per occupied block. Their
node-two choices are `(0,0),(0,1),(1,0)`, the three monomials of a quadratic
binary form. Hence the `211-208=3` defect is one complete `Sym^2` packet,
exactly as predicted by the two-row Koszul/EK layer.

The second compound lattice of a `3 x 3` Pascal pencil has Smith invariants
`(1,1,2)`. Its only integral cost is therefore factorial prime `2`, already
present in the Hasse/Smith budget.

The three supplements have rank `211` at sampled `q=-3,-2,2,3,4`, but only
`209` at `q=-1`. At `q=-1`, four charts of the same `2/0` exchange type,
with different jet placements, again close the rank. The invariant object
is a finite chart cover rather than one global Plucker basis.

The next uniform lemma should filter charts by capacity violations. Its
first quotient is the quadratic packet above; higher quotients should be
the corresponding `Sym^t` EK packets with only factorial Smith support.

Reproducible calculation: `computations/capacity_restricted_plucker_span.py`.
