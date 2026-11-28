# T2 corrected transfer and the failure of two-step signed positivity

Date: 2026-11-25

## 1. Index correction from the raw local solve

Let `A_j(m)=[U_j(m);L_j(m)]` be the selected `20 x 10` local block and
write `H_j(m)=L_j(m)U_j(m)^(-1)`.  For the triple

```text
(e-2,e-1,e)
```

the raw regular propagation solves

```text
A_j(e-2)x + A_j(e-1)y = -A_j(e)z.                  (1)
```

Put `v_m=U_j(m)` times the coefficient vector at mode `m`.  The upper and
lower halves of (1) are

```text
v_(e-2)+v_(e-1)+v_e=0,
H_j(e-2)v_(e-2)+H_j(e-1)v_(e-1)+H_j(e)v_e=0.
```

Eliminating `v_(e-1)` gives

```text
v_(e-2)=Delta_(j,e-2)^(-1) Delta_(j,e-1) v_e,      (2)
Delta_(j,r)=H_j(r+1)-H_j(r).
```

After the already proved color and mode diagonal gauges, the color-free
operator is therefore

```text
M_e=S_(e-2)^(-1) Delta_(e-2)^(-1)Delta_(e-1)S_e.   (3)
```

This corrects the shifted expression

```text
S_(e-2)^(-1) Delta_e^(-1)Delta_(e+1)S_e,           (4)
```

which was used in the old generalized-pencil experiment.  Formula (4) is
not the local transfer.  Consequently its five-quadratic pencil, spectral
claims, and sampled two-step positivity are invalid as T2 evidence.

The script `computations/t2_mode_crossratio_pencil.py` is now explicitly
marked `INVALIDATED` and refuses default execution.  The corrected script
checks (3) against the source-of-truth raw `20 x 20` solve at
`(j,e)=(2,6),(3,8),(5,12)` using exact rational arithmetic.

## 2. Color coupling

Let

```text
D(j)=diag(j^w),
w=(0,1,2,3,-1,0,1,2,3,2).
```

The raw coefficient transfer is

```text
X_j(e)=D(j)^(-1)M_eD(j).                            (5)
```

The edge produced by color `j` is the input edge for color `j+1`.  In the
normalized state `q_j=D(j)x_j`, one step is therefore

```text
F_(j,e)=D(j+1)X_j(e)D(j)^(-1)
       =D((j+1)/j)M_e.                              (6)
```

In the actual Q-initial chain the right mode is

```text
e=2(B-j)+2,
```

so the next step is `(j,e)->(j+1,e-2)`.  The regular two-step operator is

```text
P_(j,e)=F_(j+1,e-2)F_(j,e).                         (7)
```

No inequality `e>=2j` follows from the chain.  Before the bottom cap the
relevant broad domain is `j>=2`, even `e>=6`.

## 3. Exact counterexample to a fixed left/right sign gauge

The earlier target asserted that fixed diagonal sign matrices on the left
and right make every entry of (7) positive.  This is false on a genuinely
regular segment of the actual `B=7` chain.  Take `(j,e)=(2,12)`.  The two
triples are `(10,11,12)` and `(8,9,10)`; neither contains the unique
unselected central mode `B=7`.

For rows `0,2` and columns `0,9`, exact arithmetic gives

```text
P_00 =  12547224777895869728281/16824508289555805,
P_09 =  23841860456230249047/3261608046790765,
P_20 = -115355930560/8565257169,
P_29 =  41442400/304983417.                         (8)
```

Their sign-cycle product is

```text
P_00 P_09 P_20 P_29
= -19068273907923381953327847511717678795272842294652929853440
  /1911302905119579633133287949880935872597664420803 < 0.       (9)
```

Every left/right diagonal sign gauge multiplies each row sign and each
column sign twice in a `2 x 2` cycle, so the sign of (9) is gauge invariant.
An entrywise positive matrix has every such cycle positive.  Hence:

> There are no left and right diagonal sign gauges, fixed or
> parameter-dependent, that make the regular-chain matrix `P_(2,12)`
> entrywise positive.

This disproves the proposed two-step signed-positivity theorem more strongly
than a failure of one particular coefficient certificate.

## 4. Remaining viable direction

With the corrected indices, finite exact diagnostics show that products of
three consecutive regular steps have a stable outer-product sign pattern on
the tested points:

```text
left =(-,+,+,-,+,-,+,-,-,-),
right=(+,+,+,+,-,-,-,-,-,+).
```

This is only a candidate, not a theorem.  It must be proved symbolically on
the actual integer parameter domain and then checked against the top cap,
the unique eight-dimensional central defect, and the bottom closure.  In
particular, no three-step positivity claim is used in the current T2 ledger.

## 5. Reproducer

`computations/t2_twostep_signed_positivity.py` performs the corrected raw
solve checks and verifies every rational number in (8)--(9).  It is an exact
counterexample certificate; it contains no floating-point or finite-sample
step in the disproof.
