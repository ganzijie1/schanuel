# T4 cyclic endpoint kernel: exact last-coordinate residual

Date: 2026-11-27

## 0. Verdict

The cyclic kernel in the endpoint truncation sequence has a completely
explicit one-dimensional owner.  If

```text
J_E(T)={z in Z_p : z e_T belongs to C_E(T+1)},
```

then

```text
J_E(T)=p^alpha_E(T) Z_p,
K_T=J_(E_+)(T)/J_(E_-)(T),
length(K_T)=alpha_(E_-)(T)-alpha_(E_+)(T).          (0.1)
```

Thus the desired gain is the valuation of a ratio of two actual last-coordinate
residual ideals, rather than an exponent of the full endpoint quotient.  Dually,
`alpha_E(T)` is the denominator depth of the leading-coefficient functional on
the finite Hasse-integer-valued polynomial lattice.

The tempting stronger statement under the same half-rank hypothesis is

```text
A! C_(E_+)(T+1) subset C_(E_-)(T+1).               (0.2)
```

Equivalently, the entire endpoint quotient, and hence its cyclic kernel, would
be killed by `A!`.  It would imply the previously proposed alternative bound

```text
length(K_T)<=v_p(A!).                               (0.3)
```

Both statements are false.  Already under exact half rank,
`(A,B,T,p)=(3,15,30,5)` has full-quotient exponent one and cyclic-kernel gain
one, while `v_5(A!)=0`.  The smaller `(1,4,7)` example shows a still larger
failure once half rank is removed.

```text
ENDPOINT_RESIDUAL_IDEAL_FORMULA:                    PROVED
CYCLIC_KERNEL_AS_RESIDUAL_IDEAL_QUOTIENT:           PROVED
DUAL_LEADING_COEFFICIENT_FORMULA:                   PROVED
HALFRANK_FULL_ENDPOINT_QUOTIENT_FACTORIAL_BOUND:    FALSE
HALFRANK_CYCLIC_KERNEL_FACTORIAL_BOUND:              FALSE
BOUNDED_FACTORIAL_SCAN_AS_PROOF:                    INVALIDATED
FACTORIAL_BOUND_WITHOUT_HALFRANK:                   FALSE
SATURATED_LAYER_EXCHANGE_LOG_BOUND:                 OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. The last-coordinate residual ideal

Let `H_E(k)` be the `k`-row Hasse matrix and

```text
C_E(k)=im(H_E(k):Z_p^(q|E|)->Z_p^k).
```

Deleting the last coordinate maps `C_E(T+1)` onto `C_E(T)`.  Therefore its
kernel is an ideal on the last-coordinate line:

```text
ker(C_E(T+1)->C_E(T))=J_E(T)e_T.                    (1.1)
```

The exact sequence

```text
0 -> J_E(T)e_T -> C_E(T+1) -> C_E(T) -> 0           (1.2)
```

and the ambient exact sequence for `Z_p^(T+1)->Z_p^T` give

```text
[Z_p:J_E(T)]
 =[Z_p^(T+1):C_E(T+1)]/[Z_p^T:C_E(T)]
 =p^(D_E(T+1)-D_E(T)).                              (1.3)
```

Since every nonzero ideal of `Z_p` is principal, (1.3) proves

```text
J_E(T)=p^alpha_E(T)Z_p.                              (1.4)
```

For `E_-={0,...,B-1}` and `E_+=E_- union {B}`, inclusion of column lattices
gives `J_(E_-)(T) subset J_(E_+)(T)`.  The kernel of
`Q_(T+1)->Q_T` is precisely the quotient of these two intersections with the
last-coordinate line, proving (0.1).  This is also the exact Schur-complement
residual: after any saturated elimination of the first `T` coordinates,
`p^alpha_E(T)` is the content of the remaining scalar row.

## 2. Dual leading-coefficient formula

Let

```text
P_E(T)={f in Q_p[X] : deg f<=T and
         f^[i](a) in Z_p for a in E, 0<=i<q}.       (2.1)
