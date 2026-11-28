# T4 constant-certificate extraction from the moving Roy--Hasse flag

Date: 2026-11-27

## 1. Verdict

The coefficient/operator--Vandermonde family has full rational rank, but it
does not in general return the original primitive constant by an integral
Bezout operation.  The distinction is exact.

For coefficient degree `A`, Hasse depth `H`, and node weights `3^j`, let

```text
J_(A,H)[(h,d),(j,i)]
 =3^j binom(h,i-d) i!/d! j^(h-i+d),                       (1.1)
```

with the entry zero unless `0<=i-d<=h`.  This is the coefficient matrix of

```text
(p_j)_(0<=j<H) |->
 q_h(V)=sum_(j=0)^(H-1) 3^j (partial_V+j)^h p_j(V).       (1.2)
```

There is an integral unitriangular row reduction of (1.1) to `A+1` copies of
the weighted moment matrix

```text
M_H[h,j]=3^j j^h.                                         (1.3)
```

Consequently

```text
SNF(J_(A,H)) = direct_sum_(d=0)^A
               diag(3^j j! : 0<=j<H),                    (1.4)
```

and

```text
|det J_(A,H)|
 =[3^(H(H-1)/2) product_(j=0)^(H-1) j!]^(A+1).           (1.5)
```

Thus rank independence is proved, but the maximal-minor ideal is nonunit as
soon as `H>=2`.  There are only `A+1` unit Smith factors, irrespective of
`H`.

For the particular original constant coefficient `p_(0,0)`, the exact least
positive universal extraction multiplier is much smaller:

```text
d_H=(H-1)!.                                               (1.6)
```

There is a primitive integral row `y_(A,H)` satisfying

```text
y_(A,H) J_(A,H)=(H-1)! e_(j=0,i=0)^T,                    (1.7)
```

and no positive integer smaller than `(H-1)!` can replace the right-hand
coefficient.  Hence the flag returns a controlled isogeny copy of the
constant, not the same primitive constant `1`, for `H>=3`.

The extraction row has exact `l1` norm

```text
L_(A,H)=sum_(h=0)^(H-1) |a_h|
          sum_(k=0)^min(A,h) h!/(h-k)!,                   (1.8)

(-1)^(H-1) product_(r=1)^(H-1)(X-r)=sum_h a_h X^h.
```

In particular

```text
log d_H=H log H-H+O(log H),
log L_(A,H)=O(H log H),                                   (1.9)
```

uniformly in `A`; only `k<=h<H` occurs.  Extracting `r` constant coordinates
by an exterior product costs exactly `d_H^r`, with logarithmic cost
`r log((H-1)!)`.  Under `r,H<=N^(rho+o(1))` this has exponent `2rho`; the
current `2rho=33/25<27/20=u` is subcritical.  This quantitative fact does
not turn `d_H` into a unit or return the same CommonRoy integer.

Neither primitive input coefficients nor linear independence of the output
polynomials repairs the unit-ideal failure.  Two explicit counterexamples
are given below.  Resultants, traces, and norms return controlled nonzero
integers under additional hypotheses, but a nonzero integer is not the
primitive integer `1`.

```text
OPERATOR_VANDERMONDE_SNF: (3^j*j!) repeated (A+1) times
RATIONAL_RANK_FULL: PROVED
MAXIMAL_MINOR_IDEAL_UNIT_FOR_H_GE_2: FALSE
MINIMAL_UNIVERSAL_CONSTANT_MULTIPLIER: (H-1)!
UNIVERSAL_PRIMITIVE_CONSTANT_EXTRACTION_FOR_H_GE_3: FALSE
EXPLICIT_PRIMITIVE_EXTRACTION_ROW: PROVED
EXTRACTION_ROW_LOG_HEIGHT: O(H log H)
RANK_INDEPENDENCE_IMPLIES_UNIT_IDEAL: FALSE
PRIMITIVE_INPUT_IMPLIES_UNIT_OUTPUT_IDEAL: FALSE
NONZERO_RESULTANT_IMPLIES_UNIT_IDEAL: FALSE
TRACE_ALONE_CERTIFIES_A_UNIT: FALSE
NORM_PLUS_MINUS_ONE_CERTIFIES_A_UNIT: TRUE
SAME_COMMONROY_INTEGER_EXTRACTION: CONDITIONAL_ON_ELIMINATION_IDEAL
CONSTANT_CERTIFICATE_EXTRACTION: CONTROLLED_ISOGENY_ONLY
LITERAL_Q_T4_CONSTANT_RETURN: OPEN
GATE_I: OPEN
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not read, cited, mined, or used.

## 2. Integral reduction and exact Smith form

Write `r_(h,d)` for the coefficient of `V^d` in `q_h`, and put

```text
s_(h,d)=sum_j 3^j j^h p_(j,d).                            (2.1)
```

Leibniz gives

```text
r_(h,d)=sum_(k=0)^min(h,A-d)
 binom(h,k)(d+k)!/d! s_(h-k,d+k).                         (2.2)
