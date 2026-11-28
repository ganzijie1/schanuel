# Actual R2 B3 direct-target relative-DROC audit

Date: 2026-11-27

## 1. Verdict

The literal mod-three condition requested for a direct `B3` target passes in
every scanned actual window `q=0,...,4`, but the original six coefficients
do **not** give a unimodular relative-DROC shear after that replacement.

On the current scalar Roy production object, two orbit directions act by

```text
Theta_1=mu_1 Theta,       Theta_2=mu_2 Theta,
(mu_1,mu_2)=(1,2).                                      (1.1)
```

Thus the genuine multiindex rows are

```text
B3=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)),
rho_(a,b)=mu_1^a mu_2^b Theta^(a+b).                   (1.2)
```

They are honest orbit rows, but on this existing one-function source their
rank is only three.  This is the previously proved scalar multiaxis collapse,
not the missing full-rank bivariate polydisc provider.

Attach (1.2) directly to the constant `K0` face through the actual six
conormal roles

```text
c=(3,-9,0,0,-3,9).                                    (1.3)
```

Let `R_q` be the resulting six-row source observation and replace the old
first six coefficient target rows by `R_q`, retaining all later actual rows.
For

```text
h=(1,2,-3,0,-2,2),
q_h=h-e_(0,0),                                         (1.4)
```

the exact scan gives

```text
q_h R_q in 3 Z^(source rank),       q=0,...,4.          (1.5)
```

This divisibility is structural: every entry of `R_q` contains the role
factor (1.3).  There is no mod-three obstruction in the tested direct-target
packet.

However the old source certificate `z_q` has direct `B3` image

```text
R_q z_q=(3,0,0,-42,-84,-168)^T,                        (1.6)
```

so its marked owner in the replaced target is

```text
E_B3=R_qz_q/3=(1,0,0,-14,-28,-56)^T.                  (1.7)
```

The original row is not normalized:

```text
h(E_B3)=-55,
q_h(E_B3)=-56.                                        (1.8)
```

Consequently, with `t_q=q_hR_q/3`,

```text
t_q z_q=-56,
det(I+z_qt_q)=-55,                                    (1.9)
```

in every scanned window.  The failure is already present at `q=0`.  It is
an owner-normalization obstruction after direct analytic attachment, not a
failure of (1.5).

No larger Roy jet packet is needed in this finite folded model.  The minimal
coefficient repair is

```text
h_*=(1,2,-3,0,-2,1)=h-e_(0,2).                        (1.10)
```

Since the `(0,2)` owner coordinate is `-56`, one has

```text
h_*(E_B3)=1,
(h_*-e_(0,0))(E_B3)=0.                                (1.11)
```

The repaired rows produce integral, prefix-compatible unimodular source and
target shears in all five scanned windows.  This is only a finite theorem for
the scalar-fold direct attachment (1.1); it is not the missing full-rank R2
polydisc comparison and is not promoted to arbitrary windows.

```text
DIRECT B3 TARGET MOD-3 CONDITION q=0..4               PASSES
ORIGINAL h DIRECT-TARGET OWNER NORMALIZATION           FAILS
EARLIEST FAILURE WINDOW                                q=0
ORIGINAL SOURCE-SHEAR DETERMINANT                      -55
MINIMAL COEFFICIENT REPAIR                             h-e_(0,2)
LARGER JET ORDER REQUIRED                              NO_IN_FOLDED_FINITE_MODEL
REPAIRED SOURCE SHEAR q=0..4                          UNIMODULAR
REPAIRED TARGET SHEAR q=0..4                          UNIMODULAR
REPAIRED SHEAR PREFIX COMPATIBILITY                    PROVED_FOR_SCAN
FULL-RANK BIVARIATE R2 PROVIDER ON ACTUAL SOURCE       NOT_CONSTRUCTED
ARBITRARY-WINDOW DIRECT-B3 DROC                        OPEN
SCHANUEL_PROVED                                        FALSE
```

## 2. Typed direct attachment