```

Coefficient pairing identifies `P_E(T)` with the dual lattice `C_E(T+1)^*`.
Pairing `z e_T` with a coefficient vector extracts `z [X^T]f`.  Consequently
(1.4) is equivalent to

```text
p^alpha_E(T)[X^T]f in Z_p for every f in P_E(T),   (2.2)
```

with `alpha_E(T)` minimal.  The endpoint gain is therefore the change in the
denominator ideal of one and the same leading-coefficient functional when the
new node is imposed.  This dual formula concerns the cyclic kernel; the full
endpoint quotient instead controls every endpoint Hasse functional.

## 3. The factorial shortcut fails even at half rank

The full quotient exponent is the least `e` such that

```text
p^e C_(E_+)(T+1) subset C_(E_-)(T+1),              (3.1)
```

or, dually,

```text
f in P_(E_-)(T) => p^e f^[i](B) in Z_p
                    for every 0<=i<=A.              (3.2)
```

Thus (0.2) is equivalent to the finite Hermite-extension assertion

```text
f^[j](a) integral for 0<=a<B and 0<=j<=A,
deg f<=T, A+1>=2 ceil(T/B)
 => A! f^[i](B) integral for 0<=i<=A.               (3.3)
```

A sufficient strengthening would say that every ordinary derivative
`f^(i)(B)` is integral: since `f^[i]=f^(i)/i!` and `i!` divides `A!`, it implies
(3.3).  The following counterexample disproves both assertions.

Take

```text
(A,B,T,p,q)=(3,15,30,5,4),
q=2 ceil(T/B).                                      (3.4)
```

Exact Hermite reduction of the old column lattice gives a unique endpoint
coordinate with a 5-denominator, in degree row `30` and endpoint Hasse order
`3`:

```text
-82317359770974581073629/5.                         (3.5)
```

Hence the full endpoint quotient has 5-primary exponent at least one.  The
four exact Smith lengths are

```text
D_-(30)=20, D_-(31)=25,
D_+(30)=20, D_+(31)=24.                             (3.6)
```

Therefore

```text
alpha_-=5, alpha_+=4, length(K_T)=1>v_5(3!)=0.      (3.7)
```

This refutes not only the full-quotient shortcut (0.2), but also the weaker
cyclic-kernel factorial alternative (0.3).  It does not refute the logarithmic
target: here the factorial baseline is zero and `ceil(log_5 30)=3`.

### 3.1 Why the earlier finite scan was misleading

The exact checker also exhausts the smaller range

```text
1<=A<=9, 2<=B<=7, 2<=T<=25,
A+1>=2 ceil(T/B),                                   (3.4)
```

and verifies over `Q` that every denominator there divides `A!`.  The first
failure only appears later, at `B=15`.  This is an explicit demonstration that
the previous bounded scan could not support promotion of the factorial
alternative to a theorem.

## 4. Why half rank cannot be dropped

Take

```text
(A,B,T,q)=(1,4,7,2),  qB=8,  T>qB/2.               (4.1)
```

Exact column Hermite reduction of the old nodes `{0,1,2,3}` gives, in the
last coordinate of the old lattice basis,

```text
endpoint order 0: -536/3,
endpoint order 1: -2056/9.                          (4.2)
```

Therefore the endpoint quotient has 3-primary exponent at least two, whereas
`v_3(A!)=0`.  Independent Smith lengths are

```text
D_-(7)=1, D_-(8)=4, D_+(7)=1, D_+(8)=2,            (4.3)
```

so the actual cyclic-kernel gain is also two.  This proves that both the full
quotient factorial bound and the kernel factorial bound fail without the
half-rank hypothesis.

## 5. Remaining proof obligation

The surviving route is the original logarithmic residual-ideal ratio bound:

construct a baseline subideal and charge the remaining quotient to at most one
layer per `p`-power scale.

The exact last-coordinate formula eliminates the oversized torsion elsewhere
in the endpoint quotient from that route.  The factorial shortcut is closed by
the exact half-rank counterexample (3.4)--(3.7).

## 6. Reproduction

Run:

```powershell
python computations/check_t4_cyclic_endpoint_kernel_last_coordinate.py
```
