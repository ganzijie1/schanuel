# 712. Ax's differential theorem closes the integrable terminal branch

> **RETRACTED (Note 719).**  This note used `Q`-linear independence of the
> values `D b_i` as though it controlled Ax's constant field.  It does not.
> Ax's conclusion is modulo `Const(D)`, which can be larger than `Qbar`.
> The advertised closure therefore does not follow.

Use the differential-field form of Ax's theorem for a characteristic-zero
field with algebraically closed constant field.  In the notation

```text
K = Qbar(b_1,...,b_r, exp(b_1),...,exp(b_r)),
L = K(c,q),  q=exp(c),
```

assume `L/K` is algebraic and that the exponential compatibility one-form
from Note 711 is annihilated by a derivation `D` whose values

```text
D b_1,...,D b_r,D c
```

are Q-linearly independent.  Thus

```text
D(exp(b_i))/exp(b_i) = D b_i,
Dq/q = Dc.
```

Since `L` is algebraic over `K`,

```text
trdeg_C C(b,c,exp(b),q) = r <= r+1.
```

Ax's differential theorem therefore supplies nonzero integer vectors `m` and
`n` with

```text
sum_i m_i b_i + m_c c in C,
prod_i exp(b_i)^(m_i) * q^(m_c) in C^*.
```

If `m_c != 0`, then

```text
c = -(1/m_c) sum_i m_i b_i + constant,
```

so `c` is not Q-linearly new modulo the lower field and the exponential
kernel.  If `m_c=0`, the additive relation is a nontrivial lower relation and
contradicts the choice of the lower tuple as Q-linearly independent.  Hence a
minimal terminal defect cannot lie in the integrable branch.

## Former target (not established)

The only branch not covered by this theorem is the one in which no admissible
derivation annihilates the Kähler defect `eta`.  This is precisely the
selected-fibre arithmetic branch.  An `AFT(q0)` construction must produce the
missing admissible derivation/functional and its finite return square; the
geometric Ax--Schanuel argument itself is already sufficient after that
construction.

## Source check

The differential theorem used here is Ax's Theorem 2.2 in the UIC lecture
notes: under `D y_i = D z_i / z_i` and transcendence degree at most the number
of pairs, it yields both an integer multiplicative relation among the `z_i`
and an integer additive relation among the `y_i` modulo constants.
