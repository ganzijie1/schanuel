# GESD positive-Schur/HCIZ trace-cap no-go

Date: 2026-11-28

## 0. Verdict

The full positive Schur series in the global exterior spectral
discriminant can be bounded from above, not merely estimated by a saddle.
The bound proves that this analytic route cannot reduce the inverse
logarithmic cost from power `18/5` to the final allowance `52/15`.

```text
HCIZ_IS_HAAR_PROBABILITY_EXPECTATION:                 PROVED
POSITIVE_SCHUR_SUM_TRACE_CAP:                         PROVED
ORIGINAL_WINDOW_MAX_TRACE_POWER:                     3
MAX_ROY_WINDOW_MAX_TRACE_POWER:                      153/50
ORIGINAL_WINDOW_INVERSE_LOG_LOWER_POWER:             18/5
MAX_ROY_WINDOW_INVERSE_LOG_LOWER_POWER:              18/5
FULL_POSITIVE_SCHUR_CAN_REACH_52_OVER_15:             FALSE
SADDLE_IMPROVEMENT_CAN_CHANGE_18_OVER_5_POWER:        FALSE
HCIZ_FACTORIAL_SAME_OBJECT_CANCELLATION:              OPEN
SCHANUEL_PROVED:                                      FALSE
```

Thus the missing input is not a sharper evaluation of the same HCIZ
integral.  It must be an arithmetic same-object owner split that cancels
the factorial quotient, a substantially larger node window, or a different
observation object.

## 1. Exact normalization

Write

```text
F_t = product_(k=0)^(t-1) k!,
n=rs=RH,
u=log 2.
```

The column spectrum contains each of `0,...,s-1` with multiplicity `r`.
The redistributed row spectrum contains each of
`0,u,...,(R-1)u` with multiplicity `H`.  Denote the resulting diagonal
Hermitian matrices by `Y` and `X`.  With Haar *probability* measure on
`U(n)`, put

```text
I_n(X,Y)=integral_U(n) exp(tr(X U Y U*)) dU.          (1.1)
```

The Schur expansion with this normalization is

```text
I_n(X,Y)
 =F_n sum_lambda s_lambda(X)s_lambda(Y)
       / product_(a=1)^n (lambda_a+n-a)!.            (1.2)
```

The zero partition contributes `1` to `I_n`.  Consequently the exact
double-confluent determinant from the GESD note is

```text
D_(r,s;R,H)(u) = P_(r,s;R,H)(u) I_n(X,Y)/F_n,        (1.3)

P=F_H^R F_r^s F_R^(H^2) F_s^(r^2)
  u^(H^2 R(R-1)/2).                                  (1.4)
```

All factors are positive.  Formula (1.3), rather than an asymptotic HCIZ
formula, is the normalization used below.

## 2. A rigorous cap on the whole positive Schur series

For Hermitian matrices, von Neumann's trace inequality and the rearrangement
inequality give, for every unitary `U`,

```text
tr(X U Y U*) <= M(X,Y)
              :=sum_(a=1)^n x_a^downarrow y_a^downarrow.             (2.1)
```

Since Haar measure has mass one,

```text
1 <= I_n(X,Y) <= exp(M(X,Y)).                         (2.2)
```

Combining (1.3) and (2.2) gives the exact two-sided estimate

```text
P/F_n <= D_(r,s;R,H)(u) <= (P/F_n) exp(M(X,Y)).       (2.3)
```

This is a bound on the complete positive Schur sum.  No choice of a larger
partition, collection of partitions, or saddle inside this same sum can
violate its upper bound.

For the original square (`R=s`, `H=r`) the two spectra have the same block
structure, so rearrangement gives the exact value

```text
M = u r sum_(j=0)^(s-1) j^2
  = u r s(s-1)(2s-1)/6.                              (2.4)
```

For arbitrary `R,H` one always has the strict elementary cap

```text
M <= u n(R-1)(s-1) < u n R s.                        (2.5)
```

The latter is deliberately coarse but sufficient and uniform; it does not
assume that the unequal multiplicity blocks align.

## 3. The factorial deficit survives the full integral

The elementary Barnes-factorial estimate

```text
log F_t=(t^2/2)log t-(3/4)t^2+O(t log(t+2))           (3.1)
```

inserted in (1.4) yields, whenever `r/R` grows by a fixed positive power,

```text
log(F_n/P)
 =(n^2/2) log(r/R)
  +O(n^2+nH log(H+2)+s r^2 log(r+2)).                (3.2)
```

The factor `u^(H^2 R(R-1)/2)` only increases `log(F_n/P)`, because
`0<u<1`.  Equations (2.3) and (3.2) therefore imply the rigorous inequality

```text
log(1/D)
 >= (n^2/2)log(r/R)
    -O(n^2+nH log(H+2)+s r^2 log(r+2)+nRs).          (3.3)
```

This is an actual upper bound on `D`, not a limitation of the zero-partition
lower bound.

### 3.1 Original square

For

```text
r=N^(6/5+o(1)), s=R=N^(3/5+o(1)), H=r,
```

(2.4) has power `6/5+3(3/5)=3`, while the leading term of (3.3) has
power `2(6/5+3/5)=18/5` and a logarithm.  More precisely,

```text
log(1/D) >= (3/10+o(1)) N^(18/5) log N.              (3.4)
```

### 3.2 Largest established Roy node window

For

```text
R=N^(33/50+o(1)), H=N^(57/50+o(1)),
```

the trace cap (2.5) has power

```text
(9/5)+(33/50)+(3/5)=153/50=3.06.                    (3.5)
```

All the error terms in (3.3) are `o(N^(18/5) log N)`, and

```text
log(1/D) >= (27/100+o(1)) N^(18/5) log N.            (3.6)
```

Since

```text
18/5=54/15 > 52/15,
```

the full HCIZ integral cannot enter the final allowance.  The improvement
from the zero partition is at most power `153/50`, far below the factorial
deficit; a more accurate saddle can change lower-order terms and constants
but not the `18/5` power.

## 4. Exact boundary of the no-go

This result rules out only an archimedean rescue by summing or estimating
the same positive Schur/HCIZ object.  It does not rule out:

1. a same-object finite-place class whose divisibility cancels the quotient
   `F_n/P` before the product formula is applied;
2. a node theorem with `R` comparable to `r` strongly enough to remove the
   `n^2 log(r/R)` deficit;
3. a different determinant line in which the large factorial quotient is
   absent by construction.

Ordinary-versus-Hasse row renormalization alone is not item 1: its factorial
is a basis-change charge unless the finite-place and archimedean maps are
proved to act on the same integral exterior class.  That ownership theorem
remains open.

