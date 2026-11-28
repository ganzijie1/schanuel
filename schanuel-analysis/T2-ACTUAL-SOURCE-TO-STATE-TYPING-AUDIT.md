# T2 actual source-to-state typing and changing-mode energy audit

Date: 2026-11-26

## 1. Verdict

The actual Q-initial coefficient chain does have a fixed-width state
reduction, but it does **not** instantiate the residual assembly postulated
in `T2-WEIGHTED-ASSEMBLY-ADJACENT-WINDOW.md` with the 45-dimensional
seven-layer space as a linear fibre.

The obstruction is a type mismatch, not a missing choice of basis:

```text
raw coefficient/source level:       vector variables and linear equations;
top state level:                     a four-dimensional solution subspace;
central defect level:                wedge^4 -> wedge^2;
post-defect seven-layer level:       Pluecker coordinates in wedge^2 Q^10.
```

The seven-layer state is therefore linear in the **exterior state**, but
quadratic in a chosen pair of vector-state generators.  It is not a linear
observation of the raw coefficient source.  Consequently the adjacent-window
assembly remains a valid abstract theorem, but its source cannot be declared
to be the actual stabilized coefficient source without an exterior/determinant
linearization and a separate lift back to a positive source Gram.

There is also an all-parameter energy obstruction.  In the orthonormal weight
coordinates, every legal changing-mode second-compound step has determinant
strictly greater than one.  Hence its one-step metric defect

```text
E_(j,e)=I-T_(j,e)^T T_(j,e)
```

always has a negative direction.  A proof based on positive-semidefinite
one-step defects or monotone local energy is impossible.

## 2. The actual linear source and residuals

For cutoff `B>=4`, the actual tight coefficient source is the direct sum of
the selected mode-column spaces `X_m`.  The fixed-six-row square minor has

```text
dim F_raw(B)=dim R_raw(B)=20B+14.                    (2.1)
```

The top two colours give a `34 x 38` cap matrix.  Its kernel projects
injectively to a four-space

```text
S_top(B) subset X_(2B-2).                            (2.2)
```

At an ordinary colour the actual homogeneous equation is

```text
A(j,e)x_e+A(j,e+1)x_(e+1)+A(j,e+2)x_(e+2)=0.        (2.3)
```

The mode-pair determinant theorem makes (2.3) a graph relation.  Thus a
general *inhomogeneous* coefficient assignment can be triangularized into an
incoming vector state plus a 20-dimensional equation residual, but every
vector in the actual solution kernel has that residual equal to zero.  These
linear residuals live in the equation-row space.  They do not live in
`wedge^2 Q^10` and do not carry the seven-layer Gram.

At the unique missing endpoint pair, the graph relation restricts the
four-state to a two-state.  In exterior form the certified map is

```text
D_B:wedge^4 Q^10 -> wedge^2 Q^10,                   (2.4)
rank D_B=28,
```

with all seven output-layer ranks already proved.  Subsequent regular steps
act linearly on `wedge^2 Q^10`, and the bottom cap is a pair of covectors on
the final two-state.  Therefore the 45-dimensional orbit begins only after
(2.4); it is not a decomposition of the `20B+14` raw source coordinates.

## 3. Exact linearization no-go

Suppose one tries to define a linear source-to-fibre map

```text
L:V direct-sum V -> wedge^2 V
```

that returns the Pluecker vector of a pair, so `L(x,y)=x wedge y` for all
`x,y`.  Setting `y=0` gives `L(x,0)=0`, and setting `x=0` gives `L(0,y)=0`.
Linearity would then force `L=0`, contradicting `L(x,y)=x wedge y` for an
independent pair.  Equivalently, scaling gives bidegree `(1,1)`, not degree
one.

The correct linear object is the quotient

```text
V tensor V -> wedge^2 V,                             (3.1)
```

or directly the exterior source `wedge^2 V`.  Before the defect it is
`wedge^4 V`.  Hence the actual typed chain is

```text
det S_top(B) -> wedge^4 Q^10
             ->[D_B] wedge^2 Q^10
             ->[wedge^2 R_k] ... -> wedge^2 Q^10
             -> det(bottom closure),                (3.2)
```

where `det S_top(B)` is a line.  Formula (3.2) gives a legitimate exterior
assembly on the determinant line.  It does not give a positive Gram on the
whole raw coefficient source: transverse source directions have disappeared,
and adding a complement requires a separately based splitting of the actual
source.  The local 45-dimensional Gram cannot determine that complement.

