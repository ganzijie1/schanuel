# T2 controlled integer-shear selector audit

## Candidate family

Let `e_0,...,e_7` be the canonical basis in the 8-dimensional central-defect
kernel coordinates.  Define the controlled one-shear alphabet `A1` to contain

```text
span(e_i,e_j),
span(e_i + s e_k,e_j),  s in {-1,+1},  i,j,k distinct.
```

Planes are identified by their primitive signed Plucker vector.  After removing
duplicates, `A1` contains exactly 364 planes: 28 coordinate planes and 336
genuine one-shear planes.  Each plane is primitive before propagation and is
obtained by an elementary unimodular integer shear.  Generator coefficient
height is 1 and support is at most two plus one.

This is a finite, deterministic selector alphabet.  It is substantially larger
than the earlier 28 coordinate pairs while remaining exhaustible with exact
arithmetic.

## Exact finite-alphabet obstruction at B=14

After the complete central defect and the actual even recovery, none of the 364
planes gives a primitive joint target with `p_14^prim`.  The exact joint
maximal-minor-gcd histogram is

```text
4:1, 5:8, 10:7, 14:1, 16:7, 20:134, 35:3, 40:24, 60:3,
70:3, 80:58, 112:1, 140:69, 160:6, 240:2, 280:5, 560:32.
```

The counts sum to 364 and every gcd exceeds 1.  Therefore no selection rule,
residue-class rule included, whose output is restricted to `A1` can work for
all `B`.  This exact B=14 counterexample is sufficient; no infinite failure
family is needed.

Adding only a coefficient `+/-2` to a single shear does not repair the sampled
even points B=14,16,18,20.  Likewise, all 1092 primitive planes whose two
generators each have exactly two `+/-1` entries fail at B=14.  These latter
statements are finite exploratory computations and are not used to broaden the
formal `A1` theorem.

## Positive single-point constructions

At B=12, `A1` has exactly one successful plane:

```text
span(e_1 + e_6,e_5).
```

It has joint Smith factors `(1,1)`, normalized sheared-source denominator 1,
and positive-definite actual weighted Gram.  The checker verifies the complete
propagation identity, not merely a pre-defect surrogate.

The B=14 failure is not a full-kernel obstruction.  The dense height-1 pair

```text
u = (-1,-1, 1, 1, 1,-1, 1,-1),
v = (-1, 1, 1, 0, 1,-1,-1,-1)
```

has primitive Plucker content, generator coefficient height 1, Plucker height
2, joint Smith factors `(1,1)`, normalized sheared-source denominator 1, and a
positive-definite actual weighted Gram after complete propagation and recovery.
Thus the B=14 obstruction concerns sparsity and the finite alphabet, not the
entire Grassmannian of the kernel.

## Hermite/Bezout continuation rule

A controlled extension is to enumerate primitive 2-row integer matrices in a
fixed Hermite-normal-form order: first generator height, then total support,
then lexicographic order.  For each plane, primitive-normalize its propagated
second direction and apply the maximal-minor Bezout test against `p_B^prim`.
This is a deterministic per-B algorithm, and the displayed B=14 dense witness
shows that it terminates there at generator height 1 once dense support is
allowed.

What is missing is a symbolic bound, uniform in B, on the required height or
support.  Plucker decomposability couples the Bezout coefficients through the
quadratic Plucker relations; prime-by-prime avoidance in the 28-dimensional
linear exterior space does not automatically lift to a decomposable plane.
Therefore this enumeration is not yet an all-B theorem.

## Discovery scan, not a theorem

The exact number of successful `A1` planes in the finite scan B=5,...,20 was

```text
B:     5   6   7   8   9  10  11  12  13  14  15  16  17  18  19  20
good: 354  53 341  28 341  12 243   1 353   0 267   0 364   0 263   0
```

This table is pattern-discovery evidence only.  It proves neither periodicity
nor a residue-class formula.  In particular, the alternating abundance and
failure cannot be promoted to a quasipolynomial Smith theorem without symbolic
control of primitive contents.

## Machine-readable status

```text
CONTROLLED_SHEAR_ALPHABET_SIZE: 364
CONTROLLED_SHEAR_GENERATOR_HEIGHT: 1
B14_CONTROLLED_SHEAR_PRIMITIVE_COUNT: 0
CONTROLLED_SHEAR_ALLB_SELECTOR: REFUTED
B12_UNIQUE_CONTROLLED_SHEAR: span(e1+e6,e5)
B12_UNIQUE_CONTROLLED_SHEAR_SMITH: (1,1)
B12_UNIQUE_CONTROLLED_SHEAR_SOURCE_DENOMINATOR: 1
B12_UNIQUE_CONTROLLED_SHEAR_WEIGHTED_GRAM: POSITIVE_DEFINITE
B14_DENSE_HEIGHT1_SMITH: (1,1)
B14_DENSE_HEIGHT1_SOURCE_DENOMINATOR: 1
B14_DENSE_HEIGHT1_WEIGHTED_GRAM: POSITIVE_DEFINITE
B14_FULL_KERNEL_OBSTRUCTION: FALSE
HERMITE_BEZOUT_ALLB_TERMINATION: NOT_PROVED
SYMBOLIC_ALLB_SELECTOR: NOT_PROVED
SCHANUEL_PROVED: FALSE
```

Reproduce the theorem-bearing checks with:

```powershell
python computations/check_t2_controlled_integer_shear_selector.py
```
