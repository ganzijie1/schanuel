# Kawashima prime-full recurrence and few-layer Bezout audit

Date: 2026-11-28

## 0. Verdict

For the endpoint-normalized `k=1` Kawashima rows, the primitive grade has an
exact all-`s` description as the least common denominator of explicit local
divided derivatives.  Those local coordinates satisfy an exact adjacent-layer
convolution recurrence.  This replaces the previous black-box denominator
calculation by a proof-ready local object.

It also gives a rigorous obstruction to the requested two-layer or
fixed-few-layer Euclidean strategy.  For every prime

```text
s/2 < p < s,                                        (0.1)
```

the grade `g_(s,q)` is divisible by `p` for every admissible layer `q` except
`q=p`.  Consequently any collection of layers whose endpoint grades have gcd
one must contain **every** prime in (0.1).  Its cardinality is therefore at
least

```text
pi(s-1)-pi(floor(s/2)) ~ s/(2 log s).               (0.2)
```

In particular, two or any fixed number of adjacent layers cannot have grade
one for all large `s`, regardless of the height of their resultant or Euclid
coefficients.

A stronger pattern is now proved: if `p^a<=q<p^(a+1)` and `p^a | q`, then
`p` does not divide `g_(s,q)`.  This "prime-full layer" lemma proves the
all-`s` gcd-one statement, because every prime that can occur has a
prime-full multiple in the cutoff interval.

```text
LOCAL_DIVIDED_DERIVATIVE_FORMULA:                 PROVED
ADJACENT_LAYER_LOCAL_CONVOLUTION:                 PROVED
LARGE_PRIME_MANDATORY_LAYER_OBSTRUCTION:          PROVED
FIXED_NUMBER_OF_ADJACENT_LAYERS_GRADE_ONE:       IMPOSSIBLE_ASYMPTOTICALLY
PRIME_FULL_INTEGRALITY_S_LE_16:                   VERIFIED_EXACT
PRIME_FULL_INTEGRALITY_ALL_S:                    PROVED
ALL_S_GCD_ONE:                                    PROVED
SHORT_SIMULTANEOUS_BEZOUT:                        OPEN
SCHANUEL_PROVED:                                  FALSE
```

## 1. Exact local coordinates

Put

```text
F_(s,q)(x)=1/[(x-q) product_(r=0)^(q-1)(x-r)^s].   (1.1)
```

At an old root `0<=h<q`, write

```text
(x-h)^s F_(s,q)(x)=sum_(m>=0) a_(s,q;h,m)(x-h)^m. (1.2)
```

The endpoint-normalized divided local coordinate in logarithmic channel `j`
is

```text
c_(s,q;h,j)=(q!)^s a_(s,q;h,s-j-1)/j!.            (1.3)
```

At the newest root, `c_(s,q;q,0)=1` and
`c_(s,q;q,j)=0` for `j>0`.  If `U_(s,q,j)(t)` denotes the endpoint-normalized
channel polynomial, then

```text
U_(s,q,j)(t)=sum_(h=0)^q c_(s,q;h,j)(1+t)^h.       (1.4)
```

The change from the coefficients in (1.4) to monomial coefficients is the
matrix `binom(h,d)`, which is triangular over the integers with diagonal one.
It and its inverse are integral.  Thus `p`-integrality is equivalent on the
two sides of (1.4), with no hidden cancellation.  It follows exactly that

```text
v_p(g_(s,q))
 =max_(0<=h<q, 0<=j<s) max(0,-v_p(c_(s,q;h,j))).   (1.5)
```

Equation (1.5) is an all-`s` exact valuation formula.  Its remaining
difficulty is estimating the coefficient of the reciprocal-distance product
in (1.2), not identifying which denominator is being measured.

Factoring the constant term makes that product explicit.  With
`m=s-j-1`, (1.3) is, up to a sign,

```text
 binom(q,h)^s (q-h)^(s-1) / j!
 times [z^m]
 (1-z/(q-h))^(-1)
 product_(0<=r<q,r!=h)(1+z/(h-r))^(-s).            (1.6)
```

This is the proposed starting point for a local valuation proof.

## 2. Exact adjacent-layer recurrence

The source rational functions satisfy

```text
F_(s,q+1)(x)/F_(s,q)(x)
 =1/[(x-q)^(s-1)(x-q-1)].                          (2.1)
```

For an old root `h<q`, let

```text
K_(s,q,h;r)=[z^r]
 (h-q+z)^(-(s-1))(h-q-1+z)^(-1).                  (2.2)
```

Multiplication of Taylor series in (1.2), together with
`((q+1)!/q!)^s=(q+1)^s`, gives the exact recurrence

```text
(q+1)!^s a_(s,q+1;h,m)
 =(q+1)^s sum_(r=0)^m
   (q!)^s a_(s,q;h,m-r) K_(s,q,h;r).               (2.3)
```

This is fraction-free before a global denominator is chosen.  It is also more
informative than the full-packet transfer coefficient `1/(q+1)^s`: it records
exactly which old-root Taylor coefficients create each new denominator.

The kernel itself is explicit:

```text
K_(s,q,h;r)
 =sum_(u+v=r)
   (-1)^u binom(s+u-2,u)/(h-q)^(s-1+u)
   (-1)^v/(h-q-1)^(v+1).                           (2.4)
```

