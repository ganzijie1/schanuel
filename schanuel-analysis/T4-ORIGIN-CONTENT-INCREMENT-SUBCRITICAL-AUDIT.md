# T4 origin-content increment: large-prime closure and small-prime gate

Date: 2026-11-27

## 0. Verdict

The common origin-content increment

```text
gamma_T=a_(A,B-1,T)/a_(A,B,T)
```

has now been computed exactly at every prime `p>B`.  Its entire large-prime
part is bounded by a factorial quotient whose logarithm is `o(T)` at the
active scales.  Thus a possible critical contribution can only come from
the moving set of small primes `p<=B`.

The same factorial quotient bounded the *whole* increment in the original
finite scan, but a later explicit product-polynomial certificate disproves
that strengthening at `(A,B,T,p)=(11,8,47,3)`.

```text
LARGE_PRIME_CHARACTERISTIC_INCREMENT:              PROVED
LARGE_PRIME_ORIGIN_CONTENT_SUBCRITICAL:             PROVED
SMALL_PRIME_ORIGIN_CONTENT_SUBCRITICAL:             OPEN
HIGH_MULTIPLICITY_FACTORIAL_QUOTIENT_DIVISIBILITY:  FALSE
ORIGIN_CONTENT_INCREMENT_SUBCRITICAL:               NOT_PROVED
SCHANUEL_PROVED:                                    FALSE
```

## 1. Characteristic increments

Put `q=A+1`, let `S_B={0,...,B}`, and let `O_(A,B,T)` be the `T` by
`q(B+1)` ordinary-derivative jet matrix

```text
O[n;(i,j)]=(n)_i j^(n-i),
0<=n<T, 0<=i<=A, 0<=j<=B.                          (1.1)
```

Write `Delta_(A,B,T)` for the gcd of its full-rank `T` by `T` minors and

```text
a_(A,B,T)=Delta_(A,B,T+1)/Delta_(A,B,T).            (1.2)
```

The return-lattice calculation in the Christoffel audit identifies

```text
gamma_T=a_(A,B-1,T)/a_(A,B,T),                     (1.3)
```

for `T<qB`.  In particular `gamma_T` is a positive integer.

## 2. A prefix-compatible confluent Newton basis

Let `M=B+1`,

```text
P_M(x)=product_(l=0)^(M-1)(x-l),
n=rM+j, 0<=j<M,
G_n(x)=P_M(x)^r product_(l=0)^(j-1)(x-l).           (2.1)
```

Every `G_n` is monic of degree `n`.  Replacing the monomial rows of the
jet matrix by `G_0,...,G_(T-1)` is therefore a unit lower-triangular
integer row operation and preserves every determinantal divisor.

Order the jet columns as

```text
(0,0),...,(0,M-1),(1,0),...,(1,M-1),... .          (2.2)
```

The row of `G_(rM+j)` has two elementary properties.

First, every entry is divisible by `r!`.  At any node `l`, the polynomial
has a zero of order at least `r`.  Derivatives below order `r` vanish, and
for `i>=r` the value is `i!` times an integer Taylor coefficient, hence is
divisible by `r!`.

Second, all columns preceding `(r,j)` vanish, while the diagonal entry is

```text
G_(rM+j)^(r)(j)
 =r! [product_(l!=j)(j-l)]^r product_(l<j)(j-l).    (2.3)
```

If `p>B=M-1`, every difference in (2.3) is a `p`-adic unit.  Dividing row
`n` by `floor(n/M)!` therefore makes the leading `T` by `T` minor a
`p`-adic unit.  The row divisibility gives the reverse inequality for
every full-rank minor.  This proves the exact prefix formula

```text
v_p Delta_(A,B,T)
 =sum_(n=0)^(T-1) v_p(floor(n/(B+1))!),   p>B.      (2.4)
```

Taking one filtration increment gives

```text
v_p a_(A,B,T)=v_p(floor(T/(B+1))!),       p>B.      (2.5)
```

This proof uses ordinary derivatives throughout.  It does not import a
divided-difference or removed-ordering formula.

## 3. Exact large-prime part of `gamma_T`

Set

```text
r=floor(T/B),  s=floor(T/(B+1)).                    (3.1)
```

