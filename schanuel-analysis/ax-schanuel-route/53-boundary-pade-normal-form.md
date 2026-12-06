# Boundary Padé normal form for the log-product anchor

## 1. Radial jets as one formal pullback

Assume that

```text
a=log(2)log(3)
```

is algebraic, and write `c_1=log(2)`, `c_2=a/c_1=log(3)`.  For

```text
P=sum_(0<=i,j<=L) x_1^i x_2^j Q_(i,j)(y_1,y_2),
```

define, for every positive integer `k`,

```text
F_(k,P)(w,s)
 =P(k(1+w)s, k(1+w)a/s,
    2^k exp(ksw), 3^k exp(kaw/s)).
```

The change of variables `w=exp(tau)-1` has an invertible triangular Taylor
matrix at the origin.  The flow formula for the radial vector field gives:

### LEMMA 1.1

The conditions

```text
R^q P restricted to [k]W_a is zero,  0<=q<T,
```

are equivalent to

```text
F_(k,P)(w,s)=O(w^T)
```

as a Laurent-series-valued germ in `w` at zero.

This replaces iterates of a derivation by ordinary Hermite jets at the
single formal center `w=0`.

## 2. Exact matrix entry

For the monomial

```text
M=x_1^i x_2^j y_1^u y_2^v,
```

put `d=i+j`.  Its pullback is

```text
F_(k,M)(w,s)
 =k^d a^j s^(i-j) (1+w)^d 2^(ku)3^(kv)
  exp(kw(us+va/s)).
```

Consequently, the coefficient of `w^q s^n` is

```text
2^(ku)3^(kv)
 sum_(p,r>=0)
   binom(d,q-p-r) u^p v^r
   k^(d+p+r) a^(j+r)/(p!r!),
```

where the sum is restricted by

```text
p+r<=q,
q-p-r<=d,
n=i-j+p-r.
```

All entries lie in the fixed algebraic coefficient field.  The script

```text
tools/check-logproduct-boundary-pullback.py
```

constructs this matrix independently and verifies, modulo `1000003`, that
its row space equals the row space obtained from direct radial iteration in
all regression cases, including the codimension-one case
`(L,N,T)=(2,4,6)`.

## 3. The anchor is a common boundary value

At the non-formal point

```text
(w,s)=(-1,c_1),
```

the additive coordinates in every `F_(k,P)` are zero, while

```text
2^k exp(-k c_1)=1,
3^k exp(-k a/c_1)=1.
```

Therefore:

### THEOREM 3.1 (boundary identity)

For every `k>=1` and every polynomial `P`, one has

```text
F_(k,P)(-1,c_1)=P(0,0,1,1)=P(o).
```

The relative-anchor problem is thus exactly a boundary Hermite--Padé
problem: separate evaluation at the common boundary `w=-1` from the first
`T` vector-valued Taylor coefficients at `w=0` for the centers
`k=1,...,N`.

## 4. Why the transcendental boundary parameter is harmless

The number `c_1` is transcendental by Hermite--Lindemann.  Since
`c_2=a/c_1`, every scalar derivative at an integer center is a Laurent
polynomial in `c_1` with algebraic coefficients.  Hence it vanishes if and
only if all of its Laurent coefficients vanish.  In particular, for an
arithmetic polynomial `P`, the following are equivalent:

```text
f_P(t)=P(t c,exp(t c)) has order at least T at k;

F_(k,P)(w,s)=O(w^T) coefficientwise in s.
```

This equivalence is special to the hypothetical algebraic relation
`c_1c_2=a`; it turns one transcendental scalar condition into the full
algebraic relative condition on `W_a`.

## 5. Exact low-degree model

For `(L,N,T)=(1,1,4)`, exact rational elimination gives the anchored kernel
element

```text
P=((y_1-2)^2/(4y_1))*((y_2-3)^2/y_2).
```

It satisfies `P(o)=1`.  Each factor has radial order two on `W_a`, so their
product has radial order four.  This explains the first nontrivial rank
computation without relying on reduction modulo a prime.

For several centers the boundary kernel elements no longer factor into
separate one-variable terms.  Exact elimination at `(L,N,T)=(1,4,2)` gives
a 33-term element, showing that the multicenter phenomenon is genuinely a
Hermite--Padé coupling rather than a product of local factors.

## 6. The sharpened target

### TARGET BOUNDARY-PADE-NORMALITY

Let `V_L` be the box space of note 47 and let

```text
H_(L,N,T):V_L
 -> direct_sum_(1<=k<=N,0<=q<T) K[s,s^(-1)]
```

send `P` to the coefficients `[w^q]F_(k,P)`.  Prove that

```text
ker H_(L,N,T) != 0
```

implies that boundary evaluation

```text
P |-> F_(k,P)(-1,c_1)=P(o)
```

is nonzero on the kernel.

The theorem must use the distinct positive frequencies

```text
2^u3^v,  -L<=u,v<=L.
```

It is false for arbitrary torus bases: exact finite-field tests already
produce anchor failures when both bases are `1`, and also in some cases
when the two bases coincide.  Thus ordinary dimension counting or a generic
vector-valued Padé theorem is insufficient; the required input is a
confluent-Casoratian normality theorem for the multiplicatively independent
frequency grid.

## 7. Consequence

`BOUNDARY-PADE-NORMALITY` is equivalent to `LOGPRODUCT-RADIAL-ANCHOR`, but
has three advantages:

1. the derivation has disappeared from the matrix;
2. the anchor is an explicit common boundary value, not an external
   abstract functional;
3. every entry factors into a binomial part, a polynomial in `u,v,k`, and
   the Casoratian frequency `2^(ku)3^(kv)`.

This is the form in which a determinant proof, a discrete multiple
orthogonality argument, or a relative Nesterenko induction can be attempted.
