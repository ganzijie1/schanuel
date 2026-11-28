# T2 boundary signed-cone audit and mode-index correction

Date: 2026-11-25

## 1. Scope and verdict

This audit asks whether the exact top cap, the central `4 -> 2` defect, the
regular two-step propagation, and the bottom covectors lie in compatible
fixed signed Grassmann cones.

The answer is **no in the current coordinates, even after arbitrary diagonal
coordinate reorientation**.  More importantly, calibrating the proposed
two-step matrix against the original local `20 x 10` blocks exposed a
two-unit mode-index error in `T2-MODE-CROSSRATIO-PENCIL.md` and its original
reproducer.  That old exact algebra concerns a well-defined auxiliary
family, but not the transfer of the Q-initial chain.  The replacement
`computations/t2_twostep_signed_positivity.py` now uses the corrected indices
and certifies the genuine `B=7`, `(j,e)=(2,12)` negative sign cycle.
Consequently the old shifted five-quadratic pencil remains invalid.  A
separate raw-solve-calibrated pencil has since been proved for the true
one-step operator in `T2-CORRECTED-MODE-SPECTRAL-AUDIT.md`; its four moving
quadratics differ, while `x^2+10x+1` survives and gives a genuine one-step
cone obstruction.  The corrected two-step negative sign cycle here is an
independent T2 obstruction.

The reproducer is
`computations/t2_boundary_signed_cone.py`.  It uses exact rational arithmetic
and never forms the growing global determinant.

Its default run uses the small regression set `B=4,7,12`.  The complete
bounded audit reported below is reproduced explicitly by

```text
python computations/t2_boundary_signed_cone.py --full-scan
```

and takes roughly two minutes on the current machine.  Compound samples can
be run separately with `--values --compound-samples`, avoiding an accidental
full boundary scan.

## 2. Exact calibration of the mode index

Let `A(j,m)=[U(j,m);L(j,m)]`, let

```text
R_j(m)=L(j,m)U(j,m)^(-1),
H(m)=D_L(j)^(-1) R_j(m) D_U(j),
Delta_m=H(m+1)-H(m),
S_m=D_U,m(m) U(1,1) D_col,m(m),
D_j=diag(j^w).
```

For a regular color, an incoming coefficient vector at mode `e` is related
to the outgoing vector at mode `e-2` through the three blocks

```text
A(j,e-2)x_(e-2)+A(j,e-1)x_(e-1)+A(j,e)x_e=0.       (1)
```

Eliminating the middle block in graph coordinates gives

```text
z_(e-2)=Delta_(e-2)^(-1) Delta_(e-1) z_e.           (2)
```

Since `D_U(j)^(-1)U(j,m)=S_m D_j`, the actual coefficient transfer, expressed
in the weight coordinates used at consecutive colors, is

```text
N_e=S_(e-2)^(-1) Delta_(e-2)^(-1) Delta_(e-1) S_e,
F^actual_(j,e)=diag(((j+1)/j)^w) N_e.                (3)
```

The previous implementation instead used

```text
M_e=S_(e-2)^(-1) Delta_e^(-1) Delta_(e+1) S_e.      (4)
```

Thus its difference block comes from the modes `(e,e+1,e+2)`, while its
frames come from `(e-2,e)`.  Formula (4) is not (1).

The script verifies the noncircular calibration directly.  If `X_(j,e)` is
the first ten rows of

```text
[A(j,e-2) A(j,e-1)]^(-1)(-A(j,e)),
```

then, exactly over `Q`,

```text
D_(j+1) X_(j,e) = F^actual_(j,e) D_j.               (5)
```

The same equality fails with (4).  Equation (5) is also an immediate
algebraic consequence of the already proved diagonal factorizations of
`U` and `R`; it is not inferred from a bounded rank table.

## 3. Reconciliation of the two reported minor counts

There is no numerical disagreement for the old, misaligned matrix.  For its
sample `(j,e)=(2,6)`:

```text
ungauged second minors:            1017 positive, 1008 negative;
after the documented l/r gauge:     904 positive, 1121 negative.
```

Multiplying rows and columns by signs changes these counts.  It does not
change the invariant question of whether the compound sign matrix factors
as a row-subset sign times a column-subset sign; both versions fail that
test.  The `904/1121` count in `T2-LITERATURE-POSITIVE-CONE.md` is therefore
reproducible, but it refers to (4), not the actual chain.

For the corrected two-step product

```text
P^actual_(j,e)=F^actual_(j+1,e-2)F^actual_(j,e),     (6)
```

even order-one signed positivity fails:

| `(j,e)` | positive entries | negative entries | positive 2-minors | negative 2-minors |
|---|---:|---:|---:|---:|
| `(2,12)` | 51 | 49 | 1024 | 1001 |
| `(2,14)` | 51 | 49 | 1018 | 1007 |
| `(3,14)` | 52 | 48 | 1019 | 1006 |
| `(4,16)` | 52 | 48 | 1024 | 1001 |

