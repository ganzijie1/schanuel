# T4 derivative-conormal exterior-content audit

Date: 2026-11-27

## 0. Verdict

The selected-level rank theorem does give an exact finite factor on every
chosen nonzero minor, but it does **not** put the selected primes into the
Smith content of the whole rectangular packet.  The correct object is a
row-labelled minor, not the gcd of all maximal minors.

There is also a substantial denominator improvement.  For

```text
u_i(X)=ell_T(X)^i mod X^T
```

the Stirling formula

```text
[X^r]u_i(X)=i! s(r,i)/r!
```

shows that the single denominator `(T-1)!` clears every `u_i`, simultaneously
for all `0<=i<T`.  Thus `L_T^A` was only a convenient divisibility bound; it
is not an intrinsic row-height cost.

On the origin kernel there is an exact quotient-polynomial description.  If
`q_(h,i)(1+X)` are the `Z`-coefficients of `D^hP`, set

```text
H_(P,h,T)(X)=sum_i u_i(X) q_(h,i)(1+X).
```

Then

```text
X^(T-h) | H_(P,h,T)(X),
Q_(P,h,T)(X)=H_(P,h,T)(X)/X^(T-h),
deg Q_(P,h,T)<=B+h-1.                                (0.1)
```

For a selected level `c=p+1`, primitive conormal scaling gives

```text
gamma_(p+1,h)(P)=p^(T-h) beta_(p,h)(P),              (0.2)
```

where `beta_(p,h)` is the correspondingly scaled evaluation of
`Q_(P,h,T)(p)`.  Hence any nonzero minor using a row set `I` satisfies the
exact labelled factorization

```text
det Gamma_I = [product_((p,h) in I) p^(T-h)] det Beta_I.  (0.3)
```

The remaining obstruction is now precise: `Q` is built from the truncated
logarithm polynomial at `X=p`, whereas Roy's analytic smallness controls
`P(z,e^z)` at `z=log(1+X)`.  Their Taylor coefficients agree only below the
truncation boundary.  A bound transferring Roy smallness to the full
degree-`B+h-1` quotient has not been proved.

```text
FACTORIAL_COMMON_CLEARING:                         PROVED
L_T_POWER_A_IS_INTRINSIC_HEIGHT:                   FALSE
NORMALIZED_QUOTIENT_DEGREE_B_PLUS_H_MINUS_1:      PROVED
SELECTED_MINOR_ROW_MODULUS_FACTORIZATION:         PROVED
FULL_PACKET_SELECTED_PRIME_SMITH_CONTENT:         FALSE
LABEL_COMPATIBLE_ANALYTIC_OWNERSHIP:              OPEN
CLEAN_ANALYTIC_DIRECTIONS_FROM_PACKET:           AT_MOST_A_PLUS_1
BOUNDARY_STATE_THETA_RECURRENCE:                  PROVED
BOUNDARY_FREE_THETA_LIFT:                         OPEN
SCHANUEL_PROVED:                                  FALSE
```

## 1. Exact denominator formula

For signed Stirling numbers of the first kind,

```text
(log(1+X))^i=i! sum_(r>=i) s(r,i) X^r/r!.
```

Truncating at `r=T-1` proves

```text
(T-1)! u_i(X) in Z[X]                              (1.1)
```

for every `i<T`, because `r! | (T-1)!`.  This common clearing is independent
of `A`.  The least common denominator can be smaller, but (1.1) already
replaces the crude `L_T^A` height `Theta(AT)` by at most
`log((T-1)!)=T log T+O(T)`.

This does not by itself close the height ledger.  Primitive reduction is
performed after evaluation at `p`, and the top coefficient of `u_i(p)` can
still have size `p^(T-1)`.  Equation (0.1), rather than raw row norm, is the
correct place to seek cancellation.

## 2. Quotient/Hermite basis

The first `T-h` coefficients of `H_(P,h,T)` equal the first `T-h`
coefficients of

```text
(D^hP)(log(1+X),1+X).
```

They vanish because `P` has the prescribed origin jets.  This proves the
first assertion of (0.1).  Since `deg u_i<=T-1` and
`deg q_(h,i)(1+X)<=B`, division gives

```text
deg Q_(P,h,T)<=(T-1+B)-(T-h)=B+h-1.
```

Evaluation at `X=p` and primitive clearing is exactly the conormal row, so
(0.2) follows.  For any square row-labelled minor, extracting one scalar
from each row proves (0.3).  No independence or Smith argument is needed
after the minor has been shown nonzero.

