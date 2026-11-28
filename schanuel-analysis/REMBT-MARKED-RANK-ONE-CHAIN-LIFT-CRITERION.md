# Marked rank-one chain-lift criterion

## 0. Scope

This note isolates the exact arithmetic mechanism behind the first finite
presentation-dependent `RE-1`--`RE-5` proxy.  It is a general lemma for
two-term full-rank integral presentations, not a uniform REMBT tower and not
a proof of Schanuel.

## 1. Rank-one lift lemma

Let `X_s` and `X_t` be nonsingular integral square matrices presenting finite
source and target edge groups.  For integral columns `a,b`, put

```text
A=a b^t.
```

There is only one rational lower-degree map compatible with the chain
equation `A X_s=X_t C`, namely

```text
C=X_t^(-1) A X_s=(X_t^(-1)a)(b^t X_s).             (1.1)
```

Write

```text
X_t^(-1)a=z/d,
```

where `d>0`, `z` is integral, and the coordinates of `z` have gcd one.  Then

```text
C is integral  <=>  d divides content(b^t X_s).     (1.2)
```

Indeed, the forward implication says that `d` divides every `z_i v_j`, where
`v=b^tX_s`.  Bezout for the primitive coordinates of `z` then gives
`d|v_j` for every `j`.  The reverse implication is immediate from (1.1).

This is the **relation-content absorption criterion**: the denominator of a
target marked lift must be absorbed by the content of one source relation
row.  Prime by prime it is

```text
v_p(content(b^t X_s)) >= v_p(d).                    (1.3)
```

## 2. Marked version

Let `w_t,w_s` be terminal characters.  The strict dual-mark equation is

```text
w_t A=(w_t a)b^t=w_s.                               (2.1)
```

Thus a particularly transparent choice is a target vector `a` with
`w_t a=1` and `b^t=w_s`.  If marked cycles `e_s,e_t` are also fixed, strict
cycle transport further asks

```text
a=e_t,  b^t e_s=1.                                  (2.2)
```

Equations (1.2), (2.1), and (2.2) split the construction problem into three
auditable parts: primitive denominator, source relation content, and mark
normalization.  Fitting maximality and Tor survival remain separate
specialization conditions; they are not consequences of (1.2).

## 3. Exact finite instance

For the audited pair

```text
(q,T,B,p)=(9,22,6,2) -> (8,27,7,2),
a=e_9, b=e_11,
```

exact calculation gives

```text
X_t^(-1)e_9=z/2,       gcd(z_i)=1,
e_11^t X_s=2 e_11^t,  content(e_11^t X_s)=2.
```

Therefore (1.2) proves integrality of the ten-entry lift `C` without treating
it as an accidental matrix cancellation.  The same example separately
passes strict marking, mod-2 Tor survival, and the elementary-group Fitting
shift.  Its final coordinate-consumer denominator remains `192`; the local
absorption of `2` does not by itself control that external denominator.

## 4. Tower consequence and remaining theorem

A presentation-dependent rank-one REMBT can be constructed along an
unbounded sequence if one proves, at every transition:

```text
RC-1  d_N | content(b_N^t X_s,N);
RC-2  strict character and cycle normalizations;
RC-3  nonzero marked Tor transport at every relevant prime;
RC-4  maximal marked Smith/Fitting line;
RC-5  one final bound for coordinate-change and composition denominators.
```

The new criterion turns `RC-1` into a scalar divisibility problem.  It does
not prove infinitely many suitable layers, `RC-2`--`RC-5`, or the analytic
`RE-6`--`RE-8` attachment.

```text
RANK_ONE_CHAIN_LIFT_FORMULA: PROVED
RELATION_CONTENT_ABSORPTION_IFF: PROVED
FINITE_PAIR_TARGET_DENOMINATOR: 2
FINITE_PAIR_SOURCE_RELATION_CONTENT: 2
FINITE_PAIR_CHAIN_LIFT_INTEGRAL: PROVED
UNIFORM_RELATION_CONTENT_TOWER: OPEN
SCHANUEL_PROVED: FALSE
```
