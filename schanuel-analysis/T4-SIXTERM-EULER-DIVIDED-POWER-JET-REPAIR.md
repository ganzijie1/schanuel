# Six-term Euler divided-power jet repair

## 1. Problem repaired

The first six-term audit observed that dense exponent increments such as
`2^(1/q),3^(1/q)` require growing number fields.  Those increments are not
necessary for jets of the coefficient family at the exact target.

Use algebraic coefficient coordinates

```
a=1+T,   b=1+U,
P=16+X-aX^-1+Y-bY^-1+Z.
```

The desired point is the integral base point

```
(T,U)=(1,2), equivalently (a,b)=(2,3).
```

It is defined over `Q` at every jet order.  No radical extension is involved.

## 2. Exact logarithm directions

The two circuit invariants are

```
I1=-a/256,   I2=-b/256.
```

Their logarithmic tangent operators are the commuting Euler derivations

```
D_a=a partial_a=(1+T)partial_T,
D_b=b partial_b=(1+U)partial_U.
```

At `(a,b)=(2,3)`, these are precisely the two coefficient-log directions in
which the Mahler Hessian was certified SPD.  The constant denominator `256`
disappears under both logarithmic derivatives, though it remains part of the
finite-place boundary ledger.

## 3. Integral divided-power operators

On the Laurent coefficient lattice

```
R=Z[a^+-1,b^+-1],
```

define the integer-valued Euler divided powers

```
E_(a,q)=binom(D_a,q),   E_(b,q)=binom(D_b,q).
```

For every `m,n in Z`,

```
E_(a,q)(a^m b^n)=binom(m,q)a^m b^n,
E_(b,q)(a^m b^n)=binom(n,q)a^m b^n.
```

Generalized binomial coefficients `binom(m,q)` are integers also for negative
`m`.  Hence these operators preserve `R` at every order and commute.  This is
the natural multiplicative Hasse-jet lattice; ordinary Taylor expansion of
`log(a)` and its visible `1/q` coefficients is not the correct integrality
test.

Therefore the earlier statement must be refined:

```
fixed-number-field dense S-unit sampling: unavailable and unnecessary;
fixed-Q algebraic multiplicative jets at (2,3): available at all orders.
```

## 4. What remains open

Integral coefficient jets do not imply integral period jets.  Applying the
Euler divided powers to the Deligne regulator or a higher normal function
requires an integral Gauss--Manin lattice.  Boundary tame symbols,
compactification, connection poles, local monodromy and the prime-2 circuit
denominator can introduce real return costs.

Nor do these operators identify the SPD Mahler Hessian with a four-step
higher height.  The repaired bridge has the following exact form:

```
Z[a^+-1,b^+-1] multiplicative jets
  -> integral/admissible Gauss--Manin jets of the coordinate symbol
  -> self-dual higher height
  -> theta/Roy returned lattice.
```

Only the first arrow's source lattice is now closed.

## 5. Status

```
TARGET_DEFINED_OVER_Q: TRUE
TARGET_COEFFICIENTS: (2,3)
LOG_DIRECTION_COMPARISON: I_2
ALL_ORDER_EULER_DIVIDED_POWERS_PRESERVE_LAURENT_LATTICE: TRUE
GROWING_KUMMER_FIELDS_REQUIRED_FOR_JETS: FALSE
INTEGRAL_GAUSS_MANIN_RETURN: OPEN
HIGHER_HEIGHT_IDENTIFICATION: OPEN
THETA_ROY_ATTACHMENT: OPEN
SCHANUEL_PROVED: FALSE
```

