# All-s primitive-content residue audit

Date: 2026-11-28

## 0. Verdict

For every `s`, the full-order exponential Hermite--Pade relation has an
explicit residue formula whose rational coefficient denominators give the
endpoint order exactly.  This yields two uniform finite-place theorems:

1. every obstruction prime is strictly smaller than `s`;
2. at full order `s^2`, primitive content is the least common multiple of
   the denominators in a closed derivative formula.

These statements separate rational perfectness from integral
primitiveness.  They do not prove a quadratic primitive truncation for an
infinite sequence of `s`; that stronger step remains open.

```text
ALL_S_EXPONENTIAL_RESIDUE_COEFFICIENT_FORMULA:        PROVED
FULL_ORDER_CONTENT_EQUALS_RESIDUE_DENOMINATOR_LCM:   PROVED
OBSTRUCTION_PRIMES_STRICTLY_BELOW_S:                 PROVED
FULL_CONFLUENT_VANDERMONDE_DETERMINANT:              PROVED
FULL_ORDER_COMMON_DENOMINATOR_BOUND:                 PROVED
INFINITE_S_QUADRATIC_PRIMITIVE_SUBSEQUENCE:           OPEN
UNIFORM_QUADRATIC_PRIMITIVE_ORDER_LOWER_BOUND:        OPEN
PRIMITIVE_SEED_LOG_HEIGHT_LITTLE_O_ACTIVE_ORDER:      OPEN
SCHANUEL_PROVED:                                      FALSE
```

## 1. Exact rational perfect system

Put

```text
P_s(x)=product_(j=0)^(s-1)(x-j)^s,
G_(s,k)(x)=1/((x-s) product_(0<=j<s,j!=k)(x-j)^s).   (1.1)
```

The finite-residue identity from the preceding audit is

```text
e^(sz)+sum_(k=0)^(s-1) A_(s,k)(z)e^(kz)=O(z^(s^2)), (1.2)
```

where `deg A_(s,k)<s`.  Leibniz's rule at the order-`s` pole gives the
coefficient formula

```text
[z^m]A_(s,k)(z)
 =(s!)^s/(m!(s-1-m)!) G_(s,k)^(s-1-m)(k)            (1.3)
```

for `0<=m<s`.  Equivalently, with `y=x-k`,

```text
[z^m]A_(s,k)(z)
 =(s!)^s/m! [y^(s-1-m)]
   1/((k-s+y) product_(j!=k)(k-j+y)^s).              (1.4)
```

All quantities in (1.3)--(1.4) are explicit rational numbers.  The
vanishing in (1.2) follows because the denominator in the residue integral
has degree `s^2+1`, so all moments of degree below `s^2` have zero residue at
infinity.

This is the classical type-I exponential perfect system.  Results on
diagonal exponential Hermite--Pade approximation establish the same
rational perfectness and its asymptotics; they do not by themselves assert
primitive integral content.

## 2. Exact full-order primitive content

At order `N=s^2`, the `s^2` lower-node coefficients in (1.2) are unique once
the coefficient of `e^(sz)` is fixed to one.  The binomial change between
`e^(kz)` and `(e^z-1)^j` is integral unimodular.  Therefore the least
positive integer endpoint multiplier is exactly

```text
d_s(s^2)=lcm_(0<=k,m<s)
          denominator([z^m]A_(s,k)(z)).              (2.1)
```

This is an all-`s` primitive-content formula.  It is explicit but is not a
simple product formula: cancellations inside the derivatives in (1.3)
matter prime by prime.

For example, exact evaluation gives

```text
s   d_s(s^2)
2   1
3   2
4   3^3
5   2^6 3^4
6   2^2 5^5
7   2^10 3^5 5^6
8   3^5 5^7 7^7
9   2^21 5^7 7^8
10  2^16 3^18 7^9.                                  (2.2)
```

The missing primes in individual rows illustrate why determinant size or
rational perfectness cannot replace the content computation.

## 3. Uniform exclusion of large primes

Let `J_s` be the square `s^2` by `s^2` ordinary-jet matrix

