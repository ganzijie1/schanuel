# Conjugate matching is the exact norm loss

## Status

- `THEOREM` records the algebraic-base and matching-embedding estimates in
  Chudnovsky's 2026 logarithmic-approximation paper.
- `AUDIT` applies its arithmetic norm ledger to the bounded-degree curve
  specialization of Note 296.
- `BARRIER` identifies the unavailable input as simultaneous logarithmic
  matching at the conjugate sheets, not merely bounded algebraic degree.

## 1. What the algebraic-base determinant proves

For one logarithm of an algebraic number in a degree-`d` field, the general
moving-center determinant has an arithmetic norm cost multiplied by `d`.
If the target scalar/logarithmic identity is compatible at `s` complex
embeddings, the irrationality-exponent bound improves from the full degree
cost to

```text
2d/s
```

for one normalized logarithm.  For compatible quotients of two logarithms,
the analogous factor is

```text
3d/s.
```

The paper explicitly warns that the analytic interpolation extends to
algebraic centers while the arithmetic replacement does not retain the
rational exponent: the leading norm term is multiplied by `d`, and fixed
degree does not turn this leading contribution into an error term.  Exact
matching at many embeddings is what cancels it.

## 2. Apply the ledger to the rank-three curve

In Note 296, an algebraic parameter `r` near `theta` lifts to a point
`x(r)` on one selected analytic sheet of a finite map

```text
t:C -> P^1.
```

The degree of `x(r)` is uniformly bounded, but its embeddings over the base
field correspond to the other sheets of this map.  At the selected embedding
we have

```text
log x(r) -> alpha a.
```

Complex conjugation always carries the selected analytic branch to its
complex-conjugate branch and commutes with `exp`.  In an absolute-embedding
count this gives the conjugate pair `s=2`; in the place convention it is
one complex place of weight two.  Apart from that same place, another
embedding sends the point to another sheet of `t^(-1)(theta)` (or to a
coefficient-conjugate curve), and there is no reason for its logarithm to
approach a scalar multiple of `sigma(a)`.  Thus the available matching is
generically one weighted archimedean place, not a full orbit.  Note 322
gives the exact bookkeeping.

Taking a norm therefore repeats the arithmetic denominator/height cost at
all `d` embeddings while the decisive analytic smallness occurs at only one
weighted archimedean place.
This is exactly the degree dilution already found abstractly in Notes 267,
268 and 276.

## 3. Why weak approximation does not manufacture matching

Weak approximation can choose an algebraic parameter whose conjugates are
near prescribed parameters on several coefficient-conjugate curves.  It
cannot supply the required target points.  For every embedding `sigma` one
would first need a point

```text
y_sigma in C^sigma,
log y_sigma in C sigma(a).
```

The original hypothetical counterexample supplies this at the selected
complex place, including its automatic complex-conjugate branch.  For
every other inequivalent archimedean place this is a new overdetermined
common-zero problem for two algebraic exponential polynomials in one
variable.  Its existence is neither a consequence of conjugating algebraic
coefficients (there is no Galois action on the transcendental value
`alpha`) nor of ordinary exponential closedness.

Thus simultaneous approximation cannot create the missing Galois orbit; it
can only approximate an orbit already known to exist.

## 4. Exact relation to the CM-period argument

Krisman's CM-period proof in Note 282 succeeds because rational
de Rham--Betti classes carry their whole Galois orbit by definition.  The
matching count is then the full orbit, and multiplicity-freeness compresses
it to a two-weight witness.

For the Schanuel cylinder, the relation is at one selected complex embedding
with `Qbar` coefficients.  Chudnovsky's norm ledger quantifies the same
failure:

```text
rational/orbit-stable relation:  s=d, no degree loss;
selected Qbar relation:           one weighted complex place only.
```

This is why the rational CM theorem and the numerical cylinder stop at the
same coefficient boundary.

## 5. Refined target

A conjugate route to WAMS_3 would require the following genuinely new
principle.

```text
TARGET 298.1 (orbit propagation)

If an algebraic curve C/Qbar has one generic point on the one-column
exponential line exp(C a), then enough coefficient-conjugate curves C^sigma
have corresponding points on exp(C sigma(a)) at inequivalent weighted
archimedean places to cross the exact determinant threshold, with
compatible local branches and heights.
```

No current Ax--Schanuel theorem gives this: functional transcendence controls
one varying complex family, whereas Target 298.1 propagates one isolated
numerical intersection across arithmetic embeddings.  In its full form it
is at least as strong as the missing algebraic-coefficient period statement.

## Source

- Gregory V. Chudnovsky, *Irrationality exponents of logarithmic numbers:
  Values, quotients, and graded approximation*, arXiv:2610.28079 (2026),
  especially Sections 9--12 and Theorems 10.1, 12.1 and 12.5.
