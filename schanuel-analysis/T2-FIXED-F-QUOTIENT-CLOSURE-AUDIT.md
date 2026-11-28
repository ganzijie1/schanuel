# T2 fixed-F quotient-sector closure audit

Date: 2026-11-26

## 1. Scope and verdict

The fixed bottom form gives one terminal Plucker coordinate `(0,1)` on

```text
wedge^2(ker Q/W),             dimension 15.           (1.1)
```

This audit asks whether that coordinate belongs to a closed single-coordinate
or small coordinate packet under the ordinary regular bulk.

The answer is no in the explicit fixed rational basis:

```text
ordinary quotient transfer: minimal backward closure = all 15 coordinates;
kernel extension blocks:     no enlargement of the backward closure;
full colour connection:      minimal backward closure = all 45 coordinates.
                                                               (1.2)
```

The last statement concerns the generic ordinary-bulk colour connection in
the complete `2+8` quotient/kernel frame.  It excludes fixed coordinate
packets.  It does not exclude a parameter-dependent noncoordinate subbundle,
control the nonlinear Grassmann Riccati system, cross the defect/recovery, or
prove all-`B` endpoint transversality.

## 2. Adapted fixed-F basis

Let `K` be the fixed eight-dimensional kernel coordinates and let `W` be the
fixed hyperbolic plane.  The checker constructs a constant rational basis

```text
S=[W,V_0,V_1,V_2,V_3,V_4,V_5]                       (2.1)
```

such that

```text
F S=[0_(2x2) | I_2 | 0_(2x4)].                      (2.2)
```

Consequently `F` descends to `K/W`, and `wedge^2 F` is exactly coordinate
`(0,1)` in the six-dimensional quotient basis `V`.

## 3. Ordinary regular quotient transfer

Let `N_e` be the exact corrected regular kernel transfer.  Since `W` is
invariant,

```text
S^(-1) N_e S=[H_e E_e; 0 V_e],                      (3.1)
```

where `V_e` is `6x6`.  The required `15x15` transfer is not an ansatz; it is
the exact compound

```text
P_e=wedge^2 V_e,
(P_e)_(ab,cd)=det V_e[{a,b},{c,d}].                 (3.2)
```

Starting from terminal row `(0,1)`, repeatedly add every source coordinate
whose coefficient in the current rows of `P_e` is nonzero.  The resulting
minimal backward coordinate closure contains all 15 pairs.

The certificate is exact over `Q(e)`.  It specializes at the regular point
`e=10` using rational arithmetic.  Every edge nonzero at that point is a
nonzero rational function of `e`; those certified edges alone already reach
all 15 vertices.  Therefore no proper coordinate packet can be invariant for
the generic family `P_e`.  No interpolation or floating-point threshold is
used.

## 4. Why the kernel extensions do not help

Although `E_e` in (3.1) is nonzero, a terminal covector with both target
indices in `K/W` reads only the lower-right block.  The exact full
`28x28` kernel compound verifies

```text
backward_closure((2,3) in wedge^2 K)
 = all 15 pairs contained in wedge^2(K/W).           (4.1)
```

It contains no `wedge^2 W` or `W wedge (K/W)` coordinate.  This is the
exterior version of the block zero below the diagonal in (3.1).  Thus the
ordinary extension is important for forward vector transport but cannot
make the fixed terminal covector into a smaller backward packet.

## 5. Actual colour connection

Use the full moving frame

```text
[R_e, K S]                                           (5.1)
```

with two quotient and eight kernel coordinates.  If `J` is the exact colour
generator obtained by conjugating the diagonal weight generator, its action
on exterior degree two is the derivation

```text
J^(2)(u wedge v)=Ju wedge v+u wedge Jv.              (5.2)
```

Full-frame coordinates are ordered as

```text
Q:0,1;  W:2,3;  K/W:4,5,6,7,8,9.                   (5.3)
```

The terminal coordinate is therefore `(4,5)`.  Its exact first backward
support at `e=10` is

```text
(1,4), (1,5), (4,5), (5,7), (5,8), (5,9).          (5.4)
```

Thus one colour connection already couples the terminal observable to both
`Q wedge (K/W)` and additional `wedge^2(K/W)` coordinates.  Repeating the
support closure under `J^(2)` reaches every one of the 45 exterior pairs,
including the `W` sectors at later steps.

As in Section 3, a single exact nonzero specialization proves the displayed
edges are nonzero rational functions.  Hence any coordinate subspace
invariant under the generic colour-connection family and containing the
terminal coordinate must contain all 45 coordinates.  This strengthens the
earlier whole-layer closure result to the actual fixed-F terminal seed.

## 6. Consequence for Gates E/H

The fixed-F reduction remains useful because it identifies the exact endpoint
functional and removes the false 45-term absolute-mass asymptotic.  It does
not produce a closed scalar recurrence or small coordinate cone:

1. ordinary bulk already needs all 15 quotient Plucker coordinates;
2. ordinary kernel extensions do not reduce that packet;
3. the colour connection expands its uniform coordinate closure to all 45.

The ordinary-bulk noncoordinate option is now explicit.  In the constant
`2+2+2` quotient flag, the fixed terminal form lies in the four-dimensional
cross block `V_2^* wedge V_3^*`, with exact transfer
`C_1(e) tensor C_3(e)`; see `T2-FIXED-F-ADJOINT-FOUR-BUNDLE.md`.  Its full
support in the adapted chart is precisely why the coordinate-closure audit
does not see it.

This four-bundle is not preserved by the actual colour connection.  A viable
continuation must therefore deform it jointly in mode and colour, use a
moving covector/Wronskian system, or construct a quantitative cone not
generated by coordinate axes.  It must also handle quotient-chart
transversality, odd/even defect and recovery, and endpoint height.  Gates E
and H remain open.

## 7. Checker

Run

```text
python computations/t2_fixed_f_quotient_closure.py
```

It constructs (3.1)--(3.2), verifies extension invisibility (4.1), computes
the exact first coupling (5.4), and performs both minimal backward closures.
It reports no nonlinear-Riccati or all-`B` claim.
