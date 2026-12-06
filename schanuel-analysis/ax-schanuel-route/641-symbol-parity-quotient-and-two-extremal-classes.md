# Symbol parity quotient: multiplication by `ru` leaves the two extremal classes

## Statement

Let (K) be a field and

\[
V_b=\operatorname{Sym}^b(K^2)
 =\bigoplus_{i=0}^{b}K\,r^i u^{b-i}.
\]

For (b\ge 0), multiplication by the invariant (ru) defines

\[
\iota_b:V_b\longrightarrow V_{b+2},\qquad f\longmapsto ru,f.
\]

### THEOREM 1 (exact symbol quotient)

The map (iota_b) is injective and

\[
V_{b+2}/ruV_b
 \cong K r^{b+2}\oplus K u^{b+2}.
\]

The quotient is the direct sum of the highest- and lowest-weight lines for

\[
H=r\partial_r-u\partial_u.
\]

Their weights are (b+2) and (-(b+2)), respectively.

### Proof

The monomial basis of (V_{b+2}) is

\[
r^{j}u^{b+2-j},\qquad 0\le j\le b+2.
\]

For (0\le i\le b),

\[
\iota_b(r^iu^{b-i})=r^{i+1}u^{b-i+1}.
\]

These are exactly the (b+1) interior basis monomials with

\[
1\le j\le b+1.
\]

They are linearly independent, proving injectivity. The two remaining basis
monomials are (r^{b+2}) and (u^{b+2}), giving the displayed quotient.
The formula for (H) gives the two weights immediately. \(square)

## Truncated rectangle

For the finite source box

\[
A_L=K[r,u]/(r^{L+1},u^{L+1}),
\]

the same argument applies whenever (b+2\le L). At the top boundary, the
monomials with exponents (>L) vanish; the reflected statement is obtained
by the Gorenstein involution

\[
r^iu^j\longmapsto r^{L-i}u^{L-j}.
\]

Thus every interior symbol block has exactly two new extremal classes, and
the blocks above the middle are their reflected duals. This is the finite
weight-theoretic source of the two angular boundary generators.

## Relation to the Ax--Schanuel boundary complex

Theorem 1 is an exact statement about the associated-graded quadratic-cone
symbol. It does **not** by itself identify multiplication by (ru) with the
actual centered Stirling differential. The missing comparison is a filtered
chain map whose leading term is (iota_b), with the Weyl/Appell frequency
factor carried along. If that comparison is triangular with nonzero diagonal,
the two extremal symbol classes survive in the actual boundary quotient; the
Gorenstein reflection then supplies the upper class from the lower one.

This formulation sharpens the remaining target in Notes 64, 75, and 640:
the unresolved point is not the representation-theoretic quotient, but the
filtered lifting of its (ru)-symbol through the lower-tail coupling terms.

## Small exact check

For (b=2), the map is

\[
\{r^2,ru,u^2\}\longmapsto
\{r^3u,r^2u^2,ru^3\}\subset V_4,
\]

and the quotient basis is ({r^4,u^4}). This is the first nontrivial
collision block and matches the two residual angular classes in the finite
block computations.

## Status

`THEOREM`: exact symbol quotient and extremal-weight identification.

`TARGET`: construct the filtered chain map from the centered Stirling complex
to this symbol model, including the finite frequency-unit and arithmetic
anchor compatibilities.
