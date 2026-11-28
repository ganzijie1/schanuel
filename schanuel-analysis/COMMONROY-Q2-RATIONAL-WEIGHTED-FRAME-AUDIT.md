# Common--Roy minimal `q=2` rational weighted-frame audit

Date: 2026-11-26

## 1. Verdict

For the actual minimal production packet

```text
q=2, M=2, E=3, R=B=1,
Phi: Q^18 -> Q^16,
```

each mode gives a full-rank map `B_m: Q^9 -> Q^16`.  Positive rational
weights and a common rational preconditioner can make the frame operator
quantitatively close to the identity if one asks only for lowering and
nested-window compatibility.  An explicit finite witness has weights
`(1,1/32)`, denominator `256`, frame interval `[4/5,6/5]`, and weighted
Hilbert--Schmidt second moment less than `324/25`.

That witness does **not** preserve the actual four-dimensional relation
kernel of `Phi`.  This failure is structural.  If a common preconditioner
preserves that relation kernel, commutes with the Spencer lowering, and
preserves the multiplier windows, then its restriction to the old window
`W_1` is scalar.  For every positive weight ratio `t=w_1/w_0`, two diagonal
Gram entries on `W_1` have ratio

```text
(24t+5)/(10t+2) > 12/5.                              (1.1)
```

Consequently the condition number is strictly greater than `12/5`; in
particular an interval `[(1-epsilon),(1+epsilon)]` is impossible for
`epsilon < 7/17`.  Thus the minimal typed packet refutes a small-error
relation/lowering/window-compatible rational frame.  It does not refute a
modified packet, a quotient frame, a larger owner-retaining stabilization,
or an asymptotic construction.

## 2. The actual two-mode frame

Order the common source of one mode by

```text
(s,k), 0<=s<=2, 0<=k<=2,
```

and split the actual production matrix by `m=0,1`:

```text
Phi=[B_0 B_1] after the mode regrouping.
```

Both `B_0` and `B_1` have rank nine.  Write

```text
G(t)=B_0^T B_0+t B_1^T B_1,  t>0.
```

The three diagonal entries in every multiplier layer are

```text
10t+2, 13t+3, 24t+5.                                  (2.1)
```

This is an exact identity over `Z[t]`, not a floating-point observation.

## 3. Typed compatibility forces a scalar old window

Let `T` be the genuine Spencer lowering

```text
(s,k) |-> -sk (s-1,k-1).
```

Impose three necessary conditions on `P`:

1. `P(W_a) subset W_a` for `a=0,1,2`;
2. `PT=TP`;
3. `diag(P,P)` preserves `ker(Phi)` after mode regrouping.

Solving these linear equations exactly leaves an eleven-dimensional space.
Every member has the form

```text
P = [ a I_6   * ]
    [   0     * ],                                      (3.1)
```

with the displayed stars subject to further relations.  Invertibility forces
`a!=0`.  Hence the compression of `P^T G(t) P` to `W_1` is simply
`a^2 G(t)|W_1`.  By (2.1),

```text
(24t+5) - (12/5)(10t+2) = 1/5,
```

which proves (1.1).  Since the largest eigenvalue is at least the largest
diagonal entry and the smallest eigenvalue is at most the smallest diagonal
entry, the full frame condition number is strictly greater than `12/5`.
The inequality

```text
(1+epsilon)/(1-epsilon) >= 12/5
```

then gives `epsilon>=7/17` as a necessary condition.

This obstruction already uses only preservation of the rational relation
kernel.  Requiring literal integral owner preservation is stronger, so it
cannot repair the failure.

## 4. Rational metric-only control is real but insufficient

To separate rational approximation from typed compatibility, the checker
also records one explicit upper-triangular dyadic matrix `P_met` with
denominator `256`.  It commutes with `T`, preserves every `W_a`, and for
weights `(1,1/32)` satisfies exactly

```text
(4/5) I < P_met^T G(1/32) P_met < (6/5) I.             (4.1)
```

The two positive semidefinite mode energies `H_0,H_1` satisfy

```text
sum_m ||H_m||_HS^2
  = 33840972692577 / 4398046511104
  < 324/25.                                             (4.2)
```

Here (4.2) is also bounded abstractly by
`tr((H_0+H_1)^2)<=9(6/5)^2`.  However,

```text
rank(Phi diag(P_met,P_met) ker(Phi))=4,
```

so all four relation directions escape the relation kernel.  Clearing the
denominator therefore does not produce an integral owner-preserving frame;
it merely creates an isogenous metric presentation with the wrong relation
quotient.

## 5. Scope

```text
q=2 RATIONAL METRIC-ONLY NEAR-ISOMETRY                    FINITE WITNESS
q=2 WEIGHTED HS SECOND MOMENT FOR THAT WITNESS             CONTROLLED
RELATION KERNEL OF THAT WITNESS                            NOT PRESERVED
TYPED q=2 EPSILON<7/17 NEAR-ISOMETRY                       REFUTED
INTEGER OWNER-PRESERVING q=2 SUPPLIER                      NOT SUPPLIED
UNIFORM RationalWeightedRoyFrame                           OPEN
G1 / CRC-1 / GATE I / SCHANUEL                             OPEN
```

Machine check:
`computations/check_commonroy_q2_rational_weighted_frame.py`.
