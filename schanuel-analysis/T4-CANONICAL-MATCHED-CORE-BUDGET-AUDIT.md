# Canonical matched-core finite-owner and budget audit

Date: 2026-11-26

## 1. Verdict

For the canonical relative core

```text
P:       Z^n --phi_q-->   Z^m,
A_core:  Z^n --3phi_q-->  Z^m,
F_1=I_n,                 F_0=3I_m,
```

the exact integral correction is

```text
H_0(Cone(F))=(Z/3Z)^m,       H_i(Cone(F))=0 (i>0),       (1.1)
m_B=4q+8,                    m_R=4q+9.                    (1.2)
```

The R value includes the one zero halo needed for simultaneous labelled
evaluation and adjacent-window naturality.  The four relevant invariants are
different:

```text
annihilator / largest Smith factor       3,
torsion exponent                         3,
zeroth Fitting generator / total order   3^m,
cyclic evaluation image                  Z/3Z.             (1.3)
```

Therefore the matched core costs one `3` only to a denominator/exponent
consumer, or to the already identified cyclic constant consumer after its
kernel has been proved invisible.  A determinant, covolume, determinant-line
torsion, or `Fitt_0` consumer sees `3^m`.  It is incorrect to enter `3` for
such a consumer merely because every Smith factor divides three.

## 2. Exact Smith, Fitting and evaluation data

The cone differential ending in degree zero is

```text
D_1=[3phi_q | 3I_m].                                  (2.1)
```

The identity block shows directly that its Smith form is `3I_m`; the unit
block in the preceding cone differential kills all positive homology.  Hence

```text
Fitt_0(H_0(Cone(F)))=(3^m),
Ann(H_0(Cone(F)))=(3),
|H_0(Cone(F))|=3^m.                                  (2.2)
```

Let `epsilon` be the emitted target evaluation row.  It has a primitive
constant coordinate, and all boundaries of `A_core` are divisible by three.
Thus reduction modulo three gives a surjection

```text
bar(epsilon):(Z/3Z)^m -> Z/3Z,                       (2.3)
ker bar(epsilon)=(Z/3Z)^(m-1).                       (2.4)
```

On the actual finite packet this reduction is the same `E`-coordinate
consumer `chi` used to prove `im(Phi_actual) intersect Z E=3Z E`: the
coefficient-evaluation row has weights `3^t`, so modulo three only its
primitive `t=0` constant coordinate survives.  This identifies the image in
(2.3), not the kernel in (2.4), with the existing order-three constant
consumer.

For the two faces combined before charging, put

```text
T_core=T_B direct-sum T_R=(Z/3Z)^(8q+17).             (2.5)
```

The single map to the common constant consumer has image `Z/3Z` and kernel

```text
ker(bar(epsilon)_B+bar(epsilon)_R)
  =(Z/3Z)^(8q+16).                                   (2.6)
```

Separate maps to two abstract copies of `Z/3Z` would not prove (2.6) is
invisible and would not instantiate BIR-7.  The consumer must be the actual
single `Z/a_N Z` attached to the same endpoint.

## 3. Which invariant each existing ledger needs

| downstream consumer | exact matched-core datum | logarithmic cost |
|---|---:|---:|
| common inverse denominator, coefficient height, integral nullhomotopy exponent | largest Smith factor `3` | `log 3` |
| full lattice index, cone torsion, determinant/covolume, `Fitt_0` | order `3^m` | `m log 3` |
| final CommonRoy constant-line finite divisor, conditional on exact factorization through the actual consumer | `|im bar(epsilon)|=3` | `log 3` |
| residual determinant kernel after extracting that cyclic image | order `3^(m-1)` | `(m-1) log 3` |
| operator norm of the scalar inverse on a block direct sum | `||3^(-1)I||=1/3` | `log 3` |
| determinant norm of that same scalar inverse | `|det(3^(-1)I_m)|=3^(-m)` | `m log 3` |

This is the required interface distinction.  `HASSE-SMITH-FINITE-BUDGET.md`
and the Bockstein part of `CRC-BASED-INTEGRAL-RELATION-CANCELLATION.md` use an
exponent only after an exact map to the cyclic certificate obstruction is
given.  `LOCAL-FITTING-SMITH-BUDGET.md` and any determinant-line or covolume
calculation use the sum of local Smith valuations, hence all `m` copies.

