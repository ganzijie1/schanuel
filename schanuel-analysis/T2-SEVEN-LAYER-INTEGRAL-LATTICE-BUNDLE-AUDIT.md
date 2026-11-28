# T2 seven-layer integral lattice-bundle audit

Date: 2026-11-26

## 1. Verdict

The local primitive terminal lattice extends to an exact 45-dimensional
integral **lattice bundle** through all seven fixed-sector layers of the
regular shared-mode colour step.  In transported bases the colour step is
the identity, its Gram pullback is exact, and every basis and Gram height is
polynomial in the local parameters.

This is not one fixed lattice invariant under every colour step.  Such a
fixed lattice is arithmetically impossible for the displayed colour family.
The subsequent theorem `T2-DEFECT-ALL-B-RANK28-ATTACHMENT.md` attaches the
complete 28-dimensional central defect image for every `B` with polynomial
local lattice height.  What remains open is its all-`B` incidence with each
of the seven layers, the changing-mode bulk product, and the T4 endpoint.
Thus it strengthens the global integral interface without closing the
determinant-tower energy gate.

## 2. The full seven-layer lattice

Let `E_Z=Z^10` in the constant

```text
Q direct-sum W direct-sum C_2 direct-sum C_1 direct-sum C_3
```

flag coordinates, two coordinates in each block.  Give

```text
Lambda_45 = wedge^2 E_Z
```

the lexicographic exterior basis.  The sector partition in
`T2-FIXED-F-JOINT-EXTENSION-AUDIT.md` is then an integral direct-sum
filtration.  Its successive ranks are exactly

```text
4, 9, 9, 13, 5, 4, 1,                              (2.1)
```

and sum to 45.  No saturation or denominator is needed to define this
seven-layer coordinate lattice.  The substantive issue is transporting it
through the actual rational steps.

For a fixed positive mode `m`, put

```text
S_m = D_m,row A(1,1)_upper D_m,column,
w   = (0,1,2,3,-1,0,1,2,3,2),
F_(j,m) = S_m diag(j^w),
Lambda_(j,m) = F_(j,m) Z^10,
Lambda45_(j,m) = wedge^2 Lambda_(j,m).               (2.2)
```

Here `A(1,1)_upper` and the mode diagonal factors are the exact matrices in
`computations/t2_local_graph_gauge.py`.  The already-certified shared-mode
colour transition is

```text
C_(j,m)=S_m diag(((j+1)/j)^w) S_m^(-1)
       =F_(j+1,m) F_(j,m)^(-1).                      (2.3)
```

Consequently

```text
C_(j,m) Lambda_(j,m)=Lambda_(j+1,m),
wedge^2 C_(j,m) Lambda45_(j,m)=Lambda45_(j+1,m),     (2.4)
```

and the based matrices in (2.4) are identities.  This is an exact integral
transport statement on all 45 coordinates, not merely on the terminal four.
Transporting the seven coordinate layers by `wedge^2 F_(j,m)` gives a based
seven-layer lattice filtration at every fibre.  It is a moving filtration;
it must not be called a fixed-sector invariant filtration in physical
coordinates.

## 3. Positive Gram and polynomial height

Declare the based lattice `Lambda_(j,m)` orthonormal:

```text
G_(j,m)=F_(j,m)^(-T) F_(j,m)^(-1),
G45_(j,m)=(wedge^2 F_(j,m))^(-T)
           (wedge^2 F_(j,m))^(-1).                  (3.1)
```

These are positive definite, and (2.3) gives the exact same-object identity

```text
C_(j,m)^T G_(j+1,m) C_(j,m)=G_(j,m),                (3.2)
```

with the analogous identity on `wedge^2`.  Because the dimension, exponent
lists and rational-family formulas are fixed, `F`, `F^(-1)`, their exterior squares,
and both Grams have polynomial entry height whenever `j,m` have polynomial
height.  In the diagonal flag chart the exterior-basis weights are the
pairwise sums of

```text
(0,1,2,3,-1,0,1,2,3,2).
```

The induced exterior Gram has diagonal exponents between `-2` and `12`, so
its coordinate condition is at most a fixed constant times `j^14`.
Numerators and denominators still have polynomial height.  Clearing the
fixed-dimensional rational family `S_m` costs only polynomial height by the
primitive-lattice lemma.

This Gram is a genuine positive Gram on the full transported 45-dimensional
object.  It is not yet the determinant tower's `G_T2,N`: no cap-to-bottom
energy comparison identifies (3.1) with the stabilized-source metric after
changing mode and crossing the central defect.

## 4. Why one fixed invariant lattice is impossible

The distinction between a lattice bundle and one invariant lattice is forced,
not cosmetic.  The vector colour step has

```text
det C_(j,m)=((j+1)/j)^sum(w)=((j+1)/j)^13.
```

For a ten-dimensional operator `C`,

```text
det(wedge^2 C)=det(C)^9,
```

hence

