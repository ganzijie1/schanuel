# 713. Exponential-compatible tangent space

> **RETRACTED AT THE NUMERICAL FIBRE (Note 719).**  This quotient is meaningful
> before specialization.  At `z_1=2,z_2=3`, however, `dz_1=dz_2=0`; imposing
> `dz_i-z_i db_i=0` kills both `db_i`, so it cannot certify rank two.

The phrase "choose a derivation compatible with exponentiation" has a precise
linear-algebra meaning.

Let

```text
K = Qbar(b_1,...,b_r, z_1,...,z_r),   z_i=exp(b_i),
L = K(c,q),                           q=exp(c),
```

with `L/K` algebraic.  In the absolute Kähler space
`Omega = Omega_(L/Qbar)`, define the exponential defect forms

```text
theta_i = d z_i - z_i d b_i,
theta_c = d q - q d c.
```

Set

```text
Omega_exp = Omega / span_L{theta_1,...,theta_r,theta_c}.
```

An `L`-linear functional

```text
ell : Omega -> L
```

is the same thing as a derivation `D:L->L`.  It satisfies all exponential
identities exactly when it factors through `Omega_exp`.

## Rank criterion

Let `v_i` be the images of `d b_i` in `Omega_exp`, and let `v_c` be the image
of `d c`.  The terminal branch is integrable in the sense needed by Ax's
theorem if there exists an `L`-linear functional on `Omega_exp` for which

```text
ell(v_1),...,ell(v_r),ell(v_c)
```

are Q-linearly independent.

This is a finite-dimensional condition over `L`, but the required independence
is over `Q`; it is therefore strictly stronger than merely asking that the
`v_i` be L-linearly nonzero.  A branch-labelled arithmetic return square is a
construction of precisely such an `ell` together with a finite integral model
for its values.

## Two failure modes

1. `Omega_exp` is too small, so every functional gives a Q-linear dependence
   among the logarithmic derivatives.  Then the Ax differential theorem cannot
   be applied at the required rank.
2. `Omega_exp` has enough abstract dimension, but no functional with an
   arithmetic comparison/return certificate is available at the selected
   complex branch.  This is the current AFT(q0) specialization gap.

The second case explains why an arbitrary formal derivation is not enough: the
functional must be realized by a branch-labelled arithmetic object, not merely
chosen over the complex field.

## Consequence

The former equivalence claim is withdrawn.  The missing object must live
before specialization and include a justified arithmetic specialization map;
an abstract functional on the displayed quotient is insufficient.
