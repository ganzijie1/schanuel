# T2 enlarged-state negative-layer closure audit

Date: 2026-11-27

## 1. Outcome

The three-dimensional state `E={2,1,3}` from
`T2-MINIMAL-ENLARGED-RESONANT-TRANSFER.md` is **not** closed under the
negative Laurent layers of the actual ten-dimensional step.

This is not a marginal `O(e^-1)` defect.  At the exact rational parameter
`z=2`, applying the previously certified slope Schur gauge

```text
H(e-2)^(-1) A(e,2) H(e)
```

and then the certified affine polynomial shear `Q(e)` amplifies the negative
layers.  The transformed `E x E` block acquires the new order-one term

```text
e N,   N = [0       0       0]
             [0       0       0]
             [64/9801 34/3267 0],       N^2=0.       (1)
```

It also acquires order-zero two-way couplings with complement coordinates
`0,4,5`.  Consequently the old three-dimensional four-step formula is not
the leading transfer of the actual system, its discarded remainder is not
summable, and discrete Levinson remains unavailable.

The exact computation at one positive parameter is enough to refute the
claimed uniform closure on all compact positive `z`-intervals.  This report
does not infer a generic-in-`z` formula from that one parameter.

## 2. Exact coefficientwise construction

Let `A(e,z)` be the actual weighted and canonical ten-dimensional step.  The
checker extracts its Laurent coefficients directly by reversed polynomial
division.  It then performs, coefficient by coefficient,

```text
B(e)=H(e-2)^(-1) A(e,2) H(e),
C(e)=Q(e-2)^(-1) B(e) Q(e).                         (2)
```

No floating-point arithmetic, fitted recurrence, or dense exterior matrix is
used.  Coefficients of `A` through `e^-3` suffice to determine coefficients
of `C` through `e^-1`, because each side of `Q` has degree one.

In target-row/source-column convention, the order-zero cross-block entries
are exactly

```text
R source -> E target:
 (3,0)=201775/297,  (3,4)=40/297,  (3,5)=-619/297;

E source -> R target:
 (0,2)=-1168/33,   (0,1)=-1241/22,
 (4,2)=-584/495,   (4,1)=-43/330,
 (5,2)=-116/99,    (5,1)=1/132.                    (3)
```

All order-one cross-block entries vanish.  Thus coordinate `0` remains
spectrally separated at leading order, while `4` and `5` are zero-slope
resonant partners of the new nilpotent block (1).

## 3. Minimal non-removable resonances

The row covector of (1) is

```text
v=(64/9801,34/3267).                                (4)
```

For a zero-slope complement row, the order-zero homological image is a
multiple of `v`.  Taking the two-dimensional determinant modulo that image
gives

```text
coordinate 4: det(v,(-584/495,-43/330)) = 112/9801,
coordinate 5: det(v,(-116/99,1/132))    = 40/3267.  (5)
```

Both classes are nonzero.  Hence coordinates `4` and `5` cannot be removed
by the next same-slope near-identity homological correction.  The minimal
resonant state forced by the layers audited here is therefore at least

```text
{2,1,3,4,5}.                                        (6)
```

Coordinate `0` is active in (3), but its leading multiplier is the distinct
slope-one scalar `-48e` at `z=2`; its order-zero coupling is a Schur problem,
not a same-slope cokernel class.  It need not be declared part of the minimal
resonant state, but it must be separated again after the new Newton layer is
installed.

The `e^-1` layer additionally reaches coordinates `6,7,8,9`.  They are not
yet forced into (6): whether a later polynomial shear promotes those channels
is exactly one of the closure tests that the five-state reduction must pass.

## 4. Four-step obstruction and exterior bounds

The positive Laurent coefficients of the genuine four-step `E -> E`
projection are determined by the layers through `e^-1`.  Exact convolution
gives zero at degrees four and three, followed by

```text
[e^2] F_4|_E = [0 0 0]
                 [0 0 0]
                 [-60332339200/1089  -32051555200/363  0].   (7)
```

The old truncated four-step block had degree one.  Equation (7) therefore
proves

```text
||F_4|_E-F_4^trunc|| = Theta(e^2)                   (8)
```

in any fixed finite-dimensional norm.  Since (7) has rank one, multilinearity
of minors yields the rigorous exterior estimates

```text
Lambda^1 remainder: Theta(e^2),
Lambda^2 projected transfer: O(e^3),
Lambda^3 projected transfer: O(e^4).                (9)
```

The nominal `e^4` term in `Lambda^2` and the nominal `e^6,e^5` terms in
`Lambda^3` vanish because two columns cannot be taken from the same rank-one
leading matrix.  Bounds (9) are upper bounds for the latter two powers, not
claims that their displayed orders are attained.

## 5. Closure condition before Levinson

A valid next reduction must do all of the following:

1. use the five-state resonant block (6), or an equivalent invariant graph
   carrying both nonzero cokernel classes (5);
2. re-separate the slope-one coordinate `0` after incorporating (1);
3. recompute the four-step transfer including all polynomial-gauge
   amplification of the negative Laurent layers;
4. prove that every off-block and within-block residual coefficient of order
   `e^0` and `e^-1` vanishes, or is an explicitly telescoping coboundary;
5. obtain a uniform `O(e^-2)` four-step residual on each compact positive
   parameter interval.

Only item 5 gives an ordinary summable tail along an arithmetic level chain.
An uncancelled `O(e^-1)` tail is not summable, and the actual `Theta(e^2)`
term (8) fails much earlier.  Therefore no discrete Levinson theorem is used
or licensed by this audit.

## 6. Methodology interface

Relative to the 1579-page RH roadmap's nine-part methodology, this result
belongs to the **local transfer / normal-form and remainder-control
interface**: it audits whether a finite resonant state survives exact lower
layers and whether the resulting multi-step error is summable.  It does not
touch the later global comparison, height, or nonvanishing interfaces.  The
exact module number is not assigned here because the nine-module book index
was not present in this worktree during the audit.

## 7. Reproduction

Run

```text
python computations/check_t2_enlarged_negative_layer_closure.py
```

The checker reconstructs the actual ten-dimensional step and verifies
(1)--(7), including the two cokernel invariants and the four-step positive
Laurent support.  Peak memory stays small; runtime is dominated by exact
rational reconstruction of the source step.

Not proved:

```text
closure of the five-state enlargement;
generic-z nonvanishing of the displayed z=2 classes;
summability of the complete ten-dimensional four-step remainder;
any Levinson, all-B, or Schanuel conclusion.
```