## 4. Exact asymptotic margin

Use the current parameters

```text
q <= N^(6/5),             u=27/20.                   (4.1)
```

The exponent gap is exactly

```text
u-6/5 = 27/20-24/20 = 3/20.                         (4.2)
```

Consequently the worst honest full-order charges satisfy

```text
B:   log |T_B| <= (4N^(6/5)+8) log 3,
R:   log |T_R| <= (4N^(6/5)+9) log 3,
B+R: log |T_core| <= (8N^(6/5)+17) log 3.            (4.3)
```

After division by the available `N^u` scale, the combined bound is

```text
log |T_core| / N^(27/20)
 <= 8 log(3) N^(-3/20)+17 log(3) N^(-27/20) -> 0.    (4.4)
```

Thus even the noncompressed determinant/Fitting charge is subcritical, with
exact exponent margin `3/20`.  Extracting the already-owned cyclic image
changes `17` to `16`; it does not improve the leading exponent.  For a
literal coefficient-one comparison with the budget `N^(27/20)`, the
continuous upper bounds in (4.3) are at most that budget for all

```text
N >= 19,323  (B),
N >= 19,324  (R),
N >= 1,962,893 (B+R).                               (4.5)
```

These finite thresholds are only a calibration.  The proof-relevant result
is the uniform little-oh estimate (4.4), not a claim that its coefficient is
small at the initial windows.

## 5. Unique-owner and duplication audit

There are three distinct object keys and they must not be merged by the
shared prime `3` alone.

1. **Actual constant owner.**  The finite actual endpoint has the oriented
   constant-line generator `a=3` and consumer `chi:coker(Phi_actual)->Z/3Z`.
   This is the existing CommonRoy prototype charge.
2. **Matched-core denominator owner.**  The rational comparison uses one
   block-diagonal denominator `3`.  Its maximum-denominator/height cost is
   one `log 3`, not one copy per target coordinate.  It is a map-height
   owner, not automatically a finite-divisor owner.
3. **Matched-core determinant-kernel owner.**  If the comparison cone is
   retained in a determinant or covolume calculation, its full relative
   index is `3^(8q+17)` for B+R.  Factoring the same `chi` image removes at
   most the already-owned factor `3` and leaves `3^(8q+16)`.

Accordingly:

```text
wrong:  charge 3^(8q+17) and then charge the same chi-image 3 again;
wrong:  replace 3^(8q+17) by 3 because chi is surjective;
right:  full determinant model = existing chi factor 3
                                times residual kernel 3^(8q+16),
        unless a signed determinant-line trivialization proves the kernel
        invisible;
right:  cyclic CommonRoy model = charge the existing factor 3 only,
        but only after the exact same-object BIR-7/ICBR-6 factorization and
        kernel-invisibility theorem has been emitted.                    (5.1)
```

The many other 3-primary factors in `coker(Phi_actual)` are not currently
independent CommonRoy charges: that certificate reads the positive generator
`a_N` of the primitive constant line, not the order of the whole cokernel.
Conversely, their presence does not cancel the matched-core determinant
kernel.  No existing theorem identifies that kernel with a signed exact
common block.

The current owner status is therefore:

```text
cyclic image overlap with the finite a=3 prototype       IDENTIFIED;
no-double-charge rule for that image                      PROVED conditionally
                                                         on same-object use;
residual (Z/3)^(8q+16) determinant-kernel cancellation   OPEN;
all-window arbitrary-relation BIR-7 / FINITE-OWNER       OPEN.            (5.2)
```

This audit does not close `FINITE-OWNER`, CommonRoyCertificate, Gate I, or
Schanuel.  It does show that retaining the full matched core would not break
the current exponent budget; the unresolved issue is semantic ownership and
same-object determinant cancellation, not the `3/20` asymptotic margin.

## 6. Verification

Run

```text
python computations/t4_canonical_matched_core_budget_audit.py
```

The checker reconstructs the emitted B/R cores for `q=1,2`, verifies the
Smith/Fitting/order data, proves that reduction of the actual evaluation row
has one-dimensional image and `(m-1)`-dimensional kernel, checks the combined
counts, and verifies all rational exponent and threshold formulas.  It emits
`T4_CANONICAL_MATCHED_CORE_BUDGET_AUDIT=PASS`.