```text
det(wedge^2 C_(j,m))=((j+1)/j)^117.                 (4.1)
```

If a rational endomorphism sends a full lattice into itself, its determinant
in a lattice basis is an integer.  At `j=3`, (4.1) is `(4/3)^117`, not an
integer.  Therefore no full lattice `L` in the physical 45-space satisfies

```text
wedge^2 C_(3,m) L subset L.                          (4.2)
```

In particular there cannot be one fixed finite-index lattice invariant under
all colour steps.  A common-denominator construction over a finite `j` window
is possible, but its least-common-multiple height has no polynomial bound from
the local primitive theorem.  The transported bundle (2.2) is the correct
integral replacement and pays no product of denominators for the shared-mode
colour steps.

## 5. Central defect: finite-B versus all-B

For each fixed admissible `B`, the actual central map is rational

```text
D_B : wedge^4 Q^10 -> wedge^2 Q^10.                 (5.1)
```

Clearing its finite entry denominators and saturating its image gives based
source/image lattices and a positive restricted Gram.  In fixed dimension,
if the entries and a rank-28 minor are rational functions of `B` of fixed
degree with no poles or zeros on the branch, the same determinantal-divisor
argument as in `T2-LOCAL-PRIMITIVE-LATTICE-NORMALIZATION.md` gives polynomial
height.  This proves a conditional all-`B` extension criterion and an
unconditional construction for every individual `B`.

There is a smaller exact test for the first all-`B` assertion.  The
two contractions have image `wedge^2 ker K_B`, of dimension 28.  Therefore
the full defect map has rank 28 exactly when the completed target map is
injective on `ker K_B`, equivalently

```text
rank [T_B;K_B] = 10.                                  (5.2)
```

For odd `B`, `rank T_B=10` is sufficient.  For even recovered `B`, the
expected ranks are `rank T_B=8`, `rank K_B=2` and (5.2).  Exact finite
samples `5<=B<=12` have these ranks.  The subsequent audit
`T2-DEFECT-ALL-B-RANK28-ATTACHMENT.md` proves (5.2) for every `B>=5` from the
selected-mode determinant theorem: one fixed odd chart and a fixed 45-chart
even cover suffice.  Thus rank 28 and its polynomial primitive-lattice
height are theorems, not sample extrapolations.

The current certified evidence has two different scopes and must remain separated:

```text
all B>=5:
  terminal rank four and polynomial terminal chart/right-inverse height;

only B=5,6:
  direct 45x210 verification of rank 28,
  full projection rank on each of the seven output layers.             (5.3)
```

The finite representatives alone do not prove an all-`B` statement, but the
structural theorem just cited proves saturated rank-28 attachment without
using them.  The smallest remaining certificate is now the full seven-layer
incidence statement:

```text
all-B ranks of the seven projected images;
based incidence with all seven transported layers;
compatibility with the changing-mode lattice step.                    (5.4)
```

Even (5.4) would establish integral attachment, not the required global
energy estimate.  A separate cap-to-bottom inequality must prevent the
polynomial local inverse from being multiplied once per bulk step.

## 6. Exact boundary

Closed here:

```text
full 45-dimensional integral lattice bundle for the shared-mode colour ray;
all seven layer ranks and based transport;
an explicit positive full-object Gram and exact pullback identity;
polynomial local basis and Gram height;
fixed-lattice impossibility by determinant integrality.               (6.1)
```

Still open:

```text
changing-mode regular transfer on the same lattice bundle;
cap-to-bottom energy without stepwise norm multiplication;
actual stabilized G_T2,N and T4 saturated endpoint comparison;
CommonRoy Gate I and Schanuel's conjecture.                            (6.2)
```

`T2-DEFECT-SEVEN-LAYER-PLUCKER-REDUCTION.md` reduces the former incidence line
to one fixed small provider.  If `H_B=W_B^perp` and
`p_ij=det H_B[:,(i,j)]`, it is enough to prove, separately in the two
parities,

```text
p_01(B) p_23(B) p_24(B) p_47(B) != 0.                (6.3)
```

The seven selected layer minors then have normalized determinants
`1,p_23^4,p_23,p_23^2,p_24*p_47,1,1` after setting `p_01=1`.
`T2-DEFECT-SEVEN-LAYER-PSI-THEOREM.md` proves (6.3) for both parities by
explicit symbolic factorization and shifted coefficient positivity.  Hence
the all-`B` seven-layer incidence is closed without using finite samples.

## 7. Checker

Run

```text
python computations/t2_seven_layer_integral_lattice_bundle.py
```

The checker uses only exponent and sector combinatorics.  It verifies the
45-coordinate partition, the determinant exponent 117, positivity and
polynomial Gram condition exponent 14, the transported-basis identity, the `j=3`
fixed-lattice obstruction, and the finite-B/all-B scope anchors.  It does
not materialize a symbolic `45x45` matrix.  The separate low-memory checker
`computations/t2_defect_all_b_rank28_attachment.py` certifies the all-`B`
rank-28 field.
