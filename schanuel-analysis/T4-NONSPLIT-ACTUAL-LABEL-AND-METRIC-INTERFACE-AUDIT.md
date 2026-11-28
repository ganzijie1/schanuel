# T4 non-split actual-label and metric interface audit

Date: 2026-11-27

## 1. Verdict

The rank-one non-split returned-conormal pair is not already present among the
actual relation/four-face labels. It is a new elementary source/target pair.
Adding it is legitimate in the ordinary based-chain and determinant category,
where it has torsion one and fixes the constant owner. It is not automatically
legitimate in the ambient-relative augmented category used by the current
same-endpoint claims, because its collapse acts nontrivially on the old
ambient jet lattice.

In the finite model, if `i:B->B+Z` is the literal old-target inclusion and
`pi:B+Z->B` is the collapse comparison, then

```text
pi i = I except that its first row is h,
rank(pi i-I)=1.                                      (1.1)
```

Thus the construction does exactly what it was designed to do: it transports
the old lowest-jet augmentation to the desired Roy row. But (1.1) also proves
that it is not a stabilization relative to the fixed ambient inclusion. This
is why it does not contradict the existing same-endpoint graph no-go theorem.

```text
EXISTING_ACTUAL_LABEL SUPPLIER                         ABSENT
ABSOLUTE_BASED ELEMENTARY EXPANSION                    VALID
AMBIENT-RELATIVE ELEMENTARY EXPANSION                  INVALID
OWNER AND UNMETRIZED DETERMINANT                       PRESERVED
STANDARD EUCLIDEAN METRIC                              NOT PRESERVED
EXACT TRANSPORTED METRIC                               AVAILABLE
ACTUAL T2 WEIGHTED SAME-OBJECT METRIC                  OPEN
SCHANUEL_PROVED                                        FALSE
```

## 2. No existing actual source or target label

At the actual finite endpoint the constant production row on the six conormal
roles has coefficients

```text
(3,-9,0,0,-3,9),
```

and the complete constant row has gcd three. Hence every integral combination
of existing actual source columns has constant coordinate divisible by three.

The required non-split stabilizing source column is

```text
X=(1,-3,3,-7,0,7)^T
```

on the relation-Hasse target. Its constant coordinate is one. Therefore it is
not an integral combination of the existing source labels. Dividing an actual
combination by three would be the known controlled isogeny, not an integral
label identification.

On the target side, the actual returned conormal roles contain normal
coefficients and signed four-face copies, but no degree-zero target coordinate
with a unit identity arrow from a relation multiplier. The full split
four-face dual system has already been solved over `Q` and has no hidden
positive-row correction. The adjacent `R` block is a Spencer window return on
source labels, not the missing target coordinate.

Consequently neither half of the new pair can be relabelled as an existing
actual cell. It must be added as an elementary expansion or supplied by a new
non-split endpoint construction.

## 3. Exact relative defect

Let `U` be the explicit target operation which reduces the non-split matrix to
`diag(J,1)`, and let `p` project away the contractible target. Direct
calculation gives

```text
p U i =
[1  2 -3  0 -2  2]
[0  1  0  0  0  0]
[0  0  1  0  0  0]
[0  0  0  1  0  0]
[0  0  0  0  1  0]
[0  0  0  0  0  1].                                  (3.1)
```

It fixes the constant vector `E`, but it is not the identity. If `lambda` is
the old lowest-jet row, then

```text
lambda p U i=h.                                       (3.2)
```

The general same-endpoint no-go says that a homology-preserving extension
whose collapse satisfies `pi i=id` can carry a row restricting to `h` only if
`hJ=0`. Here `hJ!=0`; equation (3.1) is the unique escape. The construction
changes the ambient marking while preserving the unmarked based complex.

This distinction is categorical, not semantic:

- in the absolute based homotopy category, the expansion and collapse are
  inverse and preserve the determinant line;
- in the category of complexes under the fixed ambient jet lattice, they are
  not inverse relative to that lattice;
- in the category augmented by the old evaluation row, the augmentation has
  been transported from `lambda` to `h`, not held fixed.

## 4. Determinant consumer

The source and target transformations are unimodular, the new Smith factor is
one, and the target operation fixes `E` exactly. Therefore the unmetrized
determinant line, finite Smith content, and constant owner are unchanged.
This justifies the elementary expansion for any theorem formulated only in
the absolute based determinant category.

It does not justify keeping the coordinate Euclidean metric unchanged. For
the target operation `U`,

```text
G_pull=U^T U != I,             det(G_pull)=1.         (4.1)
```

There are nonzero cross terms. Unimodularity preserves total lattice volume,
not lengths, quotient norms, or a selected Gram minor.

If an old positive metric `G` is supplied, one can define the exact transported
metric

```text
G_ext=U^T diag(G,1) U.                                (4.2)
```

Then the collapse is an isometry by definition and
`det(G_ext)=det(G)`. This is a legitimate metrized stabilization, but it gives
a new cross-term metric in the literal extended coordinates. The current T2
weighted/Birkhoff metric has not been identified with (4.2), and the existing
same-object Gram problem remains open.

Using standard orthogonal weight one on the new pair instead of (4.2) is an
additional comparison theorem. A subcritical operator norm for `U` is not by
itself enough if its logarithm is multiplied by a growing exterior rank.

## 5. Exact proof-category interface

The non-split construction can enter a proof only through one of two explicit
interfaces.

### Absolute stabilized route

Enlarge the theorem's endpoint category by owner-preserving elementary
expansions, transport the evaluation and metric as in (3.2) and (4.2), and
prove that the arithmetic determinant/Smith lower bound and Roy analytic
upper bound are both invariant under this transport. The finite algebra and
height ledgers for one cocycle are closed. The missing assertion is that the
actual T2 weighted consumer is the transported consumer, or an exact bounded
comparison to it.

### Relative actual-label route

Keep the old ambient inclusion and metric fixed. Then (3.1) is forbidden and
the existing no-go applies: `hJ` must vanish. A solution requires a genuinely
new endpoint with extra conormal homology, such as the first infinitesimal
thickening, plus a new Smith and weighted-Gram return theorem. No present
actual returned role supplies it.

The two routes must not be blended. Calling the absolute expansion an
“existing actual label” would hide the ambient shear; calling the relative
route a harmless stabilization would contradict `hJ!=0`.

## 6. Final supplier contract

The minimal remaining interface is

```text
RoyAdaptedMetrizedElementaryStabilization:
  1. permit the rank-one pair with incidences C and X in the endpoint
     category, while recording pUi rather than claiming pUi=id;
  2. transport the normalized evaluation to epsilon=(h,d);
  3. transport the actual weighted consumer by U, or emit an exact
     same-object comparison with subcritical total determinant cost;
  4. prove the raw Roy-small columns retain their literal ambient labels in
     the enlarged endpoint and that the added column is never charged as a
     Roy-small input;
  5. preserve the a=3 controlled-isogeny owner without paying its factor a
     second time.
```

Items 1--2 and the single-cocycle coefficient heights are proved by the
non-split audits. Items 3--5 are not current suppliers.

## 7. Exact checker

Run

```powershell
python computations/check_t4_nonsplit_actual_label_interface.py
```

It verifies the rank-one ambient-relative defect, exact conversion of the
lowest-jet row to `h`, the actual constant-row divisibility obstruction,
owner fixing, determinant preservation, and failure of Euclidean isometry.
