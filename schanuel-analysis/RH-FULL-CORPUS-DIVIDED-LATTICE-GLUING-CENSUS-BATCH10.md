# RH full-corpus semantic census, batch 10: divided-lattice gluing

Date: 2026-11-26

## Scope

This batch reads four modules in `src/New/OneLift/ComparisonOperator`, totaling
2,941 physical UTF-8/LF lines:

```text
GluedLattices.lean       855
GluingMaps.lean         1092
ExchangeData.lean        821
DeterminantProducts.lean 173
```

Declaration-level coverage is now `68/803` modules and
`38,521/477,124` lines.  Therefore `full_census=false`.  This batch extracts
an explicit finite-index owner-change mechanism; it does not prove RH,
Gate I, or Schanuel.

## 1. Owner change is a divided lattice, not an identification

`GluedLattices.lean` works modulo the square of the chosen modulus.  A
`DividedLattice` retains an adelic lattice point together with the reduction
of its scaled inverse.  A `DividedSplitting` records the block decomposition,
the distinguished embedded rows and the finite congruence data.

For every residue matrix `s`, `exists_isGlued` constructs an actual divided
lattice.  The proof:

```text
lift s integrally;
take a Hermite form D of s stacked over the uniformizer;
build an explicit block glueMatrix;
construct C with C*glueMatrix=uniformizer*I;
realize the reduced inverse by an adelic lattice point.
```

Thus the finite-index loss is carried by a based matrix identity, not hidden
in a rational complement.

## 2. The congruence-group orbit is exact and unique

The congruence group consists of invertible matrices equal to one modulo the
uniformizer.  Since its error matrix squares to zero modulo the squared
modulus, `1-Y` is explicitly invertible.  The `IsGlued` structure proves that
each admissible datum has exactly one congruence-group translate in block
normal form.

Consequently `IsGlued.indicator_eq_sum` is an exact identity:

```text
indicator(original lattice congruence)
 = sum over the congruence group of indicators(product block congruence).
```

This is the local owner-change counterpart of the same-owner identities in
batches 7--9.

## 3. Gluing maps and nonvanishing

`GluingMaps.lean` turns the lattice identity into linear maps on forms.  The
map `periodLift` is the adjoint of gluing composed with the good theta lift,
at the trivial twist.  The seesaw identity is

```text
twistFactor(theta) * glue(theta)^* * goodLift(theta)
 = periodLift,
```

where the right side is independent of the twist.

`periodLift_injective` is proved by testing each choice component and using
the spanning theorem for the product kernels.  Only then does
`twistFactor_ne_zero` follow: if the factor vanished, the injective nonzero
period map would vanish.  This is another reusable nonvanishing pattern:

```text
exact twisted comparison identity
 + twist-independent injective target map
 => comparison scalar is nonzero.
```

The proof consumes product spanning, nonzero glue factors, good forms and the
full theta-kernel setup.  It is not a formal consequence of Smith data.

## 4. Exchange data and determinant products are typed inputs

`ExchangeData.lean` constructs the specific carrier, choices, characters,
weights and invariant Fock polynomials used by the three exchanges.
`DeterminantProducts.lean` proves how stacked determinant polynomials and
first-column coordinates transform under two-sided substitutions.  These
modules supply covariance for the concrete gluing application; they do not
turn an arbitrary finite-index lattice map into an exchange datum.

## 5. Transfer to Common--Roy

The five-coordinate corner changes four rational owner directions and has
owner-loss Smith factors `(1,1,2,2)`.  Batch 10 suggests a
`RoyDividedLatticeGluing` rather than relabelling the old owner:

```text
realize the two 2-primary factors over Z/4Z;
choose a based block splitting for retained and changed owner directions;
construct an integral glueMatrix and C with C*glueMatrix=2*I on the defect;
prove a unique congruence-orbit normal form;
rewrite the changed endpoint as a finite sum of product endpoints;
construct a twist-independent injective period map;
deduce the local comparison scalar is nonzero;
charge the two factors 2 exactly once in the Smith ledger.
```

The existing finite corner supplies the Smith input and primitive first edge,
but no such mod-four gluing matrix, product-endpoint identity or period map is
currently constructed.  Therefore this is a sharper target, not a completed
Roy transfer.

## 6. Supplier boundary

```text
RH DIVIDED LATTICE FOR EVERY RESIDUE DATUM              CLOSED
RH UNIQUE CONGRUENCE-ORBIT INDICATOR IDENTITY           CLOSED
RH INJECTIVE TWIST-INDEPENDENT PERIOD MAP               CLOSED
RH NONZERO TWIST COMPARISON FACTOR                      CLOSED
COMMONROY OWNER-LOSS SMITH (1,1,2,2)                    CLOSED FINITELY
COMMONROY MOD-FOUR DIVIDED-LATTICE GLUING               OPEN
COMMONROY PRODUCT-ENDPOINT/PERIOD IDENTITY              OPEN
COMMONROY NONZERO MATCHED-SQUARE SCALAR                  OPEN
G1 / CRC-1 / GATE I / SCHANUEL                           OPEN
```

## Reproduction

```text
python computations/rh_full_corpus_divided_lattice_gluing_census_batch10.py
```