Equations (2.3)--(2.4) are a genuine adjacent-layer recurrence for exact
`p`-adic auditing.  They do not by themselves give a short Euclid relation,
because the new kernel contains both consecutive distance denominators.

## 3. A rigorous large-prime witness

Take `h=0` and `j=s-1`, so `m=0` in (1.3).  The constant in (1.6) gives

```text
c_(s,q;0,s-1)=+- q^(s-1)/(s-1)!.                  (3.1)
```

Let `s/2<p<s`.  Then `v_p((s-1)!)=1`.  Since every admissible `q<s` also
satisfies `q<2p`, one has `p|q` exactly when `q=p`.  Therefore

```text
v_p(c_(s,q;0,s-1))=-1  if q!=p.                   (3.2)
```

By the unimodularity behind (1.5), this denominator cannot disappear in the
monomial coordinates.  Hence `p|g_(s,q)` for every `q!=p`.  At `q=p`, exact
prime-full integrality is needed to conclude `p` is absent; for this special
large-prime case it follows directly from (1.6): every distance has
`p`-valuation at most one, while `binom(p,h)` supplies one factor of `p` for
`0<h<p`, and the endpoint cases supply `p^(s-1)`.  Distributing at most
`s-1` derivative degrees and using `j+m=s-1` clears the sole possible
`p`-denominators.  Thus `p` is absent precisely at `q=p`.

Any grade-one layer set must consequently contain all primes in (0.1), proving
(0.2).  In particular, a resultant of `q` and `q+1` cannot solve the endpoint
problem except at small accidental ranks.

## 4. Prime-full integrality and all-`s` gcd one

Let

```text
p^a <= q < p^(a+1).                                (4.1)
```

Then

```text
p^a | q  ==>  v_p(g_(s,q))=0.                      (4.2)
```

Here is a termwise proof.  Since `p^a|q` and `q<p^(a+1)`, one has
`v_p(q)=a`.  Fix `h<q` and put `t=v_p(q-h)<=a`.  The integral identity

```text
binom(q,h)=q/(q-h) binom(q-1,h)                    (4.3)
```

gives `v_p binom(q,h)>=a-t`.  The constant factor in (1.6) therefore has
valuation at least

```text
s(a-t)+(s-1)t=sa-t >= a(s-1).                      (4.4)
```

Every node distance in (1.6) has absolute value at most `q`, hence valuation
at most `a`.  A monomial contributing to `[z^m]` has total
reciprocal-distance degree `m`, so its entire denominator loss is at most
`am`; all generalized binomial coefficients in the expansion are integers.
The divided factor `1/j!`, where `m+j=s-1`, costs at most

```text
v_p(j!) <= j <= aj.                                 (4.5)
```

Thus the total loss satisfies

```text
am+v_p(j!) <= a(m+j)=a(s-1),                       (4.6)
```

and is covered term by term by (4.4).  This includes `h=0`, where `t=a`
and the constant factor is `q^(s-1)`.  Every local coordinate (1.3) is
therefore `p`-integral, and (1.5) proves (4.2).

No prime larger than `s-1` can occur in a grade: all distance denominators
are at most `q<s`, and the only divided factorial is `j!` with `j<=s-1`.
For each `p<=s-1`, choose the largest
multiple

```text
q_p=floor((s-1)/p^a) p^a < s,                     (4.7)
```

where `p^a` is the largest power at most `s-1`.  Then `q_p` is prime-full and
`q_p>=(s-1)/2`.  The cutoff is exactly `q0=floor(s/2)`, so integrality gives
`q_p>=q0`.  Equation (4.2) makes `g_(s,q_p)` a `p`-adic unit.  This holds for
every possible prime divisor, and proves

```text
gcd_(q0<=q<s) g_(s,q)=1                            (4.8)
```

for every `s>=3`.

## 5. Consequence for short simultaneous Bezout

The mandatory-layer theorem changes the architecture of any prospective
short certificate:

```text
two/fixed adjacent rows -> impossible,
prime-indexed many-row cover -> arithmetically necessary.              (5.1)
```

A scalar CRT combination across the mandatory prime layers can force endpoint
one, but its naive coefficient modulus is the product of the complementary
prime powers and simply reintroduces the large height.  The useful missing
identity must therefore act on the **whole row vectors** in (1.4), exploit the
convolution (2.3), and share coefficients across many primes at once.  Gcd one
alone does not supply such an Archimedean estimate.

The recurrence suggests using a product tree rather than sequential Euclid:
combine prime-full layers in balanced blocks and reduce after each convolution
in the unimodular binomial basis.  This is a concrete algorithmic direction,
but no `o(s^2)` coefficient bound has been proved.  It must remain separate
from the exact local and mandatory-layer theorems above.

## 6. Reproducibility

Run

```text
python computations/check_t4_h3_kawashima_primefull_recurrence.py
```

The checker verifies (1.3)--(1.5), the exact convolution (2.3), the large-prime
witness, finite prime-full integrality diagnostics, and the elementary
valuation inequalities in the all-`s` proof.  The finite checks validate
indexing and signs; the proof of (4.2) is the termwise argument above.
