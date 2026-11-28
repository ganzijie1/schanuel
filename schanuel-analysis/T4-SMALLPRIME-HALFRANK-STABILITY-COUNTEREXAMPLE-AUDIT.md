# T4 small-prime half-rank stability: explicit counterexample audit

Date: 2026-11-27

## 0. Verdict

`SmallPrimeHalfRankStability` is false.  There is an explicit product
polynomial of degree 47 whose ordinary derivatives through order 11 are
all 3-integral at the old nodes `0,...,7`, but whose eleventh derivative
is not 3-integral at the new endpoint `8`.

The same example lies in the stated high-multiplicity range and gives

```text
(A,B,T)=(11,8,47),
A+1=12=2 ceil(47/8),
gamma_47=3,
floor(47/8)!/floor(47/9)!=1.
```

Thus the stronger factorial-quotient conjecture is also false.  This does
not disprove the asymptotic small-prime `o(T)` target; it proves that the
target cannot be obtained by showing that every small-prime increment
vanishes in the high-multiplicity range.

```text
DUAL_JET_LATTICE_DETERMINANTAL_DIVISOR_IDENTITY:    PROVED
EXPLICIT_PRODUCT_POLYNOMIAL_CERTIFICATE:            PROVED
SMALL_PRIME_HALF_RANK_STABILITY:                    FALSE
SMALL_PRIME_ZERO_INCREMENT_HIGH_MULTIPLICITY:       FALSE
HIGH_MULTIPLICITY_FACTORIAL_QUOTIENT_DIVISIBILITY:  FALSE
SMALL_PRIME_ORIGIN_CONTENT_SUBCRITICAL:             OPEN
ORIGIN_CONTENT_INCREMENT_SUBCRITICAL:               NOT_PROVED
SCHANUEL_PROVED:                                    FALSE
```

## 1. Determinantal divisors are dual jet-lattice indices

Let `E` be a finite set of integer nodes, let `q>=1`, and put

```text
O_(E,q,k)[n;(i,j)]=(n)_i j^(n-i),
0<=n<k, 0<=i<q, j in E.                            (1.1)
```

For a prime `p`, define the degree-`<k` ordinary-jet lattice

```text
L_(E,q,k,p)
 ={f in Q_p[x]_<k : f^(i)(j) in Z_p
                    for j in E and 0<=i<q}.         (1.2)
```

Writing a polynomial as `f=sum_(n<k)c_n x^n`, condition (1.2) is exactly

```text
O_(E,q,k)^t c in Z_p^(q|E|).                        (1.3)
```

If the Smith exponents of `O_(E,q,k)` at `p` are
`s_1,...,s_k`, then Smith reduction of (1.3) gives

```text
length_Zp(L_(E,q,k,p)/Z_p[x]_<k)
 =sum_i s_i
 =v_p Delta_(E,q,k),                                (1.4)
```

where `Delta` is the gcd of the full-rank `k` by `k` minors.  This is not
an analogy: it follows immediately after multiplying (1.3) by the two
unimodular Smith matrices.

If `b` is a new node, then

```text
L_(E union {b},q,k,p) subset L_(E,q,k,p).           (1.5)
```

Both lattices contain `Z_p[x]_<k` with finite index.  Consequently

```text
v_p Delta_(E union {b},q,k)=v_p Delta_(E,q,k)
 iff L_(E union {b},q,k,p)=L_(E,q,k,p).             (1.6)
```

Thus one explicit polynomial in the right-hand lattice but not the
left-hand lattice is a complete counterexample to the corresponding
determinantal-divisor equality.

## 2. A product certificate at `(q,B,k,p)=(12,8,48,3)`

Set

```text
(m_0,...,m_7)=(6,3,12,4,7,3,6,6),
g(x)=product_(j=0)^7 (x-j)^m_j.                     (2.1)
```

The sum of the exponents is 47, so `deg g=47<48`.  Every derivative in
the certificate is checked without numerical approximation, using the
finite coefficient identity

```text
g^(i)(a)
 =i! [y^i] product_(j=0)^7 (a-j+y)^m_j.             (2.2)
```

For the old nodes, the minimum 3-adic valuations over `0<=i<=11` are

```text
a:                       0   1   2    3   4   5   6   7
min_i v_3(g^(i)(a)):    10  10  inf  10  10  10  10  10.   (2.3)
```

At the new endpoint the complete valuation vector is

```text
(v_3(g^(i)(8)))_(i=0)^11
 =(15,16,14,14,13,13,11,12,13,10,12,9).            (2.4)
```

In particular, with

```text
f(x)=g(x)/3^10,                                     (2.5)
```

all `f^(i)(a)` are in `Z_3` for `a=0,...,7` and `0<=i<=11`, whereas

```text
v_3(f^(11)(8))=-1.                                  (2.6)
```

