# Matched-core determinant-kernel invisibility audit

Date: 2026-11-26

## 1. Verdict

The residual group

```text
ker(epsilon_B+epsilon_R)=(Z/3Z)^(8q+16)              (1.1)
```

is numerically subcritical but is not presently trivialized in the
determinant line and is not proved invisible to the final same-object
consumer.  These are distinct statements:

```text
budget statement:   (8q+16)log 3=o(N^(27/20))        PROVED;
semantic statement: the same kernel is killed by the
                    actual final consumer             OPEN;
determinant statement: its torsion line is canonically
                       trivial                         FALSE from current data.
```

There is, however, a sharper canonical B/R relation.  On matched cores, R is
exactly B plus the natural zero target halo.  Therefore a hypothetical
global assembly placing R and B in opposite determinant parity would cancel
all common labelled factors and leave one halo factor `3`.  No current
supplier proves that opposite-parity placement.  Signs in a differential do
not by themselves invert a torsion determinant.

## 2. Canonical B/R exact sequence

Put `m=4q+8`.  In the emitted labelled bases,

```text
P_B: Z^(6(q+1)) --phi_q--> Z^m,
P_R: Z^(6(q+1)) --(phi_q,0)--> Z^m direct-sum Z{halo}, (2.1)
```

and the actual matched cores replace each displayed differential by three
times itself.  The cleared maps are `F1=I` and `F0=3I`.  Thus their cone
torsion groups satisfy the canonical label-defined sequence

```text
0 -> T_B -> T_R -> F_3{halo} -> 0,                  (2.2)
T_B=(F_3)^m,       T_R=(F_3)^(m+1).                 (2.3)
```

The inclusion in (2.2) is the identity on every common target label.  It is
unimodular and window-natural.  The quotient is the R halo
`(q+2,0,0)`.  Its evaluation weight is `3^(q+2)`, hence zero modulo three.

Equation (2.2) is an exact comparison, not a trivialization.  It gives

```text
det_tor(T_R) = det_tor(T_B) tensor det_tor(F_3),     (2.4)
v_3(T_R)-v_3(T_B)=1.                                (2.5)
```

Consequently, if a future endpoint theorem proves that these two terms enter
the virtual determinant line with opposite parity, the common part cancels
canonically and precisely one determinant-visible halo factor remains.

## 3. Three ledgers that must remain separate

### 3.1 Direct-sum endpoint ledger

The currently justified joint object is the direct sum of the two relative
cones.  It has

```text
T_B direct-sum T_R=(F_3)^(8q+17).                   (3.1)
```

The single evaluation map has one-dimensional image, so

```text
0 -> K_eval -> T_B direct-sum T_R -> F_3 -> 0,
K_eval=(F_3)^(8q+16).                               (3.2)
```

This exact sequence identifies the already-owned cyclic factor; it does not
make `K_eval` determinant-trivial.  A determinant, Fitting ideal, covolume,
or torsion consumer still sees `3^(8q+16)` after the cyclic factor is removed.

### 3.2 Conditional signed determinant ledger

If, and only if, the complete signed endpoint supplies a virtual difference
`[T_R]-[T_B]`, (2.2) gives

```text
v_3(det_tor T_R/det_tor T_B)=1.                    (3.3)
```

This is much smaller than (3.2), but it is conditional on a cohomological
parity statement.  Multiplying a face map by `-1`, or using alternating
incidence signs to prove `d^2=0`, changes orientation by a unit.  It does not
change the positive `3`-adic valuation and does not establish (3.3).

The current complete finite totalization includes signed face maps, but the
matched B/R comparison cones have not been embedded as opposite-degree
summands of its determinant line.  The all-window complete signed global
matrix is also still open.  Therefore (3.3) is an available target theorem,
not a current cancellation theorem.

### 3.3 Cyclic CommonRoy consumer

Reduction of evaluation modulo three gives a surjection

