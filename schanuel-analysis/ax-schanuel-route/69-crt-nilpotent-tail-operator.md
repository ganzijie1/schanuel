# The CRT nilpotent operator and exact extreme-tail lifting

## 1. Primary frequency algebra

Let

```text
P(X)=product_(v=0)^(B-1)(X-lambda_v)
```

have distinct roots, and choose `R>=1`.  The Chinese remainder theorem gives

```text
K[X]/(P^R)
  = product_v K[epsilon_v]/(epsilon_v^R),
X -> lambda_v+epsilon_v.                           (1.1)
```

Let `E_v` be the corresponding orthogonal idempotents.  Define

```text
Lambda=sum_v lambda_v E_v,
N=X-Lambda.                                        (1.2)
```

Then `N` maps to `epsilon_v` in the `v`-th factor.

For

```text
q_v(T)=P(lambda_v+T)/T,
```

define the unit

```text
W=sum_v E_v q_v(N).                                (1.3)
```

### THEOREM 1.1 -- SEMISIMPLE--NILPOTENT FACTORIZATION

In `K[X]/(P^R)`,

```text
P=N W,                                             (1.4)
W is a unit,
W mod N on the v-th block=P'(lambda_v).            (1.5)
```

### Proof

On the `v`-th CRT factor, (1.4) reads

```text
P(lambda_v+epsilon_v)
 =epsilon_v q_v(epsilon_v),
```

and `q_v(0)=P'(lambda_v)` is nonzero.  This proves both assertions on every
factor, hence globally.

## 2. Exact action on exponential-polynomial blocks

Let

```text
V_R=direct_sum_v exp(lambda_v z)K[z]_(<R).
```

Evaluate the residue classes (1.2)--(1.3) at `X=D=partial_z`.

### THEOREM 2.1 -- CANONICAL NILPOTENT LOWERING

For `0<=n<R`,

```text
N(D)(exp(lambda_v z)z^n)
 =n exp(lambda_v z)z^(n-1).                       (2.1)
```

Moreover

```text
P(D)=N(D)W(D)                                     (2.2)
```

on `V_R`, and `N(D),W(D),P(D)` commute.

### Proof

On the `v`-th primary block, `N` is the class of `D-lambda_v`, which gives
(2.1).  Equation (2.2) is (1.4), and all operators are polynomials in `D`
on the finite module.

This operator is the exact ordinary-monomial counterpart of the Appell
normalization in note 62.

## 3. Exact extreme-tail relation

Let `g_(c,h)` be the actual monomial tail coefficients (1.2) of note 68,
and choose `R>2b`.

### THEOREM 3.1 -- CRT EXTREME-TAIL LIFT

For every `b>=2` and `c>=1`,

```text
P(D)^(b+2) g_(c,2b+1)
 -(-1)^b C_b W(D)^(b+2) g_(c,b-1)=0,              (3.1)
C_b=(2b)!/(b-2)!.
```

The identity holds simultaneously for all frequency blocks and hence for
every linear combination of negative extreme tails.

### Proof

By (2.1), the exact ordinary-derivative binomial calculation of note 68
gives

```text
N(D)^(b+2)g_(c,2b+1)
 -(-1)^b C_b g_(c,b-1)=0.                         (3.2)
```

Multiply (3.2) by the commuting unit `W(D)^(b+2)` and use
`P=NW`.  This is (3.1).

### COROLLARY 3.2 -- MINIMAL BLOCK ORDER

The first term of (3.1) has exactly the predicted annihilator power
`b+2`.  In the second term, `g_(c,b-1)` lies in `ker P^(b-1)`, so
`W^(b+2)` may be reduced modulo `P^(b-1)` and represented by a polynomial
of degree less than `(b-1)B` in `D`.

Thus the correction lies strictly below the new block `(b+2)B`; the CRT
construction does not change the minimal block where the tail appears.

## 4. First exact operators

For `b=3`, (3.1) is

```text
P^5 g_(c,7)+720 W^5 g_(c,2)=0.                    (4.1)
```

For `b=5`, it is

```text
P^7 g_(c,11)+604800 W^7 g_(c,4)=0.                (4.2)
```

These formulas explain why prescribing the whole raw coefficient vector of
`P^7T_11` is too rigid: the unit `W^7` contains the same-frequency
triangular corrections dictated by all derivatives of `P` at its roots.

## 5. Reflection compatibility

For `lambda_v=av`, put `c=a(B-1)` and use the reflection
`X -> c-X`.  It permutes the CRT idempotents by

```text
E_v -> E_(B-1-v)
```

and sends

```text
N -> -N,
W -> (-1)^(B-1)W.                                 (5.1)
```

Therefore (3.1) is carried to the symmetric upper-boundary relation with
the forced parity sign.  The lower and upper lifts are not separate
constructions.

## 6. Arithmetic issue

The idempotents `E_v` contain powers of the discriminant

```text
product_(u!=v)(lambda_v-lambda_u).
```

For the arithmetic progression `lambda_v=av`, these are factorial products
as in (6.1) of note 62.  The CRT formula proves characteristic-zero
existence and exactness but is not yet the preferred integral expression.

### TARGET CRT-CONTENT-CANCELLATION

Rewrite `W^(b+2) mod P^(b-1)` in the divided-power Stirling lattice and
prove that its common denominator cancels against the factorial content of
the recurrence rows.  The required final logarithmic height is

```text
O_b(B log B),                                      (6.1)
```

uniformly for fixed boundary block `b`.

## 7. Consequence for the two-periodic resolution

Theorem 3.1 proves the existence of an exact relation for every negative
extreme tail, with the correct new-block order.  Combined with note 63:

```text
odd b  -> relation represents the nontrivial MCM class,
even b -> relation is stably a boundary.
```

The remaining exactness task is to show that non-extreme Hamiltonian weights
and positive powers of `(exp(s^2z)-1)` are exhausted by the layerwise chains
and these CRT extreme-tail relations.  The new-tail existence problem itself
is closed over characteristic zero.
