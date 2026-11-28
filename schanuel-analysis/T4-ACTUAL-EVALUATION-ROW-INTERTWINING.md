# Actual production evaluation row and finite T2--T4 intertwining

Date: 2026-11-26

## 1. Result

Let the coefficient-Toeplitz production map have columns `(s,m,k)` and rows
`(t,j,r)`, with

```text
Phi[(t,j,r),(s,m,k)]
 =2^(mj) binom(r,t-s)m^(t-s)(k)_(r-t+s)j^(k-r+t-s).
```

Fix an integer coefficient-evaluation point `u0`, one colour `j0`, and one
ordinary jet `r0`.  Define the target row

```text
lambda_(u0,j0,r0)[(t,j,r)]
 =u0^t  if (j,r)=(j0,r0),
 =0     otherwise.                                  (1.1)
```

Then every production column satisfies the exact identity

```text
lambda Phi_(s,m,k)
 =u0^s 2^(m j0)
  sum_(a=0)^r0 binom(r0,a)m^a(k)_(r0-a)
                   j0^(k-r0+a)u0^a.                 (1.2)
```

Thus (1.1) is not an independently chosen functional: it is literal
coefficient evaluation of the same displayed production columns.

For the actual finite packet `q=2,A=B=1`, choose

```text
(u0,j0,r0)=(3,0,0).
```

The primitive constant is `E=e_(0,0,0)`, so `lambda(E)=1`.  Extend the row
by zero across the 128-dimensional nonconstant four-face target.  In the
split actual endpoint

```text
M=diag(a1,R),       D_T2,fin=diag(P_T2,stab,R),
T=I,                P_T2,stab S_raw=a1,
```

the row kills `R` and satisfies

```text
lambda_T2 T=lambda_actual,
lambda_raw P_T2,stab S_raw=lambda_raw a1.            (1.3)
```

This closes the evaluation-row field for the finite actual controlled
isogeny.  It does not construct the general coupling `C_N`, prove relation
normal-form evaluation for an arbitrary fixed prime, or identify the full
all-window weighted T2 metric.

## 2. Height

On a packet with `0<=t<=q+A`,

```text
max |lambda[(t,j,r)]| <= max(1,|u0|)^(q+A).          (2.1)
```

For fixed `u0` this has logarithmic height `O(q+A)`.  Under the current Roy
scaling `q=O(N^(6/5))` and the existing ordinary-jet cutoff below
`N^(27/20)`, this row is subcritical.  This is only the row-height ledger;
it does not replace CRC-6 column smallness or CRC-7 metric identification.

## 3. Exact boundary

The result proves:

```text
finite production column evaluation                 proved;
primitive constant normalization                    proved;
finite actual extension evaluation                  proved;
finite controlled-isogeny evaluation intertwining  proved;
arbitrary-relation descended evaluation             open;
all-window nonzero-coupling augmentation            open;
weighted/Birkhoff metric compatibility              open;
Gate I and Schanuel                                  open.
```

The distinction matters: a coefficient row can be correct on every raw
production packet while failing to descend through a relation presentation
or a nonsplit endpoint extension.  Those are separate algebraic conditions.

## 4. Reproducer

`computations/t4_actual_evaluation_row_intertwining.py` checks (1.2) on
1500 independently parameterized finite packets and verifies (1.3) on the
actual `144 x 1164` endpoint without materializing a dense full endpoint
matrix.
