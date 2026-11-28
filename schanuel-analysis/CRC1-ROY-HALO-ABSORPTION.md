# CRC-1 Roy halo absorption at the current Waldschmidt scale

Date: 2026-11-26

## 1. Exact analytic theorem

Use the current parameter tuple

```text
(t0,t1,s0,s1,u)=(6/5,3/5,32/25,33/50,27/20).
```

Let `c>0` and let `f_N` be holomorphic on

```text
|z| <= 1+c N^s1
```

with

```text
sup |f_N(z)| <= exp(-2 N^u).                              (1.1)
```

Fix `C>0`.  For every grid node `z_m` satisfying

```text
|z_m| <= c N^s1
```

and every integer `0<=k<=C N^s0`, one has, for all sufficiently large
`N=N_0(C,c)`,

```text
|f_N^(k)(z_m)| <= exp(-N^u).                              (1.2)
```

Indeed the closed unit disk about `z_m` lies in the disk of (1.1).  Cauchy's
estimate gives

```text
|f_N^(k)(z_m)| <= k! exp(-2 N^u).
```

For `k<=C N^s0`,

```text
log(k!) <= k log(max(1,k))
        <= C N^s0 (log(max(1,C))+s0 log N)
        =o(N^u),                                           (1.3)
```

because

```text
u-s0=27/20-32/25=7/100>0.                                 (1.4)
```

Thus the loss in (1.3) is at most `N^u` eventually, proving (1.2).

The same argument permits any linear combination of these derivatives whose
coefficient `l1` norm, including the number of terms, has logarithm
`o(N^u)`.  This includes a fixed-`p` family of polynomial-height Hasse,
Spencer and relation coefficients with total log-height
`O_p(N^s0 log N)`.  The initial factor `2` in (1.1) is the explicit owner of
the analytic halo loss; no cell-count determinant is introduced.

## 2. Exact condition on a forward closure

Call a finite forward closure **Roy-node preserving** if every evaluation
functional created from a node `z_m`:

1. remains at the same node `z_m`;
2. raises the derivative order by at most `C_p N^s0`;
3. uses a linear combination whose coefficient `l1` norm has logarithm
   `O_p(N^s0 log N)`.

The theorem above proves:

```text
Roy-node-preserving adaptive halo => Roy smallness survives with
                                      exp(-N^u) margin.       (2.1)
```

This is an analytic supplier, not an endpoint-complex supplier.  It closes
the small-value estimate once the three structural conditions have been
verified on the actual labelled differential.

## 3. Audit of the current T4 supplier

The displayed Spencer support arrow is

```text
(s,m,k) -> (s-1,m,k-1),
```

so it preserves the orbit-mode label `m` and has a polynomial coefficient.
For that displayed component, the hypothesis of (2.1) is verified.

The stronger raw-column audit is already available in
`T4-EVALUATED-ENDPOINT-DESCENT.md`.  It proves the exact identity

```text
ev_z Phi_raw(b tensor e_(m,k))
 =b(z)(D^k P_N)(sum_i m_i y_i, product_i alpha_i^m_i),
```

and proves that forward support leaves the node `m` unchanged while the jet
displacement is `O(A+B)+O_p(1)`.  Its quantitative ledger also proves

```text
B_raw(N)=o(N^u).                                           (3.1)
```

Thus the complete raw evaluation packet, not only the displayed Spencer
arrow, satisfies the analytic hypotheses of Section 2.

The remaining loss enters when the residual saturated endpoint is compared
with this raw packet.  If `U_N` denotes the missing augmented based chain
change, the exact ledger is

```text
B_eval(N) <= B_raw(N)+H_change(N),
H_change(N)=log ||U_N||_(1->1)+log ||U_N^(-1)||_(1->1).     (3.2)
```

The current documents do not construct `U_N`.  Equivalently, after the core
transport they do not yet emit a subcritical-height solution of

```text
d_N C_N=P_N X'_N+Y'_N R_N.                                (3.3)
```

Therefore the status is

```text
analytic node-preserving halo absorption                    CLOSED;
displayed diagonal Spencer component                       CLOSED;
raw-column node/box support                                 CLOSED;
raw evaluation ledger B_raw=o(N^u)                         CLOSED;
augmented endpoint change H_change=o(N^u)                   OPEN;
CRC-1 ROY-HALO subfield                                     OPEN;
CRC-1 / Gate I / Schanuel conjecture                        OPEN.
```

No conclusion about the missing augmented chain change is inferred from the
finite prototype, Smith factors, or support alone.

## 4. Minimal remaining interface

The next supplier must emit, for the same object key
`(ell,z,p,theta,N,P_N,F_N,R_N^sat,Phi_N)`, the actual blocks
`P_N,C_N,R_N` and an evaluation-preserving solution of (3.3).  It must record:

```text
original based labels; finite denominator d_N | D_fin(N);
coefficient l1-height of X'_N,Y'_N; unique finite-cost owner.
```

It must prove
`log(1+||X'_N||_1)+log(1+||Y'_N||_1)=o(N^u)`.  Together with (3.1),
that would close the final evaluation part of `ROY-HALO`; it would also supply
the coordinate-change input needed by the same-object metric audit, but would
not by itself prove the weighted terminal estimate.

## 5. Reproducible check

Run

```text
python computations/crc1_roy_halo_absorption.py
```

The checker verifies the exact exponent gap, a finite family of Cauchy-loss
ratios tending downward, the raw-column ledger anchors, and the separation
between the closed raw evaluation estimate and the open augmented endpoint
change.
