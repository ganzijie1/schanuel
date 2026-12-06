# Minimal-envelope radial coefficient descent

## 1. Algebraicity after projective normalization

Assume the minimal-envelope branch of note 186 and write

```text
c=alpha a,       a in K_0^m,       a_1!=0.      (1.1)
```

Let `P` have coefficients in a number field `K` containing `K_0`, and put

```text
f(t)=P(tc,exp(tc))=sum_(s>=0) b_s t^s.          (1.2)
```

Suppose `S=ord_0(f)<infinity`.

### THEOREM 1.1 -- PROJECTIVE RADIAL COEFFICIENT DESCENT

The normalized leading coefficient

```text
A_S=b_S/c_1^S
   =1/(S! a_1^S) (sum_i a_iD_i)^S P(o)          (1.3)
```

belongs to `K` and is nonzero.

### Proof

Since `sum_i c_iD_i=alpha sum_i a_iD_i` and
`c_1^S=alpha^S a_1^S`, the powers of the transcendental scalar `alpha`
cancel in (1.3). The remaining divided derivative is evaluated at the
algebraic point `o` and has coefficients in `K`. Nonvanishing follows from
the definition of `S`. QED.

Equivalently,

```text
g(t)=f(t)/(c_1t)^S                              (1.4)
```

extends holomorphically to zero and satisfies `g(0)=A_S in K^*`.

Thus `RADIAL-COEFFICIENT DESCENT` from note 164 is algebraically closed in
the minimal-envelope branch. It remains open in higher-envelope branches,
where the direction need not be a scalar multiple of an algebraic vector.

## 2. Exact optimized analytic ledger

Assume `f` has zeros of order `T` at `1,...,N` and exponential type at
most `tau`. Put

```text
Z=S+NT.                                         (2.1)
```

The leading-coefficient Blaschke bound gives

```text
log|A_S|
 <=H+D log(R+1)+tau R
   -S log|c_1|-S log R
   +T(log(N!)-N log R).                         (2.2)
```

Ignoring only lower-order polynomial terms, the optimal radius is

```text
R=Z/tau,                                        (2.3)
```

which is larger than `N` when `T>tau`. Substitution yields the main gain

```text
G(S)=Z log(Z/tau)-NT log N.                     (2.4)
```

For `S=0`, this is `NT log(T/tau)`. For `S>>NT`, it is asymptotic to
`S log(S/tau)`. Hence high anchor order is analytically favorable before
arithmetic normalization costs are included.

## 3. Scalar factorial-height barrier

Write

```text
P=sum_(b,nu) p_(b,nu)x^b y^nu.
```

Then (1.3) is explicitly

```text
A_S=sum_(b,nu; |b|<=S)
 p_(b,nu) (a^b/a_1^S)
 (nu dot a)^(S-|b|)/(S-|b|)!.                  (3.1)
```

Consequently the direct scalar height estimate contains

```text
h(A_S)
 <=h(P)+log(S!)+S log(C_a(L+1))+O_m(L log(S+1)). (3.2)
```

with a constant depending on the fixed algebraic direction and number
field. Using the ordinary derivative `S!A_S` removes the denominator in
(3.1), but adds `log(S!)` to the analytic upper bound. Thus scalar
renormalization only moves the factorial term; it does not remove it.

For `S>>NT` and `tau asymp L`, the analytic contribution is

```text
-S log(S/L),                                   (3.3)
```

whereas the product-formula lower bound from (3.2) pays both
`log(S!) asymp S log S` and `S log L`. Therefore the algebraicity theorem
alone does not yield a contradiction, even at very high anchor order.

### BARRIER 3.1 -- SCALAR LEADING COEFFICIENT IS NOT ENOUGH

Projective normalization cancels the transcendental scalar `alpha`, but a
single Taylor coefficient retains its factorial and frequency height. The
extra term `-S log R` is consumed by these arithmetic costs at the critical
scales of note 188.

## 4. Determinant normalization target

Note 176 proves that in a full confluent radial Wronskian the product of
factorials and the entire frequency discriminant can be saturated, leaving
normalized determinant height `O(L log L)` per rank. This is precisely the
normalization unavailable to the scalar coefficient (3.1).

### TARGET 4.1 -- POINTED SATURATED WRONSKIAN

Lift the nonzero projective coefficient `A_S` to a primitive minor of the
envelope-quotient dual chain such that:

1. its distinguished complex value obeys the optimized gain (2.4);
2. the common factorial and frequency divisor is removed as in note 176;
3. its normalized height is `o(G(S))` after summing all places;
4. the minor remains pointed, so saturation does not replace `A_S` by a
   determinant vanishing at the identity.

Theorem 1.1 solves the field-of-definition part of this target. Clauses
2--4 are now the exact arithmetic terminal problem.