Applying (2.5) to the two node sets in (1.3) gives

```text
v_p(gamma_T)=v_p(r!/s!),                 p>B.       (3.2)
```

Consequently, if `gamma_(>B)` denotes the part of `gamma_T` supported on
primes greater than `B`, then

```text
log gamma_(>B)
 <=log(r!/s!)
 <=(r-s)log r
 <=(T/[B(B+1)]+1)log T.                            (3.3)
```

At the active scales

```text
B asymp N^(3/5),  T asymp N^(27/20),                (3.4)
```

the right side is `O(N^(3/20) log N)=o(T)`.  The large-prime part of
`OriginContentIncrementSubcritical` is therefore closed rigorously.

The exact remaining interface is

```text
SmallPrimeOriginContentIncrement:
  sum_(p<=B) v_p(gamma_T) log p=o(T).                (3.5)
```

No estimate in this audit proves (3.5).

## 4. High-multiplicity factorial-quotient conjecture is false

The original compact scans suggested the stronger statement

```text
gamma_T divides floor(T/B)!/floor(T/(B+1))!         (4.1)
```

whenever

```text
q=A+1 >= 2 ceil(T/B).                               (4.2)
```

This statement is false.  The exact counterexample audit gives

```text
(A,B,T,p)=(11,8,47,3),
q=12=2 ceil(47/8),
gamma_47=3,
floor(47/8)!/floor(47/9)!=1.                       (4.2a)
```

Thus neither high multiplicity nor the factorial quotient removes every
small-prime increment.

The reproducible compact scan

```text
1<=A<=9, 2<=B<=6,
1<=T<=min(25,(A+1)B-1)
```

contains 814 exact shapes.  Among the 495 shapes satisfying (4.2), there
is no failure of (4.1).  Outside that range there are 79 failures; the
first is

```text
(A,B,T)=(1,4,7),  gamma_T=9,
floor(T/B)!/floor(T/(B+1))!=1.                      (4.3)
```

Thus the early scan already showed that (4.1) is false without a genuine
high-multiplicity hypothesis.  A
larger exploratory scan with `A<=15`, `B<=7`, and `T<=35` tested 2416
shapes, including 1631 satisfying (4.2), again with no high-multiplicity
failure.  Its bounds stop at `B=7`, so it misses the rigorous `B=8`
counterexample (4.2a).  The scan is evidence only for its finite range.

The finite-difference change of node columns

```text
z^i exp(jz)  ->  z^i(exp(z)-1)^h,
0<=h<=B,                                             (4.4)
```

is unimodular.  Since `exp(z)-1=z u(z)` with `u(0)=1`, the new last-node
block is a shifted, unit-series transform of the preceding block except
at the multiplicity boundary.  Condition (4.2) places that boundary above
the average occupied derivative level.  Turning this observation into a
Smith-filtration comparison at primes `p<=B` is the concrete unresolved
step.

### 4.1 Disproved half-rank interface and corrected target

The follow-up scan proposed the local Fitting-ideal statement

```text
p<=B, k<=floor((A+1)B/2)+1
 ==> v_p Delta_(A,B,k)=v_p Delta_(A,B-1,k).          (4.5)
```

The product-polynomial certificate in
`T4-SMALLPRIME-HALFRANK-STABILITY-COUNTEREXAMPLE-AUDIT.md` disproves (4.5)
at `(A,B,p,k)=(11,8,3,48)`.  The endpoint finite-difference block and its
`p`-adic Taylor boundary filtration remain proved, but they do not imply
stability.

Put

```text
delta_p(k)=v_p Delta_(A,B-1,k)-v_p Delta_(A,B,k).
```

Then exactly

```text
v_p(gamma_T)=delta_p(T+1)-delta_p(T).
```

The corrected small-prime target is the weighted `o(T)` bound for these
positive endpoint variations, not their pointwise vanishing.

## 5. Reproduction

Run:

```powershell
python computations/check_t4_origin_content_increment_subcritical.py
```

The checker verifies the prefix-compatible Newton triangularization, the
large-prime valuation formula, the compact 814-shape scan, the exact
counterexample (4.3), and the report status contract.
