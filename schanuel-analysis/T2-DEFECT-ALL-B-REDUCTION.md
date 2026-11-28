# T2 central-defect all-B reduction

Date: 2026-11-26

## 1. Exact finite reduction

This note does not extrapolate the `B=5,6` exterior computations.  It
replaces the terminal `4 x 210` rank problem by three small row-space ranks,
uniformly for every admissible `B` for which the displayed local frames are
defined.

Let `K_B` be the two compatibility covectors, and split the four target rows
of the completed defect/recovery coordinate map into

```text
A_B = the two C_1 rows,       C_B = the two C_3 rows.             (1.1)
```

Write, in the quotient of the dual ten-space by `span K_B`,

```text
a=dim Abar_B,  b=dim Cbar_B,  c=dim(Abar_B intersect Cbar_B).     (1.2)
```

Then the terminal map has exact rank

```text
rank D_B|_(C_1 wedge C_3) = ab-c(c+1)/2.                          (1.3)
```

Indeed its dual sends `abar tensor cbar` to `abar wedge cbar`.
After decomposing the two row spaces into their intersection and disjoint
complements, the image has dimensions
`binomial(c,2)`, `c(b-c)`, `(a-c)c`, and `(a-c)(b-c)`, whose sum is (1.3).

Since both target blocks have two rows, terminal full rank four is equivalent
to the finite all-`B` test

```text
rank[K_B;A_B]=4,
rank[K_B;C_B]=4,
rank[K_B;A_B;C_B]=6.                                                (1.4)
```

Thus terminal activation needs two `4 x 10` ranks and one `6 x 10` rank,
not a `45 x 210` exterior matrix.  Formulae (1.3)-(1.4) are an all-parameter
reduction theorem, not an all-parameter nonvanishing theorem.

## 2. Pivot charts and the present boundary

Exact evaluation for `5 <= B <= 16` gives ranks `(4,4,6)` throughout.  In
that finite window the first lexicographic charts are stable by parity:

```text
odd:  (0,1,6,7), (0,1,8,9), (0,1,6,7,8,9), signs (-,-,-);
even: (0,1,2,6), (0,1,2,8), (0,1,2,6,7,8), signs (-,+,+).          (2.1)
```

This is recorded only as a finite exact observation.  It is not promoted to
an all-`B` chart, sign, or orientation law.  A proof would require factoring
one nonzero minor for each stack in (1.4), or a genuine shift/Ore recurrence
with controlled singular set.

The even half is now closed.  For `B=2j`, `j>=3`, a sparse two-stage bordered
determinant gives exact factorizations of all three even minors, with signs
`(-,+,+)`.  Positivity after `j=t+3` proves that they never vanish.  Thus
every even recovered terminal map has rank four.  See
`T2-DEFECT-EVEN-BORDERED-MINORS.md`.  Together with the odd bordered/Ore
theorem, this proves terminal rank four for every `B>=5` in both parities.
It does not prove full defect-image matching or endpoint metric control.

The attempted direct construction over `Q(j)`, with `B=2j-1` and `B=2j`,
provides a computational failure certificate for the naive route.  Before
the moving frame is inserted, the two completed symbolic solves already
contain respectively about `89,003` and `94,401` SymPy operation nodes.  A
full symbolic `10 x 10` coordinate transfer exceeded 120 seconds; even the
targeted four terminal rows exceeded 300 seconds.  Both computations were
stopped.  This is not a mathematical no-go, but it rules out that unstructured
symbolic construction as the current low-memory proof method.

## 3. Three denominator notions

They must not be conflated.

1. **Fixed-frame denominator.**  The least scalar clearing the entries in
   the chosen rational section, constant flag and lexicographic coordinates.
   It changes under rational frame changes and is what the checker reports.
2. **Minimal lattice denominator/index.**  This requires specified integral
   source and target lattices, primitive saturation and Smith/Hermite
   optimization.  Fixed-frame clearing does not compute it.
3. **BIR index.**  This is a consumer-side local index after matching the
   defect object to the endpoint/Birkhoff integral structure.  It cannot be
   inferred from either coordinate denominator without that comparison.

Consequently the `2`-primary content seen at `B=6` remains a coordinate
fact until an integral optimization is performed.

## 4. Gate consequence

The terminal part of central matching is now a finite all-`B` rank problem
with explicit parity charts suggested by exact samples.  No all-`B`
nonvanishing, minimum lattice denominator, BIR index, full 28-dimensional
image matching, or seven-layer transfer recurrence has been proved.  Gates
E and H remain open.

## 5. Checker

Run

```text
python computations/t2_defect_all_b_reduction.py
```

It checks (1.4) on every exact sample, verifies (1.3) directly against the
`4 x 210` determinant definition at the representative `B=5,6`, and
explicitly reports that all-`B` chart stability and all-`B` nonvanishing are
not claimed.
