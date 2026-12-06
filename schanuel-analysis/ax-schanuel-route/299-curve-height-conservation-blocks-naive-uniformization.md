# Curve height conservation blocks naive moving-base uniformization

## Status

- `THEOREM` records the standard height calculation for evaluating sections
  and jets at algebraic points of one fixed projective curve.
- `BARRIER` shows that quotienting the interpolation space by the curve ideal
  lowers its dimension but does not make the moving-base height contribution
  lower order.
- `TARGET` isolates the extra cancellation a successful fixed-curve
  determinant would have to exhibit.

## 1. Projective model of the counterexample curve

Let `C` be the normalization of the projective closure of the rank-three
counterexample curve in a fixed toric compactification.  Let `L` be an ample
line bundle containing the restrictions of the Laurent monomials used in an
auxiliary determinant.  For an algebraic point `P in C(Qbar)`, write `h_L(P)`
for its logarithmic height.

After a fixed denominator divisor is included, every Laurent polynomial of
ambient degree at most `D` restricts to a section of `L^(cD)`, with `c`
depending only on the compactification.  Standard functorial height bounds
give

```text
h(s(P)) <= cD h_L(P)+O_C(D+h(s)).                  (1.1)
```

The same statement for a jet of fixed or growing order has an additional
linear contribution from the chosen local parameter and the differential
denominator divisor.  It remains linear in `h_L(P)` with coefficient equal
to the total line-bundle degree carried by the row.

## 2. Determinant-line cost

Take `M` evaluation/jet rows and any nonzero `M x M` minor.  Multilinearity
places the minor in the determinant of the corresponding evaluation bundle.
Its base-point contribution is bounded at the scale

```text
(sum of row degrees) h_L(P).                       (2.1)
```

For a degree packet whose typical restricted degree is `Theta(D)`, this is

```text
Theta(M D h_L(P)).                                 (2.2)
```

Passing from ambient monomials to

```text
H^0(C,L^D)=ambient packet / I(C)
```

reduces the number of independent columns from an ambient Hilbert polynomial
to the linear curve Hilbert polynomial.  It does not reduce the degree of a
typical surviving section.  Consequently it changes `M`, but not the factor
`D h_L(P)` per determinant row.

## 3. Sharp elementary model

On `C=P^1` with affine coordinate `t`, take `P=p/q` in lowest terms and the
section `t^D`.  Its denominator is exactly `q^D`, so

```text
log denominator(t(P)^D)=D log |q|=D h(P)+O(D).
```

No equation defining the curve can remove this term: the curve is already
the full parameter line.  More generally, for every nonconstant rational
function `f:C->P^1`, functoriality gives

```text
h(f(P))=deg(f) h_C(P)+O_f(1)
```

outside the usual bounded comparison constants for the chosen height.  Thus
linear point-height growth is not an artefact of ambient coordinates.

## 4. Why ordinary normalization is insufficient

Dividing two sections of the same degree cancels their common line-bundle
class and produces a rational function.  But a nonconstant rational function
still has positive map degree and therefore height linear in `h_C(P)`.
Uniform `O(1)` evaluation height on an unbounded set of algebraic points can
occur only for a constant function (or on a special bounded-height set).

Likewise, a Wronskian or Pluecker normalization may cancel the common
projective scale, but its remaining rational function has a divisor.  Unless
the determinant structure proves that this divisor is trivial, the moving
base cost survives with a positive coefficient.  Rational strictness of a
Rees or Hodge filtration does not imply such arithmetic triviality.

## 5. Consequence for Target 297.1

The naive form of Target 297.1 is false as a general section estimate.  A
successful determinant must have an additional property beyond being
restricted to a fixed curve.  Sufficient mechanisms would include:

1. a proved constant (trivial-divisor) normalized determinant;
2. smallness at enough conjugate embeddings to pay the norm cost;
3. an integral product formula in which finite-place divisibility exceeds,
   rather than merely equals, the curve evaluation denominator;
4. a multi-center reciprocity identity cancelling the total evaluation
   divisor.

The first option is incompatible with a determinant that must detect varying
general-position rows unless a new canonical trivialization exists.  The
second is the orbit-propagation target of Note 298.  Notes 269, 271 and 292
show that the currently available factorial and Frobenius divisibility only
matches the denominator.  No fourth mechanism is presently known.

## 6. Updated proof boundary

### Endpoint refinement

The order estimate of size \(M D h_L(P)\) does not determine its leading
coefficient.  Note 315 shows that, in an endpoint holonomy determinant, a
uniform saving from coefficient \(1\) to any \(\kappa<1\) may already
suffice, even though the cost remains of the same order.  Such a saving
would have to come from the full filtered rank profile of the exact
evaluation map and survive row-content normalization.  The present note
rules out a sublinear estimate for arbitrary sections; it does not rule out
that more delicate positive-proportion saving for the special cylinder
matrix.

Combining Notes 296--299 gives the following sharper endpoint.

```text
rank-three WAMS counterexample
 -> fixed algebraic curve and H^(-2) one-place approximation
 -> generic logarithm lower bound loses the 3/2 ambient exponent
 -> fixed-orbit optimal determinants are nonuniform in the moving base
 -> restricting to the curve preserves a linear D h(P) determinant cost
 -> a second arithmetic smallness or conjugate matching is indispensable.
```

This rules out a broad class of proposed fixes based only on replacing the
ambient coordinate ring by the curve coordinate ring.

## Sources

- Standard Weil-height functoriality on projective curves.
- Arithmetic Hilbert--Samuel/evaluation height estimates for powers of an
  ample line bundle.
- Notes 249, 267--271 and 296--298 for the corresponding determinant and
  moving-base ledgers in the present project.
