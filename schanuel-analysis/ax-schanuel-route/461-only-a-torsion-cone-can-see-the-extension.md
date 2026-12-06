# Only a torsion cone can see the extension

## Status

`THEOREM` for determinant lines of exact sequences and generically acyclic
perfect cones.  `BARRIER` for ordinary non-split extensions and for the
alternating syntomic `d_2` as a detector of the symmetric logarithm
product.  `TARGET` for a canonical symmetric biextension differential.

## 1. Extensions are invisible to the determinant line

Let

\[
 0\longrightarrow U\longrightarrow E\longrightarrow M\longrightarrow0
\]

be a short exact sequence of finite locally free modules over a Dedekind
or arithmetic base.  There is a canonical isomorphism

\[
 \det E\simeq\det U\otimes\det M.
\]

It contains no extension class.  If `U` is saturated and `M` carries the
orthogonal quotient metric, the Gram--Schur identity makes this
isomorphism an isometry at every archimedean place; there is no finite
correction.  Consequently Arakelov degrees add exactly.

Using a separately prescribed metric on `M` creates only a metric anomaly.
It is not a Smith divisor.  If the quotient contains torsion `T`, the sole
finite correction is its Fitting ideal, with local exponent
`length_p(T)`.

Over an affine Dedekind ring, a sequence with projective quotient even
splits as a sequence of modules.  Non-splitting may survive in a
filtration, connection, Frobenius, or Galois structure, but the ordinary
determinant functor forgets it.

## 2. Exact cone criterion

Let `f:C -> D` be a map of perfect complexes which becomes a
quasi-isomorphism over the fraction field, and put `R=Cone(f)`.  Then

\[
 \lambda(D)\otimes\lambda(C)^{-1}\simeq\lambda(R).
\]

The relative Fitting fractional ideal is

\[
 \mathfrak F(R)=
 \prod_i\operatorname{Fitt}(H^i(R)_{\rm tor})^{(-1)^i}.
\]

At a DVR,

\[
 v_{\mathfrak p}\mathfrak F(R)
 =\chi_{\mathfrak p}(R)
 =\sum_i(-1)^i\operatorname{length}H^i(R_{\mathfrak p}).
\]

Thus a rank-one determinant line retains a nontrivial relative finite
factor if and only if this torsion Euler length is nonzero somewhere.
Torsion in adjacent degrees can still cancel; then only higher Fitting
data, not the determinant, can see it.

The minimal local model is

\[
 C_\mu=[\mathcal O\mathop{\longrightarrow}^{\mu}\mathcal O].
\]

For nonzero `mu`, its torsion is `O/(mu)` and its relative Fitting ideal
is `(mu)`.  If `mu` is a unit the cone is contractible; if `mu=0` it is
not generically acyclic.  Every effective derived completion must contain
this model after local cancellation of acyclic summands.

For algebraic `mu`, the finite length and the conjugate archimedean norms
are still balanced by the product formula.  The cone supplies the correct
place for a divisor, but a contradiction additionally needs exceptional
smallness of the same metrized section.

## 3. Why an upper-triangular extension is still invisible

For a filtered total differential

\[
 d_E=\begin{pmatrix}d_U&\theta\\0&d_M\end{pmatrix},
\]

with generically acyclic diagonal complexes, determinant torsion is the
product of the two diagonal torsions.  The off-diagonal extension
`theta` is invisible.

It becomes visible only when two classes survive on an early page of a
spectral sequence and the first nonzero higher differential between them
is multiplication by a nonzero nonunit `mu`.  If there is no reverse
Euler cancellation, the residual total complex is locally `C_mu`.

This proves that the `d_2` isolated in Note 451 has the right categorical
shape.  Ordinary Schur, graph-lattice, and stable-Fitting completions do
not.

## 4. The symmetry mismatch

The two Kummer classes `kappa_2,kappa_3` have cohomological degree one.
Their Yoneda or cup product is graded alternating:

\[
 \kappa_2\smile\kappa_3=-\kappa_3\smile\kappa_2.
\]

Equivalently in characteristic zero,

\[
 \operatorname{Sym}^2(V[1])\simeq\wedge^2V[2].
\]

The circuit second fundamental form lies in `Sym^2(T^*)`, while the
natural obstruction differential lies in `wedge^2(T^*)`; the natural map
from the former to the latter is zero.  Hence the ordinary length-three
extension detects an alternating Kummer symbol, not the symmetric scalar
`log(2)log(3)` used by the quadratic circuit relation.

Writing the product as an `S`-unit regulator determinant does not repair
this: the resulting two-by-two determinant is a product of split rank-one
determinant lines and remains product-formula neutral.  A symmetric block
with off-diagonal entry `mu` has determinant `-mu^2`; extracting one
framed off-diagonal minor is not a canonical determinant construction.

`REMAINING TARGET.`  The only symmetric derived escape presently not
excluded is a canonical arithmetic height or biextension pairing

\[
 \mu=h(\kappa_2,\kappa_3)
\]

which itself becomes the first nonzero rank-one differential of a
generically acyclic cone.  It would also have to carry a complex metric
whose holomorphic value is exactly `log(2)log(3)`, rather than a real
height, an absolute value, or its square.  No such construction is
currently available in the route.