```

Ordered by decreasing coefficient degree, (2.2) is an integral
unitriangular row transformation.  Its inverse is

```text
s_(h,d)=sum_(k=0)^min(h,A-d)
 (-1)^k binom(h,k)(d+k)!/d! r_(h-k,d+k).                 (2.3)
```

Equations (2.2)--(2.3) prove the integral equivalence to the direct sum of
the matrices (1.3), not merely a rational block decomposition.

For `M_H`, the Stirling transformation replaces powers `j^h` by falling
factorials `(j)_k`.  It is lower unitriangular.  Then

```text
(j)_k 3^j=(3^k k!) [binom(j,k)3^(j-k)].                  (2.4)
```

The bracketed upper-triangular matrix has diagonal one and is unimodular.
Since

```text
3^k k! divides 3^(k+1)(k+1)!,                            (2.5)
```

(2.4) is already the Smith chain.  This proves (1.4)--(1.5).

Notice three different content statements:

```text
gcd of all entries of J_(A,H)              =1;
number of unit invariant factors            =A+1;
gcd of full-size minors (the square case)   =|det J_(A,H)|. (2.6)
```

The first line cannot be used in place of the third.

## 3. Exact constant extraction

Define

```text
Q_H(X)=(-1)^(H-1) product_(r=1)^(H-1)(X-r)
      =sum_(h=0)^(H-1) a_h X^h.                         (3.1)