```text
J_s[h;(k,r)]=(h)_r k^(h-r),
0<=h<s^2, 0<=k,r<s.                                 (3.1)
```

The confluent Vandermonde determinant is

```text
|det J_s|
 =product_(k=0)^(s-1) product_(r=0)^(s-1) r!
  *product_(0<=i<j<s)(j-i)^(s^2).                   (3.2)
```

Every prime divisor of (3.2) is strictly smaller than `s`.  Hence for any
prime `p>=s`, the full matrix is invertible over `F_p`.  Its first `N` rows
are linearly independent for every `N<=s^2`, so some old `N` by `N` minor is
a `p`-adic unit.  Consequently

```text
v_p(d_s(N))=0 for every p>=s and N<=s^2.             (3.3)
```

Thus every primitive-content question is reduced, uniformly and exactly,
to the finite list of primes `p<s`.  This is stronger than merely observing
small obstruction primes in finite computations.

The argument also explains why a rank theorem over characteristic zero is
insufficient: for `p<s`, derivative factorials and node collisions make
the full confluent determinant singular modulo `p`, and higher `p`-adic
determinantal valuations, not only rank modulo `p`, decide (2.1).

## 4. Common denominator and coefficient bounds

Let `L_s=lcm(1,...,s)`.  In (1.4), expand each factor by

```text
(a+y)^(-u)=sum_(v>=0)(-1)^v binom(u+v-1,v)y^v/a^(u+v).
```

For a coefficient of degree at most `s-1`, the total exponent of all node
differences in a denominator is at most `s^2`.  Every nonzero difference
divides `L_s`, and the remaining `m!` divides `s!`.  Hence

```text
d_s(s^2) divides s! L_s^(s^2).                      (4.1)
```

Using only `L_s|s!` gives the elementary estimate

```text
log d_s(s^2)=O(s^3 log s).                           (4.2)
```

The sum of the absolute majorants for the coefficient extraction in (1.4)
is bounded by a binomial coefficient with upper argument `O(s^2)`.  Thus
the rational coefficients before denominator clearing satisfy

```text
log max |[z^m]A_(s,k)|=O(s^2 log s),                 (4.3)
```

and clearing by the uniform denominator in (4.1) gives an integral
multiple with logarithmic height `O(s^3 log s)`.

This bound concerns a relation with endpoint multiplier `d_s(s^2)`, not a
primitive seed with multiplier one.  It therefore cannot be used as the
missing Schanuel finite-place inequality.  It is also not `o(s^2)`.

## 5. Modular criterion and remaining bottleneck

For a truncation `N`, write `Delta_N(J)` for the top determinantal divisor
and let `J^+` adjoin the endpoint column.  Then

```text
v_p(d_s(N))
 =v_p(Delta_N(J))-v_p(Delta_N(J^+)).                 (5.1)
```

By (3.3), only `p<s` need be checked.  A proof of a uniform quadratic lower
bound would therefore require, for each small prime, equality of the two
determinantal valuations through `N>=c s^2`.  Equality of ranks modulo `p`
alone is not enough when both determinantal divisors are divisible by `p`.

The residue formula turns this into an explicit finite problem, but no
recurrence proving those valuation equalities uniformly in `s` was found.
In particular, the finite sequence of maximal primitive orders reported in
the preceding audit remains evidence, not an infinite-subsequence theorem.

## 6. Literature boundary

The rational exponential perfect-system background is consistent with:

- F. Wielonsky, *Asymptotics of Diagonal Hermite-Pade Approximants to
  e^z*, J. Approx. Theory 90 (1997), 283--298.
- F. Wielonsky, *Hermite-Pade Approximants to Exponential Functions and an
  Inequality of Mahler*, J. Number Theory 74 (1999), 230--249.
- P. B. Borwein, *Quadratic Hermite-Pade Approximation to the Exponential
  Function*, Constr. Approx. 2 (1986), 291--302.

Those works supply explicit/asymptotic rational approximation machinery.
The ordinary-derivative integral content in (2.1) is the additional issue
needed here.

## 7. Reproduction

Run

```powershell
python computations/check_t4_h3_all_s_primitive_content_residue.py
```
