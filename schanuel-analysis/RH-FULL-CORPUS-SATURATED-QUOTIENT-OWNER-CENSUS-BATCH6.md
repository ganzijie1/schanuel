# RH full-corpus semantic census, batch 6: saturated quotient owners

Date: 2026-11-26

## Scope

This batch reads six modules, totaling 5,111 lines:

```text
New/Spanning/RemainingTerms/LatticesOfCorank.lean                 828
New/Spanning/RemainingTerms/FrameParts.lean                       691
New/Spanning/RemainingTerms/FramesOverLattice.lean                608
New/Spanning/RemainingTerms/Gain.lean                             921
New/UpperBound/ElementaryDivisors/Edges.lean                      813
New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean  1250
```

Declaration-level coverage is now 44/803 modules and
22,133/477,124 lines.  Therefore `full_census=false`.  The batch extracts an
integral quotient methodology; it does not prove RH, Gate I, or Schanuel.

## 1. Do not split the quotient: saturate the image

`Edges.lean` defines `originFunctions` by

```text
psi belongs iff some sqrtPrime^m * psi lies in range(edgeRestriction).
```

Thus the object used downstream is the saturation of an integral image, not
an arbitrarily chosen rational complement.  The theorem
`exists_originFunctions_factorization_det_dvd` constructs integral matrices
`Q,d` with

```text
Q*d=edgeRestriction,
range(Q) contained in originFunctions,
det(d) controlled by explicit powers of sqrtPrime.
```

`mulVec_mulVec_eq_self_of_mem_originFunctions` supplies the corresponding
near-inverse identity on the saturated owner.  The quotient defect is thereby
recorded in one determinant rather than hidden in denominators of a splitting.

## 2. Orthogonal complements remain integral objects

`FrameParts.lean` defines `complementLattice` as the class lattice inside the
orthogonal complement of a rational subspace.  It proves rational integral
vectors lie in this lattice and gives the exact scaling law

```text
index(d*P in P)=genIndex(d)^corank.
```

The same module identifies Gram-lattice index with the square of the lattice
discriminant.  Consequently a complement may be used only together with its
integral lattice and index owner; a Euclidean orthogonal projection alone is
not the arithmetic quotient.

## 3. Saturation and finite-index loss are separated

`LatticesOfCorank.lean` places each lattice `L` inside a canonical
`saturatedLattice` of the same rational subspace and records the nonzero
finite index separately.  It then sums inverse powers of those indices.  The
method separates three quantities:

```text
rational subspace;
primitive/saturated lattice in that subspace;
finite index of the actual lattice in its saturation.
```

This is the correct data model for an integral relation quotient.  Replacing
the three by a rational basis matrix loses precisely the divisor later needed
by localization.

## 4. Common owners are intersections, not identifications

`Gain.lean` constructs `pairLattice`, the common integral lattice of two
terms in their common rational link.  The index of this intersection divides
a torsion index, and `pairDiscriminant_sq_le` bounds its discriminant by the
two level gauges and the local congruence gain.  Thus two realizations are
compared through an explicit common subowner with a paid index, rather than
by declaring their rational spans equal.

`FramesOverLattice.lean` uses the same principle when counting frames:
agreement modulo an explicitly scaled lattice plus the frame products gives
an actual unipotent move.  The generalized index of the modulus remains in
the bound.

## 5. Elementary divisors are controlled after saturation

`ElementaryDivisorTheorem.lean` factors the global operator through edge
functions.  `pairingMap` and `nearInverse` act on the saturated module, while
`exists_colengthDvd_range_pairingMap_mul_edgeRestriction` produces an
explicit colength divisor.  The final `elementary_divisors` theorem controls
the exceptional elementary divisors without choosing a nonintegral quotient
section.

The reusable pattern is

```text
integral map
 -> saturated image owner
 -> determinant/colength of saturation
 -> integral near inverse on the saturated owner
 -> elementary-divisor or height bound.
```

## 6. Transfer to Common--Roy

The minimal `q=2` frame no-go shows that an owner-preserving preconditioner
cannot whiten the original packet sufficiently.  This batch supplies a
different architecture:

```text
SaturatedRoyQuotientFrame:
  relation map Phi_Z over Z;
  saturated image Sat(im Phi_Z), without choosing a rational complement;
  explicit Q,d with Qd=Phi_Z and controlled det(d);
  lowering/window actions descending to the saturated owner;
  weighted near-isometry and HS moment on that owner;
  the saturation determinant charged to the same D_N defect ledger.
```

For stabilization, auxiliary typed directions must be added integrally and
then intersected/saturated with the original relation owner.  A metric-only
direct sum is insufficient.  The correct cost is the determinant or Smith
colength of the common saturated owner.

No `SaturatedRoyQuotientFrame` is proved in this batch.  It replaces the
refuted rational-complement approach by an owner-preserving target.  G1,
CRC-1, Gate I, and Schanuel remain open.

## Reproduction

```text
python computations/rh_full_corpus_saturated_quotient_owner_census_batch6.py
```
