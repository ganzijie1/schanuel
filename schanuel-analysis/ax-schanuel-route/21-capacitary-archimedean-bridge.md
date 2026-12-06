# The measure-zero archimedean obstruction and a capacitary bridge

## 1. Why a number-field product formula cannot simply be generalized

Let

```text
K=Qbar(c_1,...,c_m,y_1,...,y_m)
```

have transcendence degree `r>0`, with its distinguished embedding into
`C`. An arithmetic model of `K` has positive relative dimension. For a
standard smooth semipositive polarization, its archimedean contribution is
an integral over the complex analytic space of the model, against a measure
of top degree.

The chosen complex point `(c,y)` has measure zero. Therefore an estimate

```text
log|Delta(c,y)| << 0
```

at that point alone contributes nothing to the integrated arithmetic degree.
This is fundamentally different from a number field, where every complex
embedding is a discrete place with positive weight.

### BARRIER POINT-MASS

Vertical Fitting divisibility on a positive-dimensional arithmetic model and
pointwise smallness at one transcendental complex embedding do not belong to
the same product formula. Consequently `ADELIC-FITTING` cannot be completed
by inserting the distinguished point into an ordinary number-field slope
inequality.

This recovers, in geometric language, the obstruction already noted in
`09-arithmetic-foliation-and-dilation.md`: specializing the finitely
generated field to a number field destroys the exact exponential identity,
while retaining the field keeps the distinguished complex embedding too
thin for a standard product formula.

## 2. What can replace a point mass

Pointwise smallness must be thickened into one of the following:

1. a uniform bound on a complex analytic neighborhood of positive capacity;
2. a high-order jet bound whose Cauchy estimates imply such a neighborhood
   bound;
3. a Green-function or transfinite-diameter estimate assigning a controlled
   capacitary weight to the germ.

These are the settings in which Bost's evaluation-map and slope methods use
formal germs, capacities, and archimedean operator norms. They are also the
geometric form of the conformal-radius gain in arithmetic holonomy proofs.

## 3. The transverse simple zero supplies an analytic germ

A minimal counterexample has been reduced to a transverse simple zero of a
square exponential-polynomial system. Let `W` be its algebraic Zariski locus.
The polynomials defining the Khovanskii system vanish identically on `W`,
because the point is generic in `W`. What is isolated is the intersection

```text
W(C) intersect {(x,y): y=exp(x)}.
```

Thus the analytic functions

```text
g_i(x,y)=y_i-exp(x_i)
```

cut out the distinguished point on `W(C)` locally. Transversality gives a
finite local intersection algebra and analytic control of this germ. It does
not make the `g_i` algebraic sections on `W`.

The role of Hermite interpolation is now precise: replace the analytic
functions `exp(x_i)` on a controlled polydisc by integral algebraic
approximants with high-order remainder. Restricting these approximants to
`W` should turn the isolated analytic intersection into an algebraic
evaluation complex whose sup norm is small on a neighborhood, not only at
the center.

## 4. Normalized finite-place gain

For a packet of size

```text
N=p^(nm),  R=p^(nr),
```

the Smith bound in `20-cartier-content-fitting.md` gives total vertical
order at least `N-R`. In a slope inequality this is normalized by rank, so
the finite-place gain per dimension is

```text
(1-R/N) log p
  = (1-p^(-n(m-r))) log p.
```

It approaches `log p`, not `N log p`. Any archimedean capacity, jet,
denominator, or horizontal-divisor cost must therefore be compared on this
same per-rank scale. Counting the unnormalized determinant gain as though it
were available for every entry would give a false proof.

## 5. TARGET CAPACITARY-FITTING

On one fixed arithmetic model of `W`, construct a sequence of integral
evaluation complexes with the following properties:

1. **Zero estimate.** After quotienting genuine algebraic subgroup
   collisions, the generic-fiber evaluation map is injective or has a
   specified nonzero determinant line.
2. **Finite gain.** Cartier--Gorenstein duality and the Frobenius rank defect
   give normalized finite height at most
   `-(1-p^(-n(m-r)))log p`.
3. **Analytic thickening.** Hermite approximants to the exponential graph
   give a sup-norm estimate on a polydisc in `W(C)` around the transverse
   point.
4. **Capacity ledger.** The negative analytic term exceeds the loss from the
   polydisc capacity, horizontal divisors, line-bundle slopes, and all
   denominator clearings.
5. **Strict slope contradiction.** Bost's slope inequality gives an upper
   bound strictly below the known slope of the source lattice.

The local ingredients behind clauses 1 and 2 are exact, but 23 and 24 show
that they do not yet occur in one determinant: a direct comparison pays the
full Smith gain. A rectangular auxiliary-section construction is therefore
a prerequisite to clause 2. Clause 3 is the remaining analytic construction,
and clause 4 is the critical constant test.

## 6. First tractable stratum

If every non-root-of-unity multiplicative coordinate is oriented so that

```text
|y_i|<1,
```

the divided-power confluent determinant has an explicit radial contraction.
For one coordinate,

```text
log|det H|
= A(A-1)B(B-1)log|y|/4
  + A^2 B(B-1)(B-2)log|y|/6
  + A^2 sum_(d=1)^(B-1)(B-d)log|1-y^d|.
```

The last sum is `O_y(A^2 B)`, while the cubic radial term is negative.
This gives an exact candidate archimedean gain off the unit circle. It must
still be compared with the toric line-bundle and capacity normalization;
the raw cubic term cannot be counted for free.

The all-unit-circle stratum remains separate and retains `MDIL-UNIT` from
`15-coordinatewise-dilation-packet.md`.

## 7. Current proof boundary

The route has moved from an undefined “product formula over a finitely
generated field” to a specific geometric requirement:

```text
Frobenius Fitting order
        + primitive Cartier duality
        + positive-capacity exponential approximation germ
        + strict Arakelov slope inequality.
```

The missing assertion is no longer local nonvanishing or finite-place
integrality. It is the construction of a positive-capacity analytic
thickening whose normalized cost stays below the exact Frobenius gain.
