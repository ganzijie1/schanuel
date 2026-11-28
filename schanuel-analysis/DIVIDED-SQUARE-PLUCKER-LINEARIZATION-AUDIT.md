# Integral divided-square linearization of a Pluecker state

Date: 2026-11-27

## 1. The universal construction

Let `F=Z^d`, `V=Z^r`, and let `A,B:F->V` be integral linear maps.  The
quadratic Pluecker map

```text
Q(c)=A(c) wedge B(c) in Lambda^2 V                       (1.1)
```

is not linear on `F`.  It has, however, a canonical integral linearization
on the divided square `Gamma^2 F`, whose based generators are

```text
gamma_2(e_i)                  (0<=i<d),
e_i e_j                       (0<=i<j<d).                (1.2)
```

Define `L_(A,B):Gamma^2 F -> Lambda^2 V` by

```text
gamma_2(e_i) |-> A e_i wedge B e_i,
e_i e_j      |-> A e_i wedge B e_j + A e_j wedge B e_i. (1.3)
```

If

```text
gamma_2(c)=sum_i c_i^2 gamma_2(e_i)
           +sum_(i<j)c_i c_j e_i e_j,                   (1.4)
```

then direct bilinear expansion gives the exact identity

```text
L_(A,B)(gamma_2(c))=A(c) wedge B(c).                     (1.5)
```

No factor `1/2` and no localization occurs.  Formula (1.3) is the smallest
based universal repair of the raw-source type error when both vector states
depend on one coefficient vector.  For two independent sources `F_1,F_2`,
the corresponding linearization is the ordinary tensor product
`F_1 tensor F_2 -> Lambda^2 V`.

## 2. Metric and scaling

Let `H>0` be a Gram on `Lambda^2 V`.  Then

```text
G_Gamma=L_(A,B)^T H L_(A,B)                              (2.1)
```

is a positive semidefinite quadratic Gram on `Gamma^2 F`, and

```text
gamma_2(c)^T G_Gamma gamma_2(c)
 = ||A(c) wedge B(c)||_H^2.                              (2.2)
```

Under `c->tc`, the divided-square coordinate scales by `t^2`, so (2.2)
scales by `t^4`.  This resolves the degree mismatch identified in the
growing weighted assembly audit: the quartic energy was incompatible with
a Gram on `F`, but is exactly quadratic on `Gamma^2 F`.

The Gram in (2.1) is positive definite only if `L_(A,B)` is injective.  In
general one must add a transverse observation `C` satisfying

```text
ker L_(A,B) intersect ker C=0,
G_full=G_Gamma+C^T C>0.                                 (2.3)
```

Thus divided-square linearization fixes the object type but does not hide
the kernel-positive complement obligation.

## 3. Integral size ledger

The ranks are

```text
rank Gamma^2 F=d(d+1)/2,
rank Lambda^2 V=r(r-1)/2.                               (3.1)
```

If `|A_ij|<=H_A` and `|B_ij|<=H_B`, every coefficient of (1.3) is a sum of
at most two `2x2` products, so

```text
max |L_(A,B)| <= 4 H_A H_B.                             (3.2)
```

Consequently

```text
log(1+max|L|)=O(log(1+H_A)+log(1+H_B)),                 (3.3)
```

with no new denominator.  Rank growth is real and must be charged; the
coefficient height is only additive in the two vector-state heights.

## 4. Application boundary for T2/T4

The existing seven-layer state already lives in `Lambda^2 Q^10`.  If the
actual two vector-state maps from a based coefficient lattice are emitted as
integral `A_q,B_q`, equations (1.3)--(2.3) provide the previously missing
linearized exterior source and its canonical visible Gram.  The remaining
same-object fields are then:

```text
1. the actual based maps A_q,B_q on the selected Roy/T2 source;
2. an integral comparison from the T4 source to Gamma^2 F_q;
3. a positive transverse complement on ker L_(A_q,B_q);
4. target/evaluation/filtration intertwiners;
5. subcritical rank, determinant, cross-loss and owner ledgers.          (4.1)
```

This note does not assert that the currently displayed raw T2 record emits
`A_q,B_q`, nor that the T4 source injects into the divided square.  It proves
that once those linear vector-state maps are supplied, the Pluecker
linearization itself is canonical, integral and denominator-free.

## 5. Status

```text
integral Gamma^2 Pluecker linearization                  PROVED;
no division by two / no localization                     PROVED;
quartic raw scaling becomes quadratic Gamma^2 Gram       PROVED;
kernel-positive complement criterion                     PROVED;
actual T2 vector-state maps A_q,B_q                        OPEN;
actual T4 -> Gamma^2 source comparison                     OPEN;
positive transverse complement with subcritical cost      OPEN;
Gate I / Schanuel                                         OPEN;
Masullo 940-page material                    EXCLUDED_FALSE_PROOF.
```

Run

```powershell
python computations/check_divided_square_plucker_linearization.py
```

for exact symbolic and random integral identities.
