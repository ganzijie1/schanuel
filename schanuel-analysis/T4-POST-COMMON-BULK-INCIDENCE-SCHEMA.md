# Post-common-bulk incidence schema

Date: 2026-11-26

## Verdict

The current suppliers determine substantially more than the earlier all-null
schema recorded, but they still do not determine a post-common-bulk coupling.
There is now an executable generator for the complete **pre-cancellation**
actual finite complex: all based labels in `T0,...,T5`, all five signed total
differentials, the split coordinate cuts, and the adjacent-window production
partition are generated from the existing four-face and conormal suppliers.

The first field that cannot yet be generated integrally and naturally is the ordered pair of surviving
`T0,T1` bases after literal common-bulk cancellation.  This is earlier than
`i_raw,i_E,p_raw,p_E` and earlier than `C=p_raw d i_E`: without the surviving
bases those maps have no typed domain or codomain.

## Generated incidence

At `q_left=1,q_right=2`, the generator obtains

```text
K ranks:       (9,12,4)
A ranks:       (16,108,72,18)
Tot ranks:     (144,1164,2008,1458,504,72)
split cuts:    T0 = 16 raw + 128 extension
               T1 = 108 raw + 1056 extension
window split:  6 new labels, 12 forward-collar labels,
               6 cancellable common labels
```

The labels are not anonymous dimensions.  `K` labels retain constant,
multiplier/jet window and lower/upper face types.  `A1` labels retain the
production triple `(s,mode,order)` and one of the six conormal roles; `A2` and
`A3` retain their syzygy roles.  Tensor-product labels retain both factors.
The checker hashes the ordered labels and every sparse differential, checks
all adjacent products are zero, generates the actual evaluation row and source
augmentation in the same basis, and reconstructs the documented `144 x 1164`
endpoint.

Cutting that endpoint in its actual emitted basis again gives the split block
`C=0`.  The checker records it only as provenance for the upstream basis.  It
does **not** use it as the requested post-cancellation coupling and does not
insert a manufactured boundary `C=YR`.

## Earliest obstruction

The literal repair uses the same 38 extra production labels on each face.
They include Euler orders `3,4,5` and modes `2,3,4`, outside the actual
`modes=2,orders=3` production-conormal source.  The B and R comparison
suppliers now say where all of them land among the six role-labelled `A1`
cells over `Q`.  In particular, the R supplier includes all 38 extra
generators and all 14 R-tail rows; the old statement that R was unsupplied is
no longer correct.

The remaining datum is not a coefficient that can be inferred by Smith form.
The rational typed comparison layer is now closed, but a cancellable pair of
based **integral and window-natural** chain maps would still be needed for a
literal integral `Cone(id)` cancellation:

```text
J1 : literal repaired T1 -> actual role-labelled total T1,
J0 : literal repaired T0 -> actual role-labelled total T0
```

satisfying, with literal ordered bases and integer sparse entries,

```text
d_actual J1 = J0 d_literal,
lambda_actual J0 = lambda_literal.
```

The maps must also commute with the `q_left -> q_right` window inclusion.
For the B face, `T4-LITERAL-B-CHAIN-COMPARISON.md` now supplies such a map
over `Q`, with denominator 6, and proves that no integral map can preserve
the primitive evaluation row in the current actual complex.  The obstruction
is the actual raw boundary's factor 3 versus the literal `(0,0,0)` evaluation
value 1 modulo 3.  Thus the B field is no longer merely unspecified: it is
integrally obstructed for this actual target.  Only after an integral repair
of the degree-zero lattice (or an explicit payment of the 3-isogeny) may a
cancellation routine emit the surviving bases.

For the R face, `T4-LITERAL-R-ACTUAL-ROLE-CHAIN-COMPARISON.md` supplies a
typed rational comparison.  At `q=2` it is a direct map

```text
J1 : Q^56 -> Q^1164,       J0 : Q^30 -> Q^144,
```

and the complete `144 x 1164` actual endpoint verifies both the chain and
evaluation identities.  The 38 added source labels admit 15 fixed local
integer interpolation templates into the six actual production labels.  The
role lift has optimal denominator `3`; after clearing it,

```text
d_actual (3 J1)=3 J0 d_literal.
```

The checker reruns this construction for `q=1,...,6`.  The formula itself is
all-`q`, since the interpolation is multiplier-degree shift-equivariant and
independent of the window.

What fails for R before stabilization is strict naturality under the naive full truncations.  The
single witness at `q=2` is the moving top evaluation row `(4,0,0)`: the two
truncation composites have constant coefficients `0` and `81`.  The minimal
label-faithful target repair is one additional actual top target cell
`(q+2,0,0)` per window.  `T4-COMBINED-BR-CHAIN-COMPARISON.md` installs this
halo and proves reduced-window naturality simultaneously for B and R.  It
also replaces the old nonoptimal B RREF section: both faces have true minimal
killing exponent `3`; the common clearance `6` is valid but nonminimal.

The combined result is nevertheless an isogeny comparison, not an integral
based isomorphism.  After clearing denominators, every nonzero target-map
entry is divisible by the clearance and there are no unit pivots.  Hence the
mapping cones are integral and square-zero, but cannot be cancelled as
`Cone(id)` blocks.  This is now the earliest obstruction.  The missing output
is the integral surviving `T0,T1` basis (or a replacement theorem retaining
the finite torsion cone), not the rational B/R comparison itself.

Only after these identities are checked may a cancellation routine emit the
surviving `T0,T1` labels.  Then, and only then, the four coordinate maps and

```text
P=p_raw d i_raw,   C=p_raw d i_E,   R=p_E d i_E
```

are unambiguous.  This contract is verifiable: a future supplier either lists
every sparse entry of `J0,J1` in the declared bases and passes the two matrix
identities, or it has not supplied the missing incidence.

## Checker

`computations/t4_post_common_bulk_incidence_schema.py` uses sparse matrices and
stream-sized label lists only; it performs no Smith computation.  It verifies
the complete available incidence, both 38-label comparisons, the face-tail
counts, the R denominator-three identities for `q=1,...,6`, the full `q=2`
endpoint embedding, the one-cell R naturality repair, and the combined
controlled-isogeny comparison.  It reports
`BLOCKED_AT_INTEGRAL_COMMON_BULK_CANCELLATION` without claiming that the
post-common-bulk `C` has been computed.