This representation is label-compatible algebraically: `beta_(p,h)` comes
from the same `P`, the same level and the same derivative.  What is missing
is **analytic** compatibility.  Terms of `Q` above degree `h-1` see the
truncation boundary and are not literal Taylor coefficients of the analytic
Roy function.  Adding a modulus to create a balanced nonzero lift has the
same defect: it changes the analytic object.

More precisely, put

```text
A_h(X)=(D^hP)(log(1+X),1+X)/X^(T-h).
```

Since the truncated and analytic substitutions agree modulo `X^T`, division
by `X^(T-h)` gives the exact split

```text
Q_(P,h,T)(X)=J_(<h) A_h(X)+X^h E_h(X),
deg E_h<=B-1.                                         (2.1)
```

The first summand is genuinely Roy-analytic.  The second is an arbitrary
`B`-dimensional truncation-boundary polynomial unless additional structure
is proved.  With `B+1` selected nodes, the space of weights annihilating
`p_n^h Poly_(<B)(p_n)` has dimension at most one.  Thus the present packet
provides at most one clean analytic combination for each `h`, hence at most
`A+1` in total.  The required restricted minor has rank on the order of
`(A+1)(B+1)-T`, so the existing analytic information cannot own it merely by
row recombination.

### 2.1 Exact theta recurrence for the boundary state

The boundary is not an unspecified error.  Put `theta=(1+X)d/dX` and

```text
C_h(X)=sum_i delta_(i,T) q_(h,i)(1+X),
delta_(i,T)=-i! s(T,i)/(T-1)!.
```

The one-layer defect identity for the truncated logarithm gives exactly

```text
H_(h+1)=theta H_h-X^(T-1)C_h.
```

After writing `H_h=X^(T-h)Q_h`, this becomes

```text
Q_(h+1)
 =(1+X)((T-h)Q_h+X Q_h')-X^h C_h.                 (2.2)
```

Thus the packet already has a genuine theta-chain state transition, but it
is an **inhomogeneous** one.  If

```text
Q_h=J_(<h)A_h+X^hE_h,       a_h=[X^h]A_h,
```

then the boundary itself obeys

```text
E_(h+1)
 =((1+X)(T E_h+X E_h')-C_h-T a_h)/X.              (2.3)
```

The numerator is divisible by `X`; the checker verifies (2.2)--(2.3) on
the saturated origin kernel.  A successful analogue of the RH theta lift
must therefore transport the enlarged state `(A_h,E_h,C_h)` while returning
or controlling the `E_h,C_h` components.  The homogeneous analytic raising
law transports only `A_h` and does not close the integral packet.  No
boundary-free integral return has been proved.

## 3. Full-packet Smith counterexample

Take

```text
A=1, B=2, T=3,       p in {5,7,11},       h in {0,1}.
```

The origin kernel has rank three.  Restrict the six derivative-conormal rows
to its saturated integral basis.  The Smith factors of this `6 x 3` packet
are exactly

```text
[1,2,4].                                               (3.1)
```

Thus the gcd of all maximal minors is `8`, coprime to `5*7*11`.  Nevertheless
all nineteen nonzero `3 x 3` row minors obey (0.3).  For example the rows

```text
(5,0), (7,0), (5,1)
```

have determinant

```text
8 * 5^3 * 7^3 * 5^2.
```

There is no contradiction.  Different maximal minors use different row
labels, so taking their gcd discards every selected prime.  Consequently a
theorem asserting selected-prime divisibility of the full packet's exterior
Smith content is false.  A successful product-formula argument must select
one nonzero Roy-compatible minor first and retain its row labels throughout.

## 4. Remaining interface

The exact missing statement is:

```text
LabelCompatibleQuotientMinorBound:
  choose a nonzero row-labelled minor on actual Roy-short columns;
  bound det Beta_I through the same analytic P(z,e^z) objects;
  include the (T-1)! clearing, derivative factorials and Vandermonde
  transition once; prove the resulting normalized integer has size <1.
```

The rank theorem supplies a nonzero minor, and (0.3) supplies its complete
finite factor.  Neither theorem supplies this analytic upper bound.

Equation (2.1) also identifies what a repair must add: either a bound for the
boundary polynomials `E_h` on the actual Roy short body, or a new integral
return functional whose full normalized quotient, rather than only its first
`h` coefficients, is a Taylor/Hermite functional of the same analytic
exponential polynomial.

## 5. Reproduction

Run:

```powershell
python computations/check_t4_derivative_conormal_exterior_content.py
```
