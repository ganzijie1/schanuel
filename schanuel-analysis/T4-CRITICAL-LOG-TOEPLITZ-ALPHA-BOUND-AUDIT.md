# T4 critical log-Toeplitz old residual depth

Date: 2026-11-27

## 0. Verdict

Put `q=A+1`, `T=B+q-1`, and let `alpha_B(T)` be the old last-coordinate
residual depth for the nodes `0,...,B-1`.  The already proved first-tail
formula is

```text
alpha_(B+1)(T)=min(alpha_B(T),v_p(T!/q!)).          (0.1)
```

The critical endpoint gain therefore vanishes once

```text
alpha_B(T)<=v_p(T!/q!).                             (0.2)
```

Two elementary ranges already prove (0.2):

```text
p>T, for every B,q>=2;
B=2, for every q>=2 and every prime p.              (0.3)
```

For general `B`, (0.2) is exactly equivalent to a missing-corner mixed
difference integrality statement:

```text
f^[i](a) in Z_p  (0<=a<B, 0<=i<q), deg(f)<=B+q-1
 => Delta^(B-1) f^[q](0) in Z_p.                   (0.4)
```

The general statement (0.4) is now proved by exact difference induction.
Set `g=Delta f`.  Its jets below `q` are integral at the first `B-1` nodes,
and `deg(g)<=(B-1)+q-1`; induction closes at the determinant-one case
`B=2`, without ever descending to the false one-node statement.  Expanding
the base identity after applying `Delta^(B-2)` gives an integer Bezout
certificate in the original Hasse columns.

A low-memory DVR saturation scan also checks (0.2) for all

```text
2<=B<=20, 2<=q<=10, p in {2,3,5,7},               (0.5)
```

namely 684 primewise instances.  It is now a consistency check for the
theorem, not its basis.  The general critical layer is closed, while the
noncritical SaturatedLayerExchange gate remains open.

```text
CRITICAL_ALPHA_TO_MIXED_DIFFERENCE_EQUIVALENCE:     PROVED
CRITICAL_ZERO_GAIN_FOR_P_GREATER_THAN_T:            PROVED
CRITICAL_ZERO_GAIN_FOR_TWO_NODES:                   PROVED
GENERAL_CRITICAL_MIXED_DIFFERENCE_INTEGRALITY:      PROVED_BY_DELTA_INDUCTION
CRITICAL_ALPHA_684_INSTANCE_DVR_SCAN:               PASS_CONSISTENCY_CHECK
GENERAL_CRITICAL_ENDPOINT_GAIN_ZERO:                PROVED
SATURATED_LAYER_EXCHANGE_LOG_BOUND:                 OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. Exact reduction to one mixed difference

Let

```text
P_B(T)={f in Q_p[X]: deg(f)<=T and
         f^[i](a) in Z_p for 0<=a<B, 0<=i<q}.
```

The last-coordinate duality already proved for the cyclic endpoint kernel
says that `alpha_B(T)` is the least integer `e` for which

```text
p^e [X^T]f in Z_p for every f in P_B(T).            (1.1)
```

For `T=B+q-1`, the polynomial `f^[q]` has degree at most `B-1`.  Hence its
top finite difference is constant and

```text
Delta^(B-1) f^[q](0)
 =(B-1)! binom(T,q)[X^T]f
 =(T!/q!)[X^T]f.                                   (1.2)
```

Thus (0.2) is equivalent to (0.4).  On the primal log-Toeplitz side, (1.2)
is equivalently the lattice membership

```text
(z^T/q!) mod z^(T+1) belongs to
 sum_(0<=m<B,0<=i<q) Z_p z^m log(1+z)^i/i!.        (1.3)
```

After restoring the common last-row factor `T!`, (1.3) is precisely
`(T!/q!)e_T` in the old integral Hasse column lattice.  This is a same-owner
equivalence; it does not replace the actual Hasse lattice by an ambient
ordinary-derivative lattice.

## 2. The range `p>T`

If `p>T`, the nodes `0,...,B-1` are distinct modulo `p`, because `B<=T`.
The transpose of the Hasse matrix sends a polynomial of degree at most `T`
to its Hasse jets of orders below `q` at those nodes.  A polynomial in its
kernel modulo `p` is divisible by

```text
prod_(a=0)^(B-1) (X-a)^q,                           (2.1)
```

whose degree is `Bq`.  Since

```text
Bq-(B+q-1)=(B-1)(q-1)>0,                            (2.2)
```

the kernel is zero.  The Hasse matrix has full row rank modulo `p`, so every
Smith invariant, in particular the last one, is a `p`-adic unit.  Therefore
`alpha_B(T)=0`.  Also `v_p(T!/q!)=0`, proving (0.2) and zero endpoint gain.

## 3. The complete two-node boundary

Let `B=2`, so `T=q+1`.  For `f in P_2(T)`, write

```text
f(X)=g(X)+c_q X^q+c_(q+1)X^(q+1),                  (3.1)
```

where `g in Z_p[X]`: this follows from the order-`<q` Hasse jets at zero.
The order-zero and order-one Hasse jets at one, after subtracting the
integral contributions of `g`, give

```text
u_0=c_q+c_(q+1) in Z_p,
u_1=q c_q+(q+1)c_(q+1) in Z_p.                     (3.2)
```

Consequently

```text
c_(q+1)=u_1-q u_0 in Z_p.                          (3.3)
```

Thus `alpha_2(q+1)=0` at every prime.  Formula (0.1) then gives zero critical
endpoint gain.  This proof uses only actual available Hasse jets and is
uniform in `q`.

## 4. Exact general difference induction

Let `g=Delta f`.  Translation commutes with Hasse differentiation, so

```text
g^[i](a)=f^[i](a+1)-f^[i](a) in Z_p
```

for `0<=a<B-1`, `i<q`, and `deg(g)<=T-1=(B-1)+q-1`.  The assertion for
`B-1` applied to `g` is exactly the assertion for `B` applied to `f`.
The induction starts at `B=2`, where Section 3 gives the integral identity;
it does not descend to `B=1`.

More explicitly, apply the two-node identity to `h=Delta^(B-2)f` and expand
every difference by binomial coefficients.  This writes
`Delta^(B-1)f^[q](0)` as an integer combination of the available jets.
Evaluating on monomials gives an integer Hasse-column certificate with last
coordinate `T!/q!`.  See
`T4-CRITICAL-MISSING-CORNER-INDUCTION-AUDIT.md` for the full formula.

## 5. Exact scan, and what it does not prove

The checker uses sequential DVR row saturation.  At each new degree it
reduces the Hasse row by a unit-pivot basis, takes the exact common
`p`-content of the residual, divides by it, and continues at rigorously
retained precision.  It checks

```text
alpha_B(B+q-1)<=v_p((B+q-1)!/q!)                  (5.1)
```

in all 684 instances (0.5).  Selected instances are cross-checked against
integer Smith normal form.  The scan also verifies the exact first-tail
minimum formula, hence zero gain, on representative cases.

The finite range is no longer used to establish (0.4), which follows
uniformly from Section 4.  It independently checks the certificate's DVR
consequence.  It does not establish the noncritical logarithmic exchange
bound, where several tail rows survive at once.

## 6. Reproduction

Run:

```powershell
python computations/check_t4_critical_log_toeplitz_alpha_bound.py
```
