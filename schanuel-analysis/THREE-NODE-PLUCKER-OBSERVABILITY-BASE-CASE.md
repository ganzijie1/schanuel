# Three-node Plucker observability: symbolic base case

## 1. Parameterized packet

Take additive degree one, spectral degree one, the two jets `1,D`, and three
curve nodes. Normalize the spectral value at the first node to one and let the
successive values be `1,q,q^2`. Columns are ordered by
`(node,jet,multiplier)` with multiplier in `{1,V}`. The full matrix has shape
`4 x 12`; its allowed quartic coefficient space is
`(p_1,r_1)^2 intersect m^4`, of dimension 22.

## 2. Exact exterior-observability determinant

`computations/a1_symbolic_observability_determinant.py` selects 22 explicit
four-column subsets. Express their maximal minors in the 22 allowed coefficient
monomials. The resulting `22 x 22` coefficient matrix has determinant

```text
-q^8 (q-1)^25.                                         (1)
```

Consequently the three-node maximal minors span the entire flag space over
every field in which `q(q-1)` is nonzero. This is a parameterized proof of the
`A=1` reverse-Laplace identity, not a numerical rank computation.

If the spectral value at the first node is `b` rather than one, scaling the
spectral coefficient block shows that (1) becomes

```text
-b^44 q^8 (q-1)^25.                                    (2)
```

For the arithmetic model `b=3`, `q=2`, this is exactly `-2^8 3^44`, matching
the independently extracted integer basis determinant.

## 3. Interpretation

Two nodes give full pointwise row rank but only 18 of the 22 Plucker weight
directions. Formula (1) identifies the missing mechanism: the third node
performs a finite-difference interpolation whose determinant is a power of
`q-1`. The power of `q` records nonzero spectral scaling. No
coefficient-dependent factor occurs.

This is the arithmetic shape needed by the adelic argument. Failure can occur
only at structural primes dividing the fixed base, spectral ratio, or their
difference. Those factors are charged once in the
Euler--Vandermonde/node-collision budget, rather than once per coefficient
direction.

## 4. Uniform target

For general additive degree `A`, construct a flag-monomial basis of maximal
minor combinations whose coefficient determinant factors as

```text
unit * b^alpha q^beta (q-1)^gamma
       * product of Euler/factorial structural factors. (3)
```

The Lagrange recursion `C=1+2zC^2+zC^3+z^2C^4` gives the required basis
cardinalities. A recursive block-triangular construction proving (3) would
settle coefficient-prime strictness uniformly.
