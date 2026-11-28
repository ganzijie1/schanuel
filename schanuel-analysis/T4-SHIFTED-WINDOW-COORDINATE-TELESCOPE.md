# Shifted-window coordinate telescope

Date: 2026-11-26

## Verdict

The zero transition in `T4-ADJACENT-EXTERNAL-TYPED-DIAGRAM.md` is specific
to the literal-label inclusion.  There is a second, exact all-window map:

```text
s -> s+1 on production labels,
t -> t+1 on target labels.                              (1.1)
```

It preserves the moving rank-two saturated free quotient by the identity.
It also preserves the fixed-window source Gram by restriction.  It is not
yet a CommonRoy transition because it moves the distinguished constant
label and multiplies evaluation by three at every step.

## 1. Definitional all-q chain identity

The production entry in the source-of-truth formula is

```text
Phi[(t,c,j),(s,m,k)] = expression in c,j,m,k and u=t-s.
```

Every support condition and every coefficient depends on `t,s` only through
`u=t-s`.  Therefore, for every admissible label and every `q>=0`,

```text
Phi[(t+1,c,j),(s+1,m,k)] = Phi[(t,c,j),(s,m,k)].       (1.2)
```

Let `R_q` and `Q_q` be the based injections induced by (1.1) on target and
source labels.  For both the actual conormal endpoint and the raw T2 endpoint,

```text
R_q M_q = M_(q+1) Q_q,
R_q D_q = D_(q+1) Q_q.                               (1.3)
```

The conormal six-role block is unchanged, so the controlled source map also
intertwines:

```text
Q_q S_q = S_(q+1) Q_q.                               (1.4)
```

These are definitional identities, not finite-window extrapolations.  The
checker rebuilds `q=0->1`, `1->2`, and `2->3` as regression instances.

## 2. The moving free quotient is now natural

The canonical fixed-window quotient `rho_q` selects the two rows

```text
(q+1,0,0), (q+1,1,0).
```

Under `R_q` they go to the two rows at `q+2`.  Hence

```text
rho_(q+1) R_q = rho_q,
J_q = I_2.                                            (2.1)
```

Thus the shifted system gives an injective, primitive and unimodular
coordinate transition.  This repairs the exact obstruction
`rho_(q+1) I_q=0` for the literal-label inclusion.

## 3. Exact costs

Evaluation at `z=3` has weight `3^t`.  Translation by one gives

```text
lambda_(q+1) R_q = 3 lambda_q,
eta_act,(q+1) Q_q = 3 eta_act,q,
eta_raw,(q+1) Q_q = 3 eta_raw,q.                      (3.1)
```

The scalar target transition is therefore multiplication by three in both
degrees.  After `n` shifts its scalar is `3^n`, with logarithmic cost
`n log 3`; it must have one explicit owner and cannot be silently treated as
an identity.

The fixed-window pullback Grams satisfy

```text
Q_q^T G_act,(q+1) Q_q = G_act,q.                     (3.2)
```

The remaining obstruction is semantic rather than matrix-theoretic.  The
distinguished production label `(0,0,0)` is sent to `(1,0,0)`, not to the new
constant label `(0,0,0)`.  Consequently this shifted telescope does not yet
preserve the primitive constant required by the current CommonRoy endpoint
contract.

## 4. Required repair

There are now two complementary transition systems:

```text
literal inclusion:  constant and evaluation natural, moving rho killed;
shifted inclusion:  moving rho and Gram natural, constant moved, evaluation x3.
```

A successful global endpoint must combine them by one of the following:

1. a forward halo containing both the stationary constant line and the
   shifted moving quotient;
2. a mapping telescope with a separate constant summand and one owned scalar
   transition `3`;
3. a relation-prime normal-form lattice in which the constant is split before
   applying the shift.

The new map proves that coordinate persistence itself is not impossible.  It
does not prove that the current CommonRoy primitive-constant and evaluation
contract accepts this transition, and it does not close CRC-1 or Gate I.

## Reproducible check

Run:

```text
python computations/t4_shifted_window_coordinate_telescope.py
```

Expected marker:

```text
T4_SHIFTED_WINDOW_COORDINATE_TELESCOPE=PASS
```
