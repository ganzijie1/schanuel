# Screening the OpenAI mathematics corpus

## 1. Method

This is a catalogue-level screen of the titles and abstracts in the checked
OpenAI mathematics release, followed by source inspection of the directly
relevant papers. Keyword matches were not treated as mathematical relevance:
for example, the release's Mahler-conjecture family concerns convex-body
volume products, not Mahler's method in transcendence theory.

The routing question at the time of the screen was whether a paper
contributed to one of three gates:

1. `QKE`: coefficient- and predimension-preserving Khovanskii extraction;
2. `IPS`: arithmetic specialization at an isolated exponential fibre;
3. `AMF`: global monodromy or exceptional-locus control.

`QKE` has since been proved as `QKC` in
`08-khovanskii-compression.md`. References to `QKE` below record the
original screening classification; `IPS` and `AMF` remain open.

## 2. Directly relevant

### Family 017: irrationality exponent of pi

Relevance: high for `IPS`.

It supplies a complete model of an arithmetic determinant argument at a
special exponential fibre. Its transferable components are separated-weight
jet interpolation, exact denominator clearing, collision savings, and a
strict order of parameter choices. Its nontransferable component is the
special arithmetic anchor `exp(2*pi*i*j)=1`.

Action: imported into `03-openai-pi-and-log-products.md`.

### Family 016: abelian Zilber-Pink

Relevance: medium for the exceptional-intersection geometry, low for the
isolated numerical fibre.

The inspected main paper proves maximal-atypical finiteness for subvarieties
of abelian varieties over `Qbar`. Its proof combines:

- Ax's analytic subgroup theorem and finiteness of geodesic-optimal
  directions;
- separation into bounded and successively unbounded Neron-Tate height
  scales;
- Vojta-Remond inequalities at unbounded scales;
- equidistribution and arithmetic positivity at the bounded scale;
- weighted local indices and a product theorem.

This is genuine unlikely-intersection technology, but its arithmetic input
uses algebraic points, Galois degrees, canonical heights, and torsion cosets.
A minimal Schanuel counterexample is generally transcendental and lies on a
nonalgebraic exponential graph. Therefore the theorem cannot be applied
directly.

Possible transfer: the split between tangent positivity and bounded-scale
arithmetic positivity is a useful design for `IPS`. In our setting,
Ax-Schanuel already supplies the tangent-positive part; an analogue of their
bounded-scale positivity is exactly what remains missing.

## 3. Methodologically adjacent

### Family 039: Nagata and maximal Seshadri constants

Relevance: low-to-medium for `QKE`.

Asymptotic jet generation and positivity on blowups are close to the geometric
engine used in the pi interpolation theorem. They may help formulate a
coefficient-preserving jet extraction, but very-general-point positivity has
no arithmetic special-value conclusion by itself.

### Family 027: integral density on character varieties

Relevance: low for `AMF`.

It concerns arithmetic points and prescribed boundary monodromy on algebraic
character varieties. The setting may suggest how to encode global monodromy,
but it supplies no theorem for inverse branches of general
exponential-polynomial maps.

### Family 009: function-field reconstruction

Relevance: low for `QKE`.

Its derivation and Milnor-K reconstruction techniques concern function fields
over algebraically closed constants. They do not preserve the numerical
coefficient field required at an isolated complex exponential point.

## 4. Important external follow-ups

Two post-release directions are more directly useful than most of the corpus.

1. The sharp interpolation-determinant method has been adapted to linear
   forms in logarithms of rational numbers. This confirms that the pi
   architecture can move from a period fibre to algebraic values of the
   exponential map.
2. Calegari-Dimitrov-Tang's arithmetic-holonomy work proves irrationality of
   certain products `log(1+1/m)log(1+1/n)` and explicitly identifies
   `log(2)log(3)` as still open.

These two directions meet at the correct boundary: exact algebraic
exponential values are available, but products require more than Baker's
linear-form theory.

## 5. Negative findings

No screened paper supplies any of the following as a stated theorem:

- arithmetic specialization for an arbitrary isolated exponential-polynomial
  zero;
- a way to replace closed exponential-term coefficients by numerical
  `Qbar` coefficients while preserving negative predimension;
- a Zilber-Pink theorem for the intersection of a `Qbar` variety with the
  analytic graph of exponentiation at zero-dimensional components;
- height or Galois-orbit bounds for arbitrary points of `ecl(emptyset)`.

Thus the corpus changes the available toolkit but does not close the
Schanuel gap.

## 6. Next extraction tasks

The source-level reading order is now:

1. verify the denominator and capacity inequalities in the arithmetic
   holonomy proof for products of two logarithms;
2. recompute them for the rational parameter pair `1,1/2`;
3. compare its arithmetic lower bound with the pi paper's collision lower
   bound;
4. abstract the shared structure into a proposed bounded-scale positivity
   theorem for isolated exponential fibres;
5. test that theorem against the acceptance checklist in
   `02-isolated-point-bridge.md`.