```text
epsilon_bar:T_B direct-sum T_R -> F_3.              (3.4)
```

For a consumer defined solely by (3.4), `K_eval` is invisible by definition.
That is not enough for the proof assembly.  The required statement is that
(3.4) is the exact same map as the final
`chi:coker(Phi_N)->Z/a_N Z`, after every T4-to-T2 transport, and that the
finite determinant data used downstream factor through this same quotient.
No current all-window theorem supplies that factorization.  In particular,
a determinant-line consumer cannot be silently replaced by (3.4).

## 4. Pairings do not yet remove the kernel

The common-label identity gives a perfect pairing between the common B and R
`F_3` vector spaces.  It can identify their determinant lines.  It cannot
cancel two copies in an ordinary direct sum: a perfect pairing may show that
the order is a square, but `3^(2m)` is still nonunit.  Cancellation requires
one copy to occur with the inverse determinant exponent, equivalently an
actual shift/opposite K-theory sign in the consumer being used.

The halo sharpens the obstruction.  It is killed by evaluation modulo three,
but it remains a nonzero `F_3` torsion class and contributes one factor `3`
to a determinant ratio.  Thus even the strongest cancellation obtainable
from the currently visible B/R label pairing is not a unit determinant.

## 5. Consequence for the proof program

### 5.1 Minimal non-cancellation certificate

Already at `q=1`, the direct object has

```text
T_B direct-sum T_R=(F_3)^25,
im(epsilon_bar)=F_3,
ker(epsilon_bar)=(F_3)^24,  |ker|=3^24.             (5.1)
```

This is the smallest audited window and is a determinant certificate against
full direct-sum cancellation.  There is an even smaller conceptual witness:
the single R halo class has evaluation weight `27`, hence is zero under the
mod-three consumer, but its torsion determinant is `3`.  Thus one class alone
separates semantic evaluation invisibility from determinant triviality.

### 5.2 Next minimal supplier

The next determinant route is not another Smith or asymptotic estimate.  It
is a based, same-endpoint distinguished-triangle supplier exhibiting

```text
Cone(F_R) and Cone(F_B)[1]                           (5.2)
```

as the actual B/R summands of one complete signed endpoint, with the common
label identity as the connecting map.  It must preserve the R halo,
evaluation, and adjacent-window transition.  The shift `[1]` is essential:
without it the two determinant exponents have the same sign.  Such a supplier
would prove the conditional reduction to the halo factor `3`; it would not
remove that last factor.

The alternative cyclic route requires an exact all-window factorization from
the same endpoint torsion to the final
`chi:coker(Phi_N)->Z/a_N Z`.  That supplier must also state explicitly that
the downstream finite consumer uses only `chi`; determinant, Fitting, and
covolume consumers cannot use this compression.

The honest alternatives are now precise:

1. retain the full direct kernel and pay `(8q+16)log 3`, which is
   asymptotically affordable but still needs a same-object owner;
2. prove an opposite-parity determinant-line embedding of the B/R cones,
   reducing the correction to the one halo factor `3`;
3. prove that the final finite consumer factors exactly through (3.4), so the
   kernel is semantically irrelevant to that cyclic consumer, while keeping
   determinant/covolume ledgers separate.

None of these conclusions closes `FINITE-OWNER`, CommonRoyCertificate,
Gate I, or Schanuel's conjecture.

## 6. Verification

Run

```text
python computations/t4_matched_core_determinant_kernel_invisibility_audit.py
```

The checker reconstructs B and R matched cores for `q=1,...,6`, verifies
`R=B direct-sum halo`, checks the halo differential and evaluation modulo
three, proves the direct residual rank `8q+16`, and computes the conditional
signed-ratio valuation `1`.  It emits
`T4_MATCHED_CORE_DETERMINANT_KERNEL_INVISIBILITY_AUDIT=PASS` without asserting
the missing global parity or same-consumer factorization.
