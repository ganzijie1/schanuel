# Support matching does not prevent coefficient cancellation

## 1. The transversal support picture

Expand all maximal minors in the flag monomial basis and form the bipartite
support graph

```text
maximal minors  <->  allowed coefficient monomials.
```

At `A=2,q=2`, a memory-bounded extraction finds 211 independent real minor
rows. Their support graph has a perfect matching to all 211 flag monomials.
Grouped by the total exponent in the highest additive layer, the matched
monomial counts are

```text
top exponent:  2   3   4   5   6
count:        66  64  50  24   7.
```

These sum to 211 and agree with the nested-tail Hilbert count.

## 2. Perfect support matching is insufficient

`computations/a1_support_matching_audit.py` performs the exact base-case
comparison:

```text
q=1: support has a perfect matching, coefficient rank 12 of 22;
q=2: support has a perfect matching, coefficient rank 22 of 22.
```

Thus Hall's theorem explains the Newton/flag polytope but cannot establish
linear independence. At the collision `q=1`, matched determinant terms cancel
even though every required support edge is present.

## 3. Correct use of the matching model

A successful transversal proof needs a weighted or signed refinement. It must
choose a matching family whose coefficient determinant is a confluent
Vandermonde/Casoratian and hence factors into powers of `q`, `q-1`, and Euler
differences. A support-only LGV argument is valid only after a planar-network
model is found in which path-family weights are subtraction-free and the
Casoratian factor has already been extracted.

This explains why the exact `A=1` determinant
`-q^8(q-1)^25` is materially stronger than the existence of 22 support
matchings.

The dense-transition-matrix induction of semi-infinite Plucker theory is a
concrete way to refine support matching by coefficients; see
`SEMI-INFINITE-PLUCKER-FUSION-AUDIT.md`.