The raw one-axis production value on a label `(s,m,k)` is the exact function
checked by `direct_column_value`.  At the selected integral node
`U=3`, colour zero, its `n`th orbit value is

```text
v_n(s,m,k)=direct_column_value((s,m,k),3,0,n).          (2.1)
```

Formula (1.2) therefore gives

```text
R_raw[(a,b),(s,m,k)]=mu_1^a mu_2^b v_(a+b)(s,m,k).     (2.2)
```

For every production label, tensor (2.2) with the six-role row (1.3), place
it on the constant `K0` source block and put zero on the other eight `K0`
blocks and the four-face source summand.  This defines `R_q` without changing
or reinterpreting any old coefficient target row.

The replacement endpoint is

```text
Mhat_q=[R_q; rows 6,... of M_q].                       (2.3)
```

Because `M_qz_q=3e_0` and rows `1,...` vanish on `z_q`, (1.6) implies

```text
Mhat_q z_q=3 Ehat_B3,                                 (2.4)
```

where `Ehat_B3` is (1.7) followed by zeros.  Its first coordinate is one, so
it is primitive.  Relative DROC must use this transported marked owner; using
the old coordinate vector `e_0` after replacing the target rows would be a
second type error.

The raw six-row packet has rank three for every scanned `q`.  Hence this
construction tests the only multiaxis orbit attachment already typed on the
current scalar source.  A full-rank bivariate `B3` packet requires the
four-degree coefficient lattice and an actual based map into (2.3); that map
is not inferred from this scan.

## 3. Original row: divisibility without unimodularity

For the original `h`, exact correction ledgers for `t_q=q_hR_q/3` are

| `q` | nonzero entries | max coefficient | `l1` norm | `t_qz_q` |
|---:|---:|---:|---:|---:|
| 0 | 20 | 72 | 512 | -56 |
| 1 | 40 | 216 | 2048 | -56 |
| 2 | 60 | 648 | 6656 | -56 |
| 3 | 80 | 1944 | 20480 | -56 |
| 4 | 100 | 5832 | 61952 | -56 |

All entries are integral.  Old labelled coordinates are unchanged when the
window grows, so these rows are prefix compatible as rows.  Nevertheless
the determinant lemma gives `det(I+z_qt_q)=1+t_qz_q=-55`; this is not an
integer automorphism.  Divisibility alone cannot replace the hypotheses
`Mhat z=3E` and `q_hE=0` in the relative-DROC theorem.

## 4. Minimal normalized repair

Keeping the zero-order coefficient equal to one, a correction supported on
the three second-order rows must solve

```text
-14 delta_(2,0)-28 delta_(1,1)-56 delta_(0,2)=56.     (4.1)
```

Any solution is nonzero, hence has coefficient `l1` norm at least one.
The choice `delta_(0,2)=-1` attains that lower bound and gives (1.10).

Put

```text
q_*=h_*-e_(0,0),       t_*q=q_*R_q/3.                 (4.2)
```

Then `q_*E_B3=t_*q z_q=0`, and

```text
P_q=I+Ehat_B3 q_*,       S_q=I+z_q t_*q               (4.3)
```

have determinant one, fix the marked owner/certificate and satisfy

```text
P_q Mhat_q=Mhat_q S_q.                                (4.4)
```

The repaired source-row ledgers are

| `q` | nonzero entries | max coefficient | `l1` norm |
|---:|---:|---:|---:|
| 0 | 12 | 36 | 160 |
| 1 | 24 | 108 | 640 |
| 2 | 36 | 324 | 2080 |
| 3 | 48 | 972 | 6400 |
| 4 | 60 | 2916 | 19360 |

The semantic rows are strictly nested under the actual window inclusions.
These finite heights are reported exactly.  No all-window or asymptotic
height theorem is claimed here.

## 5. Exact checker

Run

```powershell
python computations/check_t4_actual_r2_b3_direct_target_relative_droc.py
```

The checker constructs the six orbit rows without materializing square
shear matrices, scans `q=0,...,4`, verifies (1.5)--(1.11), checks both ledger
tables and prefix compatibility, and proves the repaired intertwining by the
rank-one matrix identity.
