# A universal graded lift for every extreme boundary tail

## 1. Actual tails and their Appell symbols

For boundary degree `c>=1`, the negative extreme tail is

```text
G_c(s,z)=s^c(1+sz)^(-c)A(z).                      (1.1)
```

Write

```text
G_c=sum_(h>=0)s^h g_(c,h)(z).
```

Then, with `g_(c,h)=0` for `h<c`,

```text
g_(c,h)=(-1)^(h-c)binom(h-1,c-1)z^(h-c)A.         (1.2)
```

Let `Q=P(partial_z)`. On the `lambda_v` frequency block, let
`b_(v,n)` be the canonical Appell polynomials of note 62, so that

```text
Q(exp(lambda_v z)b_(v,n))
 =n exp(lambda_v z)b_(v,n-1).                     (1.3)
```

The refined Appell symbol of (1.2) is

```text
gamma_(c,h,v)=(-1)^(h-c)binom(h-1,c-1)
               exp(lambda_v z)b_(v,h-c).          (1.4)
```

The actual monomial `z^(h-c)exp(lambda_v z)` differs from a nonzero scalar
multiple of (1.4) by lower Appell degree. Thus (1.4) is the associated-
graded tail, not the original tail itself.

## 2. The two-layer symbol identity

For `b>=2`, put

```text
C_b=(2b)!/(b-2)!.                                  (2.1)
```

### THEOREM 2.1 -- UNIVERSAL GRADED EXTREME-TAIL LIFT

For every `b>=2`, `c>=1`, and frequency block `v`,

```text
Q^(b+2)gamma_(c,2b+1,v)
 -(-1)^b C_b gamma_(c,b-1,v)=0.                   (2.2)
```

Consequently (2.2) is an exact relation in the refined Weyl--Appell
associated graded for every linear combination of negative extreme tails.

### Proof

If `c>=b`, then the Appell degree in the first term is

```text
2b+1-c<=b+1,
```

so `Q^(b+2)` kills it; the second term is also zero because `b-1<c`.

Let `c<=b-1`. The two surviving Appell polynomials in (2.2) have the same
degree `b-1-c`. Their coefficient ratio is

```text
(-1)^(b+2)
 binom(2b,c-1)(2b+1-c)!/(b-1-c)!
 / binom(b-2,c-1)
=(-1)^b (2b)!/(b-2)!.                             (2.3)
```

This is exactly the coefficient subtracted in (2.2).

## 3. First cases

For `b=3`, Theorem 2.1 gives the refined-symbol identity

```text
Q^5 gamma_(c,7)+720 gamma_(c,2)=0.                (3.1)
```

For `b=5`, it gives

```text
Q^7 gamma_(c,11)+604800 gamma_(c,4)=0.            (3.2)
```

Equation (3.1) is the associated-graded model of the `b=3` relation whose
exact finite-field lift was certified in note 67. Equation (3.2) predicts
the first two-layer symbol for the next odd tail.

The case `b=1` is exceptional because `b-1=0`; its actual lift is the
commutator relation of Theorem 4.1 in note 62.

## 4. Pullback to ordinary monomials

On the `lambda_v` block, put

```text
c_v=P'(lambda_v).
```

Since

```text
b_(v,n)=c_v^(-n)z^n+lower polynomial degree,       (4.1)
```

pulling (2.2) back to the ordinary monomial basis cancels the highest
polynomial degree in

```text
Q^(b+2)g_(c,2b+1)
 -(-1)^b C_b c_v^(b+2)g_(c,b-1),                  (4.2)
```

but generally leaves lower Appell-degree terms. Operatorially the scalar
`c_v^(b+2)` is represented on the semisimple frequency symbol by
`P'(D)^(b+2)`.

### COROLLARY 4.1 -- STRICTLY TRIANGULAR RESIDUAL

The residual after (4.2) has strictly smaller Appell degree than
`b-1-c` on every frequency block. Hence it can only be cancelled by earlier
steps of the refined boundary filtration.

This is the precise triangular input needed for filtered lifting. It is not
an assertion that (4.2) is already an exact relation of the original
Stirling matrix.

## 5. Interpretation of the finite tests

The whole-layer checker

```text
tools/check-logproduct-odd-symbol-lifts.py
```

successfully lifts the raw `b=3` target for `L=3,4,5`, but the analogous
raw constraint fails for `b=5,L=5`: the lower-boundary rank changes from
`2134` to `2135`. Fixing only the highest raw derivative block fails in the
same way.

These failures are consistent with Theorem 2.1:

1. pulling the Appell symbol back adds same-layer terms of smaller Appell
   degree, which both raw tests forbid;
2. at `L=5`, the test order is `7B=77`, while the matrix saturates at order
   `65`, so it is also in the terminal source-truncation regime.

The failed tests rule out the naive identification of an Appell symbol with
a whole raw layer. They do not contradict the graded lift (2.2).

## 6. Interaction with parity

Theorem 2.1 exists for both even and odd `b`. It constructs a relation in
the refined extreme-tail symbol but does not decide whether its lift is a
new minimal class. The Veronese theorem of note 63 supplies that decision:

```text
b even -> reflexively free class -> the lift is a boundary,
b odd  -> odd MCM class          -> the lift is a new periodic class.
```

Thus the binomial identity and the `A_1` divisor class play complementary
roles:

```text
Theorem 2.1 constructs the graded lift;
Veronese parity determines its homology class.      (6.1)
```

## 7. Pullback target

### TARGET APPELL-PULLBACK-TRIANGULARITY

Recursively pull (2.2) from the canonical Appell basis to the original
integral Stirling basis and prove:

1. every residual has strictly smaller Appell degree and is removed after
   finitely many steps;
2. all correction coefficients are triangular polynomials in
   `P'(av),P''(av),...`;
3. after multiplying by explicit products of
   `P'(av)=a^(B-1)(-1)^(B-1-v)v!(B-1-v)!`, the relation is integral;
4. its factorial content cancels against the divided-power row
   normalization, leaving height `O(B log B)` per block.

Existence of the leading refined-symbol relation is proved by Theorem 2.1.
The remaining problem is the finite triangular pullback, not the binomial
identity itself.