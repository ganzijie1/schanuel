# T2 joint regional Newton audit

Date: 2026-11-25

## 1. Scope and exact regular step

This audit treats only an ordinary ten-dimensional regular step of the
actual colour-varying T2 chain.  It uses the exact moving frame

```text
F_e = [ R_e | K P diag([[1,0],[e,1]],I_6) ],
```

where `R_e` is the invariant quotient section, `K` is the fixed kernel
basis, and `P` is the exact kernel flag basis.  If `M_e` is the mode step and
`D_((j+1)/j)` the colour dilation, the coordinate step is

```text
T_(j,e) = F_(e-2)^(-1) D_((j+1)/j) M_e F_e.             (1)
```

On a joint bulk ray put

```text
j=e/z,        (j+1)/j=1+z/e,                            (2)
```

with fixed `z!=0`.  Along the actual chain this is the region in which both
`j` and `e` tend to infinity while their ratio remains finite and nonzero.
No fixed-`B` sample is used.

## 2. Complete vector edge audit

The checker computes every nonzero entry of (1) exactly over `Q(e,z)`.
There are 84 nonzero directed edges and their `e`-orders range from `-2` to
`3`.  A diagonal Newton shear `diag(e^d_i)` would have to satisfy

```text
d_target-d_source >= ord_e T_(target,source)             (3)
```

for every edge.

The old two-edge witness is no longer an obstruction: its orders are
`1,-1`, exactly as found in the preceding joint-bundle audit.  The complete
edge graph nevertheless contains a stronger exact obstruction:

```text
ord_e T_(3,3)=1,
leading_e T_(3,3)=12 z^2.                               (4)
```

Because `z!=0`, (4) is a positive self-loop.  Constraint (3) would require
`d_3-d_3>=1`, which is impossible.  Thus the exact ten-dimensional joint
bulk step has no diagonal power shear in this frame.

This corrects only the earlier suggestion that balancing the old two-cycle
might lead to a complete diagonal shear.  It does not invalidate that
two-cycle calculation itself.

## 3. Exterior-square obstruction without a 45 by 45 expansion

For `Lambda^2(Q+K)` the checker enumerates the 45 coordinate pairs but does
not allocate the 2025 symbolic minors.  From the exact vector valuations it
builds all 1536 potentially nonzero tropical minor constraints.  Of these,
1206 have an exact leading order immediately; 330 have a leading
cancellation and therefore an exact order strictly below the tropical upper
bound or vanish.

The unresolved 330 entries are irrelevant to diagonal-shear feasibility.
The exterior coordinate indexed by `(3,9)` has the exact self-loop

```text
ord_e (Lambda^2 T)_((3,9),(3,9))=1,
leading_e (Lambda^2 T)_((3,9),(3,9))=12 z^2.             (5)
```

The leading coefficient in (5) is computed from the two determinant terms
and checked symbolically nonzero.  Therefore no arbitrary diagonal power
shear on the 45 exterior coordinates can make the joint-bulk step bounded.
This is stronger than failure of a shear induced from ten vector weights.

It is not a proof that the 45-dimensional difference module is irreducible.
It also does not exclude a non-diagonal, sectorial, or piecewise moving
frame.

## 4. Regional boundary

The result is deliberately not extended outside the joint bulk:

| Region | Status after this audit | Reason |
|---|---|---|
| joint bulk `e/j=z`, fixed `z!=0` | diagonal Newton shear excluded exactly | positive exterior self-loop (5) |
| top cap `j=O(1)` | open | then `z=e/j` is unbounded, so (2) is not a uniform bulk scaling |
| central defect / even recovery | open | these are dimension-changing special maps, not the regular operator (1) |
| bottom cap `e=O(1)` | open | the large-`e` valuation used in (4)--(5) does not apply |

In particular, this audit proves neither an exponential dichotomy nor a
nonzero endpoint pairing for all `B`.

## 5. Reproducer and exact status

`computations/t2_joint_regional_newton.py` verifies:

```text
vector nonzero edges                         84
vector order range                           [-2,3]
vector positive self-loop                    (3,3), order 1
vector self-loop leading coefficient         12 z^2
potential exterior constraints               1536
exact-at-leading-order exterior constraints  1206
leading-cancelled exterior constraints       330
exact exterior positive self-loop            (3,9), order 1
exterior self-loop leading coefficient       12 z^2
45-coordinate diagonal power shear exists    false
```

The exact status is therefore:

```text
joint-bulk diagonal-power route: CLOSED NEGATIVELY,
general joint moving-frame route: OPEN,
top/defect-recovery/bottom matching: OPEN,
all-B endpoint transversality: OPEN.
```
