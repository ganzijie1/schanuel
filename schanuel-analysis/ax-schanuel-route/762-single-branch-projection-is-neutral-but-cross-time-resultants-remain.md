# 762. Single-branch projection is neutral, but cross-time resultants remain

The full Kummer discriminant of Note 761 cannot be converted into a free
selected-real-branch gain. Galois projection pays exactly the derivative
denominators behind the discriminant. The remaining arithmetic structure is
instead the system of pairwise binomial resultants between distinct rational
times.

## 1. The branch-projector denominator

Let

```text
f(T)=T^n-2^m,
f(alpha)=0.
```

In a splitting algebra, the idempotent selecting the branch `alpha` is

```text
e_alpha(T)=f(T)/[(T-alpha)f'(alpha)],
f'(alpha)=n alpha^(n-1).                                      (1.1)
```

For the second Kummer polynomial `g(U)=U^m-3^n`, the selected branch
projector has denominator

```text
g'(beta)=m beta^(m-1).                                        (1.2)
```

The double projector is their tensor product. Products of the conjugates of
(1.1)--(1.2) generate the derivative factors in the discriminant (2.3) of
Note 761. Thus isolating the positive real branch by a rational trace-dual
functional repays the same ramification mass that one hoped to use.

This is a precise no-go statement for a one-node strategy:

```text
full discriminant + rational branch projector
does not yield an uncharged primitive-content gain.            (1.3)
```

The analytic ECT sign still proves that the chosen real minor is nonzero, but
it does not make that branch arithmetically rational.

## 2. Pairwise binomial resultants

For positive integers `a,b` and constants `A,B`, with `g=gcd(a,b)`,

```text
|Res_X(X^a-A,X^b-B)|
 =|A^(b/g)-B^(a/g)|^g.                                        (2.1)
```

For two reduced rational times

```text
r=m/n,  r'=m'/n',
```

this gives

```text
|Res(A^n-2^m,A^(n')-2^(m'))|
 =|2^(m n'/g)-2^(m' n/g)|^g,
g=gcd(n,n'),                                                   (2.2)

|Res(B^m-3^n,B^(m')-3^(n'))|
 =|3^(n m'/h)-3^(n' m/h)|^h,
h=gcd(m,m').                                                   (2.3)
```

Distinct reduced fractions make both differences nonzero. Their exponent
differences are opposite manifestations of

```text
Delta=m n'-m'n.                                                (2.4)
```

The integer `Delta` is the Farey determinant of the two rational times.

## 3. Arithmetic Vandermonde interpretation

For a packet of Kummer polynomials, the determinant of the Chinese-remainder
evaluation map factors into:

- the discriminant of each individual Kummer block;
- the pairwise resultants (2.2)--(2.3).

The first class is branch-projector neutral by Section 1. The second class is
genuinely inter-time: it measures arithmetic separation between different
binomial ideals and cannot be assigned to one node independently.

After the two Newton transforms, the same factors occur because all basis
changes are integral unimodular. Therefore the remaining content question
can be stated without basis ambiguity.

## 4. Comparison with the selected real branches

At the positive branches,

```text
alpha_r=2^r,
beta_r=3^(1/r).
```

For nearby fractions,

```text
alpha_r-alpha_(r')
 ~ (log 2)2^r(r-r'),

beta_r-beta_(r')
 ~-(log 3)3^(1/r)(r-r')/r^2.                                  (4.1)
```

The full resultants multiply the corresponding differences over all Kummer
conjugates, while the real Hermite determinant uses only the differences
and higher confluent analogues on the selected positive trajectory. The ECT
theorem of Note 760 certifies that this selected determinant has the required
nonzero sign.

The arithmetic target is now a relative resultant estimate:

```text
compare the product of (2.2)--(2.3) over the cusp packet with the
archimedean size of the selected positive-branch Hermite determinant,
after the individual discriminant/projector factors are cancelled.        (4.2)
```

A strict excess in (4.2), rather than the one-node discriminant, is the
candidate primitive-content saving at the Philippon wall.

## 5. Farey-neighbour structure

For neighbouring reduced fractions, `|Delta|=1`. Equations (2.2)--(2.3)
then reduce to differences of integral powers whose exponents are separated
by the smallest possible nonzero amount. This makes Farey-ordered cusp
packets natural for two reasons:

1. their selected real nodes are tightly controlled analytically;
2. their pairwise arithmetic separation is encoded by explicit integers
   `2^u-1` and `3^v-1` after removing the smaller power.

The next ledger must decide whether a full Farey packet, a neighbour chain,
or a sparse subpacket maximizes the relative excess (4.2) after height costs.

## Machine check

`tools/check_cross_time_binomial_resultants.py` verifies (2.1)--(2.3) by
exact symbolic resultants for small coprime rational-time pairs.

## Status

- `NO-GO`: a rational projector onto one real Kummer branch repays the
  individual discriminant gain through `f'(alpha)g'(beta)`.
- `THEOREM`: the cross-time resultants are exactly (2.2)--(2.3).
- `REDIRECTION`: primitive content must be sought in inter-time resultant
  products relative to the selected real Hermite determinant.
- `TARGET`: optimize and estimate the relative resultant ledger (4.2) on a
  cusp-compatible Farey packet.