All entries and all second minors in these samples are nonzero.  Their sign
matrices do not factor as outer products, so no left/right diagonal sign
gauges make the entries, or the second compound, one-signed.  The first
sample is a genuine pair of regular chain steps: it corresponds to the top
pair for `B=7` and does not touch the central unselected mode.

This invalidates the proposed route before any cap compatibility question:
the actual two-step ambient map is not a map between two fixed signed
orthants.

## 4. Exact boundary Plucker construction

For every `B`, the script constructs the following objects directly from the
tight scalar matrix.

1. `S_top(B)`, the projected kernel of the explicit `34 x 38` top cap, as a
   `10 x 4` matrix.
2. The transported four-plane immediately before the central defect.
3. The exact defect image: a `10 x 2` plane for odd `B`, and an `8 x 2`
   plane for even `B` before the mandatory recovery step.
4. The two bottom covectors, obtained by annihilating the 38 exclusive
   bottom columns.

For a plane matrix `V`, every maximal minor is computed.  A diagonal
coordinate reorientation would make all nonzero Plucker coordinates have a
common sign exactly if the equations

```text
sign(p_I)=epsilon * product_(i in I) s_i             (7)
```

are solvable.  The script solves (7) as a linear system over `F_2`; it does
not guess a gauge.

The exact scan `4 <= B <= 20` gives:

| object | representative sign counts `(+,-,0)` | result of (7) |
|---|---:|---|
| top four-plane, every `B` | `(45,46,119)` | inconsistent |
| pre-defect four-plane | no zeros; counts vary, stabilizing at `(103,107,0)` for `B>=15` | inconsistent for every `B` |
| odd-`B` post-defect two-plane | no zeros; eventually `(25,20,0)` | inconsistent for every odd `B` |
| even-`B` post-defect two-plane in dimension 8 | no zeros; `(15,13,0)` for `B>=8` | inconsistent for every even `B` |
| bottom dual two-plane, `B>=5` | `(12,9,24)` | inconsistent |

The small boundary values have the same conclusion: at `B=4` the defect
plane has `(13,15,0)` and the bottom covectors have `(3,8,17)`; at `B=5`
the defect plane has `(22,23,0)`.  Hence no exceptional small case repairs
the fixed signed-Grassmannian proposal.

## 5. Odd/even grouping and actual two-step orbit

The parity distinction is implemented exactly.

* For odd `B`, the eight-column unselected mode is the middle odd space and
  the defect lands directly in a ten-dimensional two-plane.
* For even `B`, the unselected mode is the outgoing shared even space; the
  defect first lands in dimension eight and the next color performs the
  required recovery to dimension ten.

After normalizing away only the irrelevant overall basis orientation, the
script compares the full ordered Plucker sign vectors two regular
transitions apart.  Every comparable pair in the scan is different.  For
`B=9,...,20` this supplies 84 exact comparisons across both the pre-defect
four-plane and post-defect two-plane portions; all 84 return `False`.
Positive diagonal color weights do not change Plucker signs, so this failure
is the same in raw coefficient coordinates and in the corrected `D_j`
weight coordinates.

Thus the actual cap orbit does not remain in one fixed Plucker orthant, nor
in a fixed orthant after grouping the regular steps by twos.  This is
strictly stronger than observing mixed signs in the ambient compound matrix.

## 6. What is proved and what is only bounded evidence

### Proved

1. Formula (3) is the transfer represented by the original local block
   relation; formula (4) is mode-misaligned.
2. The earlier five-quadratic pencil and two-step positivity certificates
   cannot be used for the Q-initial chain without a new derivation for (3).
3. A single exact regular sample of (6) disproves any claim that the actual
   two-step family is diagonally sign-equivalent to an entrywise positive
   family on its full parameter domain.
4. A single inconsistent system (7) disproves the corresponding universal
   claim that all boundary states lie in one diagonally reoriented standard
   positive Grassmannian.

### Bounded exact evidence

1. Nonreorientability of every individual boundary state for
   `4 <= B <= 20`.
2. Failure of every available two-step Plucker-sign recurrence in that
   range.
3. Stabilization of several *counts* by parity.  Equal counts do not mean
   equal oriented matroids and are not promoted to a theorem.

The bounded scan does not prove the final closure determinant is nonzero for
all `B`.  Existing exact checks of that determinant through `B=20` remain
evidence only.

## 7. Revised proof obligation

The fixed signed-orthant route should be retired.  A viable uniform proof
must now start from the corrected transfer (3) and do one of the following:

1. factor the final cap-to-bottom scalar directly, allowing Plucker signs to
   change along the orbit;
2. find a genuinely parameter-dependent, non-simplicial exterior cone and
   prove its transport and dual separation inequalities;
3. derive a subtraction-free chart only after a parameter-dependent
   oriented-matroid mutation, rather than assuming one fixed positroid cell.

Before pursuing any of these, the characteristic pencil, norm bounds, and
two-step formulas must be recomputed for `N_e`.  Results derived from (4)
are diagnostics for an adjacent matrix family, not certificates for T2.
