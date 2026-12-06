# Independent Kummer monodromy excludes a holomorphic product pairing

## Status

`THEOREM` for canonical scalar periods obtained from the two Kummer
variations by tensor operations and rational contractions.  `BARRIER`
for Poincare biextensions, Deligne pairings, and height pairings as a
canonical holomorphic realization of `log(2)log(3)`.

## 1. The monodromy test

Let

\[
 M(a)=[\mathbb Z\longrightarrow\mathbb G_m],\qquad1\longmapsto a,
\]

and write `tau=2 pi i`.  Its Hodge extension coordinate is

\[
 L_a=\log a\pmod{\tau\mathbb Z},
\]

with period matrix represented by

\[
 P_a=\begin{pmatrix}1&L_a\\0&\tau\end{pmatrix}.
\]

For `M(2)` and `M(3)`, loops around the two origins give independent
monodromies

\[
 L_2\mapsto L_2+m\tau,
 \qquad
 L_3\mapsto L_3+n\tau.
\]

Any canonical holomorphic scalar period landing in a pure Tate line and
built by tensor, symmetric, exterior, and rational contraction operations
must be invariant under these translations.  But

\[
 \overline{\mathbb Q}[\tau,\tau^{-1},L_2,L_3]^{\mathbb G_a^2}
 =\overline{\mathbb Q}[\tau,\tau^{-1}].
\]

It cannot contain `L_2L_3`.  Directly,

\[
 (L_2+m\tau)(L_3+n\tau)-L_2L_3
 =m\tau L_3+n\tau L_2+mn\tau^2,
\]

which does not descend modulo a fixed pure Tate lattice.  The logarithm
product is an open, branch-framed matrix coefficient of
`M(2) tensor M(3)`, not a canonical pairing to a pure Tate line.

## 2. Why a biextension torsor does not solve it

A biextension may retain a local coordinate such as
`C=L_2L_3/tau`, but its monodromy adds

\[
 mL_3+nL_2+mn\tau.
\]

This is the biextension cocycle: it defines transition functions for a
torsor, not a global holomorphic scalar.  Choosing a branch or
trivialization recovers the product but destroys canonicity.

The canonical real Deligne splitting and the biextension metric instead
produce a real height.  They necessarily use real/complex-conjugate data
and do not give a holomorphic period coordinate.

The Poincare biextension canonically pairs a 1-motive with its Cartier
dual, not two unrelated Kummer motives.  Identifying `M(3)` with a dual
of `M(2)` requires extra, noncanonical polarization data; even after such
a choice the canonical metric is a real height.

## 3. Deligne and Beilinson pairings

The Deligne pairing is symmetric bilinear as a line in a Picard
groupoid, but at one complex point it supplies no canonical complex
basis.  Its algebraic symbol gives norms and cross-ratios; logarithms
enter the canonical Hermitian metric through real logarithmic norms.
Choosing a holomorphic trivialization again makes the coordinate branch
dependent.

Beilinson heights pair homologically trivial cycles in complementary
codimension and take values in a real height space.  Their archimedean
terms use Green currents or real Deligne cohomology.  For positive real
numbers a real-height expression may numerically equal
`log(2)log(3)`, but it has the wrong realization type for transporting a
complex algebraic relation.

Similarly, the rank-two `S`-unit regulator is canonical because it uses
the branch-free values `log|u|_v` at all places.  It is an alternating
determinant of valuation rows, not the desired symmetric holomorphic
pairing.  The ordinary motivic cup is the symbol `{2,3}` and is likewise
alternating.

`MONODROMY NO-GO.`  A canonical holomorphic closure must respect both
Kummer translations and therefore loses `L_2,L_3`; a construction which
keeps their product must retain open branch frames; a canonical metric
closure produces only a real/conjugate-valued height.

The remaining logical escape requires an additional rigid geometric
trivialization whose own monodromy cancels the biextension cocycle and
which is simultaneously arithmetic at every finite place.  This would
be a new cross-realization relation transporter, not a consequence of
standard Poincare, Deligne, or Beilinson pairing theory.

