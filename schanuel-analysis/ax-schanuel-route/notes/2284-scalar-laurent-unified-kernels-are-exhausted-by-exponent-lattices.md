# Scalar Laurent unified kernels are exhausted by exponent lattices

The unified kernel of Note 2276 uses row functions and reciprocal column
functions on the Kummer rectangle. Suppose one stays in the scalar Laurent
algebra
\[
 R=\mathbb Q[t^{\pm1},u^{\pm1}]
\]
and imposes the two properties needed by the construction:

1. a matched row/column pair multiplies to `1`, so its diagonal integral is
   exactly `log(2)log(3)`;
2. unmatched products are nonconstant Laurent monomials/combinations whose
   integrals against `dt du/(tu)` are rational.

For a row function `g` to have a reciprocal column function in the same
Laurent algebra, `g` must be a unit of `R`. The units are exactly
\[
 R^\times=\{c\,t^p u^q:c\in\mathbb Q^\times,\ (p,q)\in\mathbb Z^2\}.
\]
Indeed, the Newton polytope of a product is the Minkowski sum of the Newton
polytopes; if `gh=1`, both polytopes are singletons.

Therefore every scalar Laurent biorthogonal family is, up to rational row
and column units, indexed by exponent vectors `(p_i,q_i)`. Its moment matrix
has entries
\[
 A_{p_i-p_j}B_{q_i-q_j},
\]
precisely the exponent-lattice family audited after Note 2276. Linear slopes,
reversals, sparse progressions, and small permutations are not examples of a
larger scalar class; they are the entire low-complexity Laurent-unit class.

This classification is deliberately scoped to Laurent-polynomial units. A
general rational function has zeros or poles away from `0` and infinity;
its positive or negative moments introduce additional logarithmic periods,
so it no longer has the property that every off-diagonal entry is rational.
Those extra periods would require a vector-valued cancellation mechanism.

Hence a successful refinement cannot be another scalar rational change of
variables inside the same Kummer rectangle. It must use at least one of:

* a matrix-valued local system whose extra periods cancel by an exact
  complex;
* a theta/line-bundle construction retaining deck labels;
* a higher-depth tensor motive with an integral comparison lattice.

This narrows the remaining determinant search to structures capable of
carrying nontrivial extension data, exactly as predicted by the rank-five
cross-kernel and the tensor-period analysis.