This rules out the proposed identification

```text
F_raw(B) = cap direct-sum (45-dimensional residual per window) direct-sum H.
                                                                    (3.3)
```

It does not rule out a future assembly on a stabilized exterior resolution.
Such a construction must explicitly provide the exterior source, its map from
the coefficient determinant line, and the transverse positive complement.

## 4. All-parameter sign obstruction for the local defect

In the calibrated weight coordinates, for `j>=1` and regular right mode
`e>=6`, write

```text
R_(j,e)=D_j M_e,
D_j=diag(((j+1)/j)^w),
w=(0,1,2,3,-1,0,1,2,3,2),
T_(j,e)=wedge^2 R_(j,e).                              (4.1)
```

The proved determinant formula for `M_e` is

```text
 e^3(2e-1)^2(e^2-e+1)(2e^2-2e+1)
    (3e^2-3e+2)(6e^2-6e+1)
 --------------------------------------------------- .              (4.2)
 (e-2)^3(2e-3)^2(e^2-3e+3)(2e^2-6e+5)
    (3e^2-9e+8)(6e^2-18e+13)
```

Every numerator factor is strictly larger than its paired denominator
factor for `e>=6`; the six differences reduce respectively to positive
multiples of

```text
2, 2, 2e-2, 4e-4, 6e-6, 12e-12.                    (4.3)
```

Thus `det M_e>1`.  Also

```text
det D_j=((j+1)/j)^13>1,
det T_(j,e)=det(R_(j,e))^9>1.                        (4.4)
```

If

```text
E_(j,e)=I-T_(j,e)^T T_(j,e)
```

were positive semidefinite, every singular value of `T_(j,e)` would be at
most one, forcing `|det T_(j,e)|<=1`, contrary to (4.4).  Therefore:

> For every legal `j` and `e>=6`, the changing-mode metric defect has at
> least one strictly negative direction.

This is an all-parameter theorem; the exact instance `(j,e)=(3,8)` in the
adjacent-window checker is only a reproducer, not the proof.

The determinant argument does not show that `E_(j,e)` is indefinite rather
than negative semidefinite.  More importantly, either possibility prevents
the desired lower bound from following from termwise positive defects.  The
cap-to-bottom identity must use a varying metric potential, cancellation of
conjugated defects, or an orbit-specific estimate.

## 5. Consequence for the assembly program

The actual data now identify two distinct possible assemblies.

First, a raw linear assembly may use mode-coordinate extraction and local
equation residuals:

```text
A_raw:F_raw(B) -> (mode states) direct-sum (equation residuals).      (5.1)
```

This can be made block triangular from the certified local solves, but its
fibres are vector/equation spaces, not the seven-layer lattice.  No weighted
Gram for (5.1) is presently supplied by the 45-dimensional theorem.

Second, an exterior assembly may use (3.2):

```text
A_ext:det S_top(B) -> direct-sum(post-defect wedge^2 states).         (5.2)
```

This is typed for the seven-layer Grams and has no invisible direction on
its one-dimensional source if the bottom closure is nonzero.  It controls
only the determinant-line orbit and cannot be promoted to a Gram on
`F_raw(B)` without a transverse complement and a same-object determinant
comparison.

Thus the next minimal provider is not another formula for `A_n`.  It is one
of the following, stated with its intended consumer:

```text
(a) a positive vector/equation-space Gram for A_raw plus a theorem relating
    its determinant-line quotient to the seven-layer exterior energy; or

(b) a stabilized exterior resolution whose determinant line is canonically
    the actual endpoint line, together with a positive transverse complement
    and a based pullback to F_raw(B).                                (5.3)
```

Without (5.3), the rank-28 defect and cap/bottom maps attach to the exterior
orbit but not to the full stabilized coefficient-source Gram.

`T2-ACTUAL-EXTERIOR-DETERMINANT-LINE-CHAIN.md` subsequently constructs the
correct exterior orbit (3.2), restricts the natural compound Grams to its
successive image lines, and proves the exact determinant-line metric
telescope.  That result is intentionally separate from the missing
transverse complement on the raw source.

## 6. Checker

Run

```text
python computations/t2_actual_source_to_state_typing.py
```

The checker verifies the all-`B` dimension ledger algebraically, the
bilinear linearization obstruction on an exact basis, every factorwise
inequality in (4.2)--(4.3), the exterior determinant exponent, and the
document's strict type boundary.  It uses no finite sample as an all-parameter
argument and forms no growing global matrix.
