# T2 fixed-F adjoint four-bundle

Date: 2026-11-26

## 1. Result and scope

The fixed terminal covector does lie in a proper rational moving subbundle of
the ordinary 15-dimensional quotient Plucker transfer.  In fact the bundle
is constant in the existing `2+2+2` quotient flag and has dimension four.

Let `V=ker Q/W`, and let its three constant two-blocks be ordered as in
`T2-KERNEL-INVARIANT-FLAG.md`.  The fixed bottom form satisfies

```text
F|V = [0 0 | 0 0 | -61/27 4/9
       0 0 | 14/9 2/3 | 0 0].                       (1.1)
```

Thus its two rows live respectively in the third and second two-blocks.  The
terminal two-form belongs exactly to their cross exterior product,

```text
U = V_2^* wedge V_3^*,          dim U=4.             (1.2)
```

The ordinary adjoint transport preserves `U`, and `U` is the minimal
`Q(e)`-rational invariant subbundle containing the constant terminal
section.  This result is limited to the colour-frozen ordinary quotient
bulk.  It does not survive the colour-connection closure audit, and it does
not include the central defect, recovery, endpoint chart, or nonlinear
Riccati dynamics.

## 2. Exact transfer

In the constant flag basis, the six-dimensional quotient transfer is block
diagonal:

```text
V_e=C_2(e) direct-sum C_1(e) direct-sum C_3(e).      (2.1)
```

Consequently the four-dimensional cross block (1.2) has exact transfer

```text
P_U(e)=C_1(e) tensor C_3(e),                         (2.2)
```

with the standard cross-pair ordering.  Formula (2.2) follows directly from
the `2x2` minor formula for `wedge^2 V_e`; it is not an interpolated matrix.

In the adapted fixed-`F` basis the same subbundle is noncoordinate.  This
reconciles the result with `T2-FIXED-F-QUOTIENT-CLOSURE-AUDIT.md`: the
terminal coordinate has full 15-coordinate support closure in that chart,
while its invariant span is a four-dimensional noncoordinate plane.

## 3. Minimality over Q(e)

Let

```text
T l(e)=l(e-2) wedge^2(V_e)                            (3.1)
```

be the semilinear adjoint operator, and let `tau` be the constant terminal
section determined by (1.1).  The first fifteen Ore--Krylov ranks are

```text
1,2,3,4,4,4,4,4,4,4,4,4,4,4,4.                     (3.2)
```

The upper bound four is exact from (2.2).  Independence of the first four
sections is certified over two independent exact modular specializations:

```text
(e,p)=(40,1000003),       (42,1000033).              (3.3)
```

All shifted modes used are regular and all denominators are nonzero modulo
the stated primes.  A nonzero specialized `4x4` minor proves the corresponding
rational minor is not identically zero.  Hence (3.2) is an exact rank theorem
over `Q(e)`, not a numerical holdout fit.

Any rational invariant subbundle containing the constant section `tau` must
contain every `T^k tau`.  Equations (2.2)--(3.3) therefore prove

```text
minimal rational invariant dimension containing tau = 4.               (3.4)
```

This argument permits arbitrary rational coefficients and arbitrary poles,
including poles at spectral factors.  It is stronger than failure of a
bounded polynomial-degree ansatz.  There is consequently no need to infer an
all-degree obstruction from low-degree linear systems.

## 4. Boundary of the theorem

Statement (3.4) treats the constant terminal section in the ordinary bulk
trivialization.  It does not exclude a bundle that is constrained to pass
through the terminal line only at the single endpoint `e=4` while using a
different rational section elsewhere.

More importantly, the full colour generator sends the fixed-F terminal
observable out of `U`; its minimal fixed-coordinate closure is all 45
exterior coordinates.  Therefore (1.2) is a genuine ordinary-bulk reduction,
not yet an actual-chain reduction.  A useful continuation must construct a
joint mode-colour deformation of `U`, or prove that colour leakage into and
out of `U` has a controlled signed amplitude through the defect and recovery.

The fixed-sector extension has now been computed exactly in
`T2-FIXED-F-JOINT-EXTENSION-AUDIT.md`.  Its first leakage has aggregate rank
three and joint step order `-1`; its associated-graded action on `U` is
`5I_4` and preserves orientation.  Six extension layers close only after all
45 exterior coordinates have entered.  Thus no larger proper fixed-sector
bundle remains to search.

## 5. Checker

Run

```text
python computations/t2_fixed_f_adjoint_cyclicity.py
```

It verifies (1.1), the exact three-block decomposition, the four-dimensional
cross transfer, and both exact cyclicity certificates.  It explicitly reports
that colour, defects, nonlinear Riccati control, and endpoint-only moving
bundles are outside its claim.
