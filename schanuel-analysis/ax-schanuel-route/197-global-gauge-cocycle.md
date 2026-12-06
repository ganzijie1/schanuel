# Global gauges preserve the hole incidence cocycle

## 1. A formal square lemma

Let a commutative or anticommutative square of free rank-one boundary
quotients have arrows `f,g,h,k`.  Transport its four vertices by invertible
maps `T_A,T_B,T_C,T_D`.  The transported arrows are

```text
f'=T_B f T_A^(-1),       g'=T_C g T_A^(-1),
h'=T_D h T_B^(-1),       k'=T_D k T_C^(-1).    (1.1)
```

### THEOREM 1.1 -- GAUGE COCYCLE IDENTITY

The transported square has the same incidence sign.  If its four
associated-graded arrows differ from the old arrows by units
`u_1,u_2,u_3,u_4`, ordered along the two paths, then

```text
u_1 u_2=u_3 u_4.                               (1.2)
```

### Proof

The two transported composites are `T_D(hf)T_A^(-1)` and
`T_D(kg)T_A^(-1)`.  Their old equality or minus equality is therefore
preserved.  Passing to the rank-one associated graded gives (1.2).  QED.

Common invertible output multiplication and invertible source basis change
are special cases of this lemma.

## 2. Application to the terminal gauges

The gauges between the algebraic A3 model and the Appell coefficient model
are global transports of the form (1.1):

1. note 129 uses the exact global hyperbola coordinate change;
2. note 143 changes both Cartier coordinates by formal automorphisms and
   rescales their fourth roots compatibly in the same A3 ring;
3. note 151 multiplies every output by the common unit
   `G=(E+1)^N(F+1)^N` and applies tensor Bernstein source changes;
4. the character projections and simultaneous bases of notes 144 and 194
   are functorial direct summands and basis changes.

These operations do not choose four unrelated edge normalizations.  They
transport the complete multiplication/Koszul diagram at once.

### THEOREM 2.1 -- ACTUAL HOLE COCYCLE

For every exceptional staircase hole, the four actual conormal units of
Corollary 2.2 in note 196 satisfy

```text
u_1 u_2=u_3 u_4.                               (2.1)
```

Therefore the actual filtered coefficient square has the model Koszul sign
and the residue allocation of Theorem 1.1 in note 196.

### Proof

Before the gauges, multiplication by `eta,a^P,b^Q` gives the oriented
Koszul square in the simultaneous monomial bases of note 194.  The listed
operations transport the whole square by invertible maps, so Theorem 1.1
applies.  The row restriction is legitimate because note 172 proves that
the omitted state returns after one shift; all four local vertices occur in
the two consecutive filtered quotients.  QED.

### COROLLARY 2.2 -- LOCAL HOLE PAIRING IS CLOSED

Reduction 3.1 of note 172 is complete: isolated staircase holes carry the
correct residue, monomial coefficient, and Koszul incidence sign.

## 3. Remaining global issue

Local square compatibility neither supplies a pivot for every missing-edge
source column nor proves that the one-edge image is a consecutive Jacobi
primary band.  The remaining targets are still

```text
MISSING-EDGE RECTANGLE SATURATION,
EDGE SPECTRAL-BAND IDENTIFICATION.              (3.1)
```

Thus finite lower-set unisolvence, rather than local A3 incidence, remains
on the critical path.
