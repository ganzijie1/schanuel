# The exact leading-coefficient disk bound

## 1. A zero at the anchor is analytically favorable

Let `f` be holomorphic on a neighborhood of the closed disk `|z|<=R`,
where `R>N`.  Assume that

```text
ord_0(f)>=S,
ord_k(f)>=T       for k=1,...,N.                (1.1)
```

Write

```text
f(z)=a_S z^S+O(z^(S+1)).                        (1.2)
```

### THEOREM 1.1 -- LEADING-COEFFICIENT BLASCHKE BOUND

If `a_S!=0`, then

```text
log|a_S|
 <= log ||f||_(|z|=R)
    -S log R
    +T(log(N!)-N log R).                        (1.3)
```

Equivalently,

```text
log|f^(S)(0)|
 <= log(S!)+log ||f||_(|z|=R)
    -S log R
    +T(log(N!)-N log R).                        (1.4)
```

### Proof

Put `g(z)=f(z)/z^S`.  On `|z|=R`,

```text
||g||=R^(-S)||f||,       g(0)=a_S.              (1.5)
```

The function `g` still has zeros of order at least `T` at all integers
`1,...,N`.  Apply the disk Blaschke estimate of note 42 to `g`.  This gives
(1.3), and (1.4) follows from `f^(S)(0)=S!a_S`.  QED.

Thus a controlled anchor order `S=O(T)` causes no analytic loss.  It gives
the additional favorable term `-S log R`.  The identity stratum is not an
archimedean-capacity obstruction once a suitable arithmetic leading
coefficient has been identified.

## 2. Sharp reverse capacity statement

The same argument gives the following necessary boundary size.  If a
holomorphic function `h` satisfies (1.1) and `a_S=1`, then

```text
log ||h||_(|z|=R)
 >= S log R+T(N log R-log(N!)).                  (2.1)
```

Finite Blaschke products attain equality up to the distinction between
holomorphic functions on the disk and the prescribed exponential-
polynomial class.  Therefore a proposed transport correction which
prescribes a nonzero rational anchor jet while retaining all integer-center
zeros must pay exactly the scale appearing in (2.1).  Adding such a
correction to the radial auxiliary function cannot create a new strict
gain; the original radial leading coefficient must instead be accessed
arithmetically, or the product formula must be made multivariate.

## 3. The remaining arithmetic obstruction

For an algebraic-coefficient auxiliary polynomial `P`, put

```text
F_c(t)=P(tc,exp(tc)).                            (3.1)
```

Its leading radial coefficient is

```text
[t^S]F_c(t)
 =1/S! (sum_i c_i D_i)^S P(o).                  (3.2)
```

Although every coordinate jet `D^alpha P(o)` is algebraic, (3.2) is a
homogeneous polynomial in the generally transcendental direction `c`.
It need not be algebraic and hence cannot be inserted directly into a
number-field product formula.

Theorem 2.1 of note 163 supplies an algebraic coordinate jet
`D^alpha P(o)!=0`, but it does not imply that (3.2) is algebraic or even
that it is the first nonzero radial coefficient.  Conversely, replacing
the radial direction by a rational direction makes the coefficient
algebraic but destroys the vanishing along the dilation images `[k]W`.

### TARGET RADIAL-COEFFICIENT DESCENT

In the identity stratum, prove one of the following:

1. a nonzero radial leading coefficient (3.2) has an algebraic norm or
   resultant controlled by the coordinate jets and compatible with the
   disk estimate;
2. a multivariate product formula uses one algebraic coordinate jet from
   note 163 while retaining the radial zero divisor;
3. failure of both constructions forces an algebraic radial-invariant
   obstruction of dimension at most `m`, excluded by note 157.

Once this target is supplied, Theorem 1.1 shows that the analytic ledger
of notes 42 and 45 remains strictly favorable, including `S=O(T)`.

## 4. Boundary

This note closes the analytic leading-order calculation only.  It does not
turn the transcendental expression (3.2) into an algebraic number.  That
descent, rather than a stronger Schwarz or Blaschke inequality, is the
remaining identity-anchor gate.

### Later minimal-envelope resolution and correction

Note 189 proves that when the exact radial envelope is minimal,
`c=alpha a` with algebraic `a`, division by `c_1^S` cancels `alpha^S` and
turns (3.2) into a nonzero algebraic number. Thus field-of-definition
descent is closed in that branch. The same note also shows that the scalar
coefficient retains factorial and frequency height; the claim above that
high `S` is analytically favorable must therefore be read before arithmetic
height. A pointed saturated Wronskian, not the scalar coefficient alone,
is still required.
