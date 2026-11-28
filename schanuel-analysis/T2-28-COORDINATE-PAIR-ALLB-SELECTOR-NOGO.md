# T2: the 28-coordinate-pair all-B selector is false

## Scope

This note audits one finite candidate family inside the complete central-defect
construction.  For each `B`, `missing_coordinate_constraints(B)` has a
10-dimensional ambient space and a 2-dimensional constraint image, hence its
canonical nullspace matrix has 8 columns.  The tested family consists of the
`binom(8,2)=28` wedges of pairs of those columns, after the complete central
defect and, for even `B`, the actual recovery map.

These 28 coordinate two-planes are not all two-planes in the 8-dimensional
kernel.  Consequently, a failure of all 28 is a theorem about this particular
finite selector alphabet, not a theorem about every possible second direction.

## Exact B=10 counterexample to the finite selector theorem

At `B=10`, exhaustive exact arithmetic gives the following joint maximal-minor
gcds for `[p_10^prim,q_ij^prim]`:

```text
(0,1) 15  (0,2) 15  (0,3) 15  (0,4)  5  (0,5) 15  (0,6) 15  (0,7) 18
(1,2) 15  (1,3) 15  (1,4) 15  (1,5)  5  (1,6)  3  (1,7) 15
(2,3)  9  (2,4)  3  (2,5) 15  (2,6) 15  (2,7)  5
(3,4)  3  (3,5) 15  (3,6)  5  (3,7) 15
(4,5) 15  (4,6) 45  (4,7) 15
(5,6) 15  (5,7) 15  (6,7) 15
```

Every gcd is greater than 1.  Therefore no rule, residue-class rule included,
whose values are restricted to these 28 coordinate pairs can select a primitive
joint lattice for every `B >= 5`.  This is a one-value exact counterexample; it
does not require an infinite failure family.

## The full kernel does not fail at B=10

Let `e_i` denote the canonical basis of the 8-dimensional nullspace-coordinate
space, with zero-based indices.  The non-coordinate decomposable plane

```text
u = e_3 - e_4,   v = e_2
```

gives joint Smith factors `(1,1)` after the same complete defect and even
recovery.  Its normalized sheared source has denominator 1, and its actual
weighted Gram matrix is positive definite.  Thus B=10 diagnoses insufficient
breadth of the 28-element candidate alphabet, not an intrinsic obstruction in
the full kernel or Grassmannian.

## Even recovery at B=24

At `B=24`, the ordinary coordinate pair `(1,5)` gives joint Smith factors
`(1,1)`.  Its normalized sheared source denominator is `22537`, and its actual
weighted Gram matrix is positive definite.  Hence the failures seen at several
smaller even values cannot be promoted to a permanent-even no-go.

## What is and is not proved

THEOREM:

- At `B=10`, exactly 0 of the 28 canonical coordinate pairs is primitive after
  complete defect propagation and recovery.
- Therefore an all-`B` selector restricted to the current 28 pairs is impossible.
- A non-coordinate primitive two-plane exists in the full B=10 kernel.
- The coordinate pair `(1,5)` is primitive at B=24.

SAMPLE / OPEN:

- Other scanned `B` values are discovery data only and are not used in the theorem.
- No residue-class selector over a larger alphabet has been proved or refuted.
- No infinite family of failures has been proved.
- No quasipolynomial formula for the primitive-normalized Smith index, source
  denominator, or weighted Gram has been proved.  Primitive normalization
  introduces parameter-dependent contents, so rational dependence before
  normalization does not by itself imply quasipolynomial Smith data.
- This lattice audit does not prove Schanuel's conjecture.

## Machine-readable status

```text
B10_KERNEL_DIMENSION: 8
B10_COORDINATE_PAIR_COUNT: 28
B10_COORDINATE_PAIR_PRIMITIVE_COUNT: 0
B10_COORDINATE_PAIR_GCD_SPECTRUM: {3,5,9,15,18,45}
CURRENT_28_PAIR_ALLB_SELECTOR: REFUTED
B10_FULL_KERNEL_PRIMITIVE_DIRECTION: CONSTRUCTED
B10_GENERAL_DIRECTION_SMITH: (1,1)
B10_GENERAL_DIRECTION_SOURCE_DENOMINATOR: 1
B10_GENERAL_DIRECTION_WEIGHTED_GRAM: POSITIVE_DEFINITE
B24_COORDINATE_PAIR_1_5_SMITH: (1,1)
B24_COORDINATE_PAIR_1_5_SOURCE_DENOMINATOR: 22537
B24_COORDINATE_PAIR_1_5_WEIGHTED_GRAM: POSITIVE_DEFINITE
PERMANENT_EVEN_NO_GO: FALSE
INFINITE_FAILURE_FAMILY: NOT_PROVED
QUASIPOLYNOMIAL_SMITH_PATTERN: NOT_PROVED
SCHANUEL_PROVED: FALSE
```

Reproduce with:

```powershell
python computations/check_t2_28_coordinate_pair_allb_selector_nogo.py
```