Hence

```text
f in L_({0,...,7},12,48,3)
  \ L_({0,...,8},12,48,3).                         (2.7)
```

By (1.6), the rank-48 determinantal divisors are not 3-adically equal.
Since

```text
48 <= floor(12*8/2)+1=49,                           (2.8)
```

this directly contradicts `SmallPrimeHalfRankStability` with `p=3<=8`.

## 3. Exact Smith data and the characteristic increment

Exact Smith reduction gives

```text
                         k=47        k=48
v_3 Delta_(A=11,B=7,k):   144         154
v_3 Delta_(A=11,B=8,k):   144         153.          (3.1)
```

The final eight local Smith exponents at `k=48` are

```text
B=7: (7,7,8,8,8,9,9,10),
B=8: (7,7,8,8,8,9,9, 9).                           (3.2)
```

The product certificate detects exactly the lost terminal power of 3.
For `T=47`, equations (3.1) imply

```text
v_3(gamma_47)
 =[154-144]-[153-144]
 =1.                                                (3.3)
```

Full exact integer Smith reduction, not only the 3-primary calculation,
gives

```text
gamma_47=3.                                         (3.4)
```

But this shape satisfies the original high-multiplicity hypothesis:

```text
q=12=2 ceil(47/8).                                  (3.5)
```

Moreover

```text
floor(47/8)!/floor(47/9)!=5!/5!=1.                 (3.6)
```

Therefore both the claimed vanishing of the small-prime part and the
claimed divisibility by the factorial quotient are false under their
stated hypotheses.

## 4. What p-orderings explain, and what they do not

Bhargava's ordinary `p`-ordering theory controls characteristic ideals of
polynomials that are integer-valued on a set.  The present lattice is the
differential version

```text
Int_p^(q-1)(E)
 ={f : f,f',...,f^(q-1) are Z_p-valued on E}.       (4.1)
```

Replacing each node by `q` formal repetitions naturally controls
confluent divided differences, equivalently Hasse derivatives.  It does
not preserve ordinary derivative conditions at a small prime, because

```text
f^(i)=i! f^[i]                                      (4.2)
```

and `i!` is not a `p`-adic unit when `p<=i`.  Here `p=3` and derivatives
through order 11 are used.  Thus a multiset `p`-ordering argument that
silently identifies Hasse and ordinary jets cannot prove the conjecture.

The exponent vector in (2.1) is a differential fixed-divisor
certificate.  Its loads in the three residue classes modulo 3 are

```text
class 0: m_0+m_3+m_6=16,
class 1: m_1+m_4+m_7=16,
class 2: m_2+m_5=15.                                (4.3)
```

The endpoint `8` lies in the deficient residue class.  Adding it improves
one terminal 3-primary Smith exponent, exactly as (3.2) records.  The
finer distribution inside residue classes, together with the factorials
in ordinary derivatives, is why mere initial-segment load minimization
and the common `B!` content of the finite-difference endpoint block do not
decide the Smith spectrum.

For background on the scope of ordinary `p`-orderings and on rings with
integer-valued derivatives, see:

- M. Bhargava, *On P-orderings, rings of integer-valued polynomials, and
  ultrametric analysis*, JAMS 22 (2009),
  https://doi.org/10.1090/S0894-0347-09-00638-9.
- L. Klingler and Y. Villanueva, *Rings of integer-valued polynomials and
  derivatives on finite sets*, Arch. Math. 100 (2013),
  https://doi.org/10.1007/s00013-013-0495-2.

These references provide the ambient frameworks; the counterexample and
all numerical identities above are proved directly here.

## 5. Correct remaining asymptotic interface

Define the endpoint gain

```text
delta_p(k)
 =v_p Delta_(A,B-1,k)-v_p Delta_(A,B,k) >=0.        (5.1)
```

Then the exact small-prime quantity is

```text
v_p(gamma_T)=delta_p(T+1)-delta_p(T).                (5.2)
```

The counterexample has `delta_3(47)=0` and `delta_3(48)=1`.  Hence the
remaining route must bound the positive variation in (5.2), summed over
`p<=B`; it cannot replace (5.2) by zero.  A viable replacement for the
false stability statement is therefore a quantitative differential
`p`-ordering/Smith estimate of the form

```text
sum_(p<=B) (delta_p(T+1)-delta_p(T)) log p=o(T)      (5.3)
```

at the active scales.  This audit supplies no proof of (5.3).

## 6. Reproduction

Run:

```powershell
python computations/check_t4_smallprime_halfrank_stability_counterexample.py
```

The checker verifies the finite derivative certificate (2.1)--(2.6), the
exact local Smith data (3.1)--(3.2), `gamma_47=3`, the failed factorial
quotient, and the report status contract.  It performs no parameter scan.