```

Then

```text
Q_H(0)=(H-1)!,       Q_H(j)=0 for 1<=j<H.              (3.2)
```

Apply (3.2) to the `d=0` moment rows (2.1), and substitute (2.3).  In the
original `r_(n,k)` rows the explicit extraction coefficients are

```text
y_(n,k)=(-1)^k (n+k)!/n! a_(n+k),
0<=n, 0<=k<=A, n+k<H.                                  (3.3)
```

All other entries are zero.  Equations (2.1), (3.2), and (3.3) prove (1.7).
The coefficient with `(n,k)=(H-1,0)` is `a_(H-1)=+/-1`, so `y_(A,H)` is
primitive.  Summing the absolute values in (3.3) gives the exact formula
(1.8).  Since

```text
sum_h |a_h|=H!,                                         (3.4)
```

and every falling factorial in (1.8) uses `h<H`, one may use the explicit
uniform bound

```text
L_(A,H) <= H! H (H-1)!.                                 (3.5)
```

For minimality, suppose an integral row extracts `n p_(0,0)`.  After the
unitriangular reduction it gives an integer polynomial `Q` of degree `<H`
with

```text
Q(0)=n,       Q(1)=...=Q(H-1)=0.                        (3.6)
```

Therefore `Q` is an integer multiple of
`product_(r=1)^(H-1)(X-r)`, and `(H-1)!` divides `n`.  This proves that
(1.6) is exact.  The same argument applies to every coefficient of the
`j=0` polynomial.

## 4. Two unit-ideal counterexamples

### 4.1 Primitive output polynomials and nonzero resultant

Take `A=1`, `H=2`, and

```text
P(Z,W)=(-3-2Z)+(1+Z)W.                                   (4.1)
```

The two Roy--Hasse coefficient polynomials are

```text
q_0(V)=V,
q_1(V)=3V+4.                                             (4.2)
```

Both are primitive and they are linearly independent.  Their resultant is
`4`, not zero, but

```text
(q_0,q_1)=(V,4),       (q_0,q_1) intersect Z=4Z.         (4.3)
```

Indeed `q_1-3q_0=4`, while reduction modulo `V` shows that every integer in
the ideal is divisible by four.  Thus nonzero resultant, primitive
polynomials, and independent rows still do not return `1`.

### 4.2 Primitive input and full polynomial rank with common content

Take `A=2`, `H=3`, with coefficient vector, in `(j,i)` order,

```text
x=(5,0,2; -2,0,-2; 3,-2,0).                             (4.4)
```

Its gcd is one.  The output coefficient rows are

```text
q_0=26-18V-4V^2,
q_1=30-44V-6V^2,
q_2=22-96V-6V^2.                                        (4.5)
```

Their coefficient determinant is `-1328`, so the three polynomials are
linearly independent over `Q`.  Nevertheless their joint coefficient
content is exactly two, and their ideal is contained in `(2)`.  It cannot
contain `1`.  Hence even a primitive auxiliary polynomial and full output
rank do not imply a unit certificate.

The mechanism is general: whenever a prime divides a nonunit Smith factor,
the operator has a nonzero modular kernel.  Integral lifts of vectors in
that kernel can remain primitive while all outputs lie in the corresponding
prime ideal.

## 5. Bezout, resultant, trace, and norm

For an actual output tuple `q=(q_0,...,q_(H-1))` over the relevant integral
coefficient ring `R`, put

```text
I(q)=(q_0,...,q_(H-1)).                                  (5.1)
```

An integral Bezout extraction of `1` exists if and only if `I(q)=R`.  For
`R=Z[V]`, if `I(q)` contains a nonzero integer, define the positive
elimination content

```text
delta(q) Z=I(q) intersect Z.                             (5.2)
```

Then an integer `C` is returned by the same integral output ideal exactly
when

```text
delta(q) divides C.                                      (5.3)
```

If `I(q) intersect Z=0`, no nonzero integer is returned.  Thus the same
CommonRoy integer requires (5.3), while a primitive constant requires
`delta(q)=1`.  Rational coprimality only proves `delta(q)>0`; it does not
prove `delta(q)=1`.

A nonzero resultant is one explicit element of (5.2), often a nonminimal
multiple of `delta(q)`.  Only a unit resultant immediately supplies a unit
certificate.  Conversely, leading-coefficient degeneration can make a
chosen classical resultant nonunit even when a larger polynomial tuple is
unimodular, so the elimination ideal, not one resultant, is authoritative.

For a finite free algebra `B=Z[V]/(g)` with `g` monic, multiplication by
`q` is an integral square matrix.  Its norm is the determinant.  If

```text
Norm_(B/Z)(q)=+/-1,                                      (5.4)
```

the adjugate gives an integral inverse, so `q` is a unit.  A merely nonzero
norm gives only a controlled multiple.  Trace has no corresponding unit
criterion: it is additive and may be primitive on a nonunit element.
Moreover, if every output lies in a prime ideal, integral additions,
products, resultants, traces of prime-divisible elements, and norms remain
prime-divisible with their natural multiplicities.  None can manufacture
`1`.

## 6. Minimal additional condition

The exact replacement for the false rank-to-unit step is:

> **ConstantCertificateExtraction.**  On the same returned moving flag,
> emit either
>
> 1. a based Bezout row `b_N` with `sum_h b_(N,h)q_(N,h)=1`; or
> 2. for the already fixed CommonRoy integer `C_N`, a based row with
>    `sum_h b_(N,h)q_(N,h)=C_N`, equivalently an explicit proof that
>    `delta(q_N)|C_N`;
>
> and in either case prove prefix compatibility and
> `log(1+||b_N||_1)=o(N^u)` after all localization factors are charged once.

The divisibility statement alone is not a height theorem.  An explicit
Bezout row, a Sylvester/Smith certificate, or a norm-adjugate formula with
the displayed bound is required.  It must live in the same moving-frame
basis as the vector Roy readout and the primitive constant augmentation.

Without this condition, (1.7) supplies only the universal controlled
multiple `(H-1)!`.  It can be affordable in the current exponent ledger,
but it is not the same primitive constant and cannot silently replace the
CommonRoy integer in the product formula.

## 7. Reproduction

Run:

```powershell
python computations/check_t4_constant_certificate_extraction.py
```

The checker verifies the exact Smith form, the unitriangular moment
reduction, the primitive extraction row and its minimal multiplier, the
exact height formula, both counterexamples, and the current exponent
inequality.
