# The `L=5` top self-reflection block is not lifted by the naive `ru` symbol

## Exact modular obstruction

The same checker used in Note 643 was run at (L=5,b=5), the top odd
boundary degree of the rectangle. The lower-chart candidate has

```text
constraints       6006
constraint_rank   2134
augmented_rank    2135
```

so adjoining the prescribed (P^{b+2}=P^7) symbol raises the rank by one.
The candidate is therefore not an exact centered-Stirling relation. The run
timed out while testing the second chart, after the lower-chart failure had
already been certified.

This is an exact obstruction over the stated finite field, not numerical
roundoff. It shows that
the interior formula validated for (b=1,3) at (L=5) cannot simply be extended
to the top block in that rectangle. It is not a universal top-block failure:
the same checker passes at (L,b)=(1,1) and (3,3).

## Geometric interpretation

For (b<L), multiplication by (ru) lands in an interior
(\operatorname{Sym}^{b+2}) block, and its quotient has the two extremal
classes of Note 641. At (L,b)=(5,5), the finite rectangle truncates the
target block at both ends simultaneously. The reflected endpoint and the cone
vertex correction meet in the same filtration degree. The naive lower-tail
symbol misses an endpoint correction, so strict filtered lifting fails before
the pointed arithmetic anchor is even considered. The passing cases L=1 and
L=3 show that this endpoint interaction depends on the block size.

Thus the global symbol-comparison target must split into:

1. interior blocks (b<L), where the `ru` leading map is the correct model;
2. the self-reflection block (b=L), where a modified endpoint symbol must be
   computed after the vertex Koszul quotient.

## Consequence for the proof plan

Note 643 remains valid for (L=5,b=1,3). This note removes the overstrong
all-degree claim and strengthens the next target: derive the endpoint
correction from the Gorenstein/Koszul self-duality, then re-run the Casimir
Ferrers determinant on the corrected top block.

## Status

`EVIDENCE/BARRIER`: the naive top-block `ru` lift fails modulo 1000003 at
L=5. A characteristic-zero failure still requires either a second-prime
certificate or a rational obstruction.

`TARGET`: classify the endpoint resonance in L and construct the corrected
symbol and its characteristic-zero filtered lift.
