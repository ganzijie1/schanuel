# Right-stabilizer barrier to coefficient exchange

## 1. A tempting polymatroid argument

The nested-tail monomials are bases of a discrete/lattice-path polymatroid.
Their exchange graph is connected and their toric ideal is governed by
symmetric exchange relations. One might try to prove equality of the
determinantal span with the flag space as follows:

1. exhibit one extremal coefficient monomial;
2. show the determinant span is invariant under the flag-preserving operators
   `x_j partial_(x_i)`;
3. reach every allowed monomial by exchanges.

A simple sufficient condition for step 2 is right stability of the orbit
operator space `L`:

```text
L X subset L.                                           (1)
```

Indeed differentiating a determinant in direction `Xp` then replaces one
orbit column at a time by another column in `L`.

## 2. Exact stabilizer calculation

`computations/operator_right_stabilizer_audit.py` solves (1) as a linear
system. The dimensions are

```text
A=1: 12,
A=2:  1,
A=3:  1.
```

For `A>=2`, the stabilizer consists only of scalar matrices. It does not
contain the block Borel algebra or the elementary polymatroid exchange
operators.

## 3. Consequence

The determinant span can still be the full polymatroid module, as the complete
`A=2` calculations prove, but its exchange symmetries are emergent exterior
symmetries. They must be realized by linear combinations of Plucker relations
among several maximal minors, not by replacing a single orbit column.

Thus standard results on normal/Koszul transversal-polymatroid base rings
describe the target and its straightening relations, but do not alone prove
that the specialized orbit minors surject onto it. A valid proof must build a
chain map from the orbit exterior complex to the polymatroid exchange complex
and prove it is onto after structural localization.

Relevant background includes Herzog--Hibi on discrete polymatroids and
Schweig on lattice-path polymatroid toric ideals:

- https://www2.math.ethz.ch/EMIS/journals/JACO/Volume16_3/hu5078534ulv240g.fulltext.pdf
- https://arxiv.org/abs/1006.2560

Support-level polymatroid matching is also insufficient: at `q=1` the support
graph still has a perfect matching although the coefficient rank drops from
22 to 12. See `SUPPORT-MATCHING-CANCELLATION-BARRIER.md`.
