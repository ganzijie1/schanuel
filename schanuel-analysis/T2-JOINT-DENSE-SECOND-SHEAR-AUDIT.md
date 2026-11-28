# T2 joint dense second-shear audit

Date: 2026-11-25

## Scope

Continue the calibrated joint-bulk calculation

```text
T(e)=F_(e-2)^(-1) D_(1+1/e) F_(e-2) M_e
```

after either exact first shear

```text
G_c(e)=I+c e^2 H3,   c=-1/12 or -1/24.
```

This audit asks whether the *general linear order-`e` homological equation*
is compatible.  It does not claim that its solutions already define an
invertible exact difference gauge.

## Dense homological system

For a branch write its exact first-shear transform as

```text
B_c(e)=e^2 A2+c + e A1+c + O(1).
```

Both branches have `rank(A2)=2` and `rank(A1)=3`.  Introduce all one hundred
entries of a dense `10 x 10` matrix `X`.  To first Newton order, the gauge
`K_epsilon(e)=I+epsilon e X` gives

```text
K_epsilon(e-2)^(-1) B_c(e) K_epsilon(e)
 = B_c(e)+epsilon(e B_c X-(e-2)X B_c)+O(epsilon^2).
```

Preserving the absence of order three and cancelling order two at
`epsilon=1` produces the 200-equation rational system

```text
[A2,X]=0,
A2+[A1,X]+2 X A2=0.                              (1)
```

Exact rational rank extraction from the complete calibrated operator gives

| branch `c` | rank `A2` | rank `A1` | rank of (1) | augmented rank | nullity |
|---|---:|---:|---:|---:|---:|
| `-1/12` | 2 | 3 | 56 | 56 | 44 |
| `-1/24` | 2 | 3 | 57 | 57 | 43 |

Thus both dense linear homological systems are compatible.  The earlier
`4/45` contradiction is only an obstruction to its six-parameter support
ansatz; it is not a general second-layer resonance obstruction.  The large
nullities record gauge freedom/centralizer directions, not a proof of
analytic nonresonance.

## Why this is not yet a second shear

For a general solution `X`, the exact inverse of `I+(e-2)X` is not
`I-(e-2)X`.  Even imposing `X^2=0` does not make (1) sufficient: exact
back-substitution contains

```text
-e(e-2) X B_c(e) X,
```

so conditions such as `X A1 X=0` and lower-layer cancellations also enter.
This audit has not exhibited a solution of (1) satisfying the required
nilpotence/spectral conditions, has not computed the exact shifted inverse,
and has not checked disappearance of order two in the full rational matrix.
Accordingly:

```text
general dense linear homological compatibility: yes, both branches
restricted six-parameter no-go generalized:      no
exact invertible order-e shear:                   open
full nonlinear second-layer back-substitution:    open
next formal order:                                not reached
sectorial convergence, caps, and all-B endpoint:  open
```

The full exact extractor is
`computations/t2_joint_dense_second_shear.py`; its recorded run used about
100 MB for the child process.  The fast status/guard checker is
`computations/t2_joint_dense_second_shear_certificate.py`.  The latter is a
ledger checker, not an independent reconstruction of the expensive ranks.
