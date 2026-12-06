# The correct finite-deck closure theorem

**Superseded by Note 2286.**  The interpolation argument below is correct,
but it overlooks genericity: because the selected point is the
`Qbar`-generic point of `W`, one nonzero deck return already makes `W`
invariant under the full additive one-parameter subgroup.  No segment of
length `D_v+1` is needed.

The following replaces the overstrong AJR closure statement. Note 2280 gives
the preferred kernel-anchored form, in which the deck action is defined over
`Q` using the Tate coordinate `Z`.

## Finite directional deck principle (FDDP)

Let `a` be a rationally independent tuple whose `Qbar`-locus
`W=Zcl_Qbar(a,e^a)` has dimension `n-1`. Choose finite generators `f_j` of
`I(W)`. FDDP asserts that there is a primitive `v in Z^n` such that, with
\[
 D_v=\max_j\deg_t f_j(a+t(2\pi i)v,e^a),
\]
one has
\[
 (a+k(2\pi i)v,e^a)\in W,
 \qquad k=0,1,\ldots,D_v.
\]

The definition is independent of enlarging the generating set if `D_v` is
replaced by any common degree bound. It asks for one finite consecutive deck
segment, not infinitesimal coideal stability and not a tensor grid.

## Conditional closure theorem

**Theorem.** If FDDP holds for the `Qbar`-locus of every minimal Schanuel
counterexample, then Schanuel's conjecture holds.

**Proof.** A minimal counterexample has `dim W=n-1`. FDDP and univariate
interpolation put the entire line
\[
 L=\{(a+t(2\pi i)v,e^a):t\in\mathbb C\}
\]
inside `W`. Apply a `GL_n(Z)` exponential coordinate change sending `v` to
the last coordinate vector. The selected point remains generic, and the
generic fibre of the projection omitting the last additive coordinate has
dimension at least one. Its image therefore has dimension at most `n-2`.
The first `n-1` transformed exponential pairs lie in this image, so their
transcendence degree is at most `n-2`. They are rationally independent,
contradicting minimality. `square`

## Relation to the geometric route

Functional Ax--Schanuel and geometric AGPC can classify a branch once a
positive-dimensional analytic family exists. They do not imply FDDP for an
isolated point. Conversely, full Tate-jet AJR implies FDDP but is needlessly
strong and is already infinitesimally incompatible with a smooth
defect-one locus.

For logarithms of algebraic numbers, finite-degree faithfulness of the
Kummer tensor-period torsor through degree `D_v` implies FDDP. For arbitrary
complex exponentials, constructing the corresponding comparison object is
the unresolved arithmetic step.

This theorem is an exact finite target, but not a proof of FDDP. It should be
used as the closure interface for future theta, determinant, period, or
height constructions.
