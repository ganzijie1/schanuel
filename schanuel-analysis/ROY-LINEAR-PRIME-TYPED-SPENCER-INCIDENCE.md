# Typed non-product Spencer incidence for the linear-prime endpoint

Date: 2026-11-26

## 1. Verdict

For the primitive linear relation family, the displayed production Spencer
return

```text
(s,m,k) -> (s-1,m,k-1),       coefficient -sk              (1.1)
```

does admit a literal, coefficient-bearing, non-product incidence.  It is
not the return column alone.  The required cell is the complete Leibniz
triple

```text
k theta(X^s F)-k X^s theta(F)-sk X^(s-1)F=0.               (1.2)
```

Here `F` is the `(k-1)`-st jet of the same selected Roy polynomial, reduced
by the same saturated linear-prime normal form.  The third term of (1.2) is
exactly (1.1), including its sign.

The degree-two incidence vector is `(1,-1,-1)`.  It is primitive and split,
so every local and global nonzero Smith factor contributed by these
coherence cells is one.  The displayed Spencer return therefore has

```text
D_Spencer=1                                                     (1.3)
```

at finite places.  Its coefficient height is `max sk`, not a determinant
power over all bulk cells.  On adjacent multiplier windows, its support is
exactly the previously computed diagonal forward collar.

This closes the typed incidence and localization fee of the displayed
Spencer component for the linear-prime family.  It does not close the full
four-face production differential.  The abstract split shift complex has
evaluation-zero coordinate faces, whereas the actual return term in (1.2)
usually has nonzero Roy evaluation.  No evaluation-preserving comparison
can send the return alone to such a face.  Both companion roles in (1.2)
must be retained.  The other production faces, the folded-target homotopy,
the global localization `D_N`, FREA, and Schanuel remain open.

## 2. Same-object formula

Let

```text
Q=beta V-alpha U,       gcd(alpha,beta)=1,
X=uU+vV,                u beta+v alpha=1.                  (2.1)
```

Modulo `Q`, one has `(U,V)=(beta X,alpha X)`.  For node `m`, put

```text
c_m=m beta+alpha,       w_m=3*2^m,
F_(m,k-1)(X)=D_ZW^(k-1)P(c_m X,w_m),                       (2.2)
D_ZW=partial_Z+W partial_W.
```

The tangent derivation is `theta=partial_X`; equivalently it is
`beta partial_U+alpha partial_V` before quotienting.  It satisfies

```text
theta F_(m,k-1)
 =c_m D_ZW^(k-1) partial_Z P(c_m X,w_m).                   (2.3)
```

Thus (2.3) belongs to the derivative collar already emitted by
`ROY-LINEAR-PRIME-SATURATED-ENDPOINT.md`; it introduces no new polynomial.
The multiplier `X^s=(uU+vV)^s` is an actual integral multiplier in that
full source.  In the monic chart `beta=1,u=1,v=0`, it is literally the
legacy production multiplier `U^s` used by the coefficient-Toeplitz formula.
For a nonmonic primitive pair, the statement here applies to the emitted
Bezout-`X` based source; identifying it with a restricted `U`-only source
would require an additional based comparison and is not asserted.

For every `s,k>=1`, define three typed degree-one roles

```text
R_(s,m,k)=k theta(X^s F_(m,k-1)),
S_(s,m,k)=k X^s theta(F_(m,k-1)),
C_(s,m,k)=sk X^(s-1)F_(m,k-1).                            (2.4)
```

Let `z_(s,m,k)` be a degree-two coherence cell and set

```text
d_2 z_(s,m,k)=r_(s,m,k)-s_(s,m,k)-c_(s,m,k),              (2.5)
d_1(r,s,c)=(R,S,C).                                        (2.6)
```

Leibniz gives

```text
d_1 d_2 z=R-S-C=0                                         (2.7)
```

as an identity in the actual saturated quotient lattice, before evaluation.
The `c` role in (2.5) has coefficient `-sk` on the literal production label
`(s-1,m,k-1)`.  Hence this is not an abstract face carrying production
names; it is the actual displayed return together with the two terms needed
to make it a boundary.

## 3. Integral contraction and localization

Order each role block as `(r,s,c)`.  The source change

```text
(r,s,c) <- (r-s-c, s, c)                                  (3.1)
```

has matrix

```text
T=[[ 1,0,0],
   [-1,1,0],
   [-1,0,1]],       det T=1.                               (3.2)
```

In this basis the first column of `d_1T` is zero and `d_2` maps `z` to that
first basis vector with coefficient one.  Therefore the pair

```text
Z z -> Z(r-s-c)                                            (3.3)
```

is integrally contractible.  Cancelling it leaves the two actual companion
columns `(S,C)` (or any other unimodular choice) and introduces no
localization denominator.  Direct sums over all `(s,m,k)` remain block
unimodular, so (1.3) holds for every finite window.

This conclusion is deliberately local to the Spencer coherence.  The
remaining two columns can still interact with the production, relation and
constant rows and contribute to the global adjacent divisor.  Unit Smith
data for (3.3) do not prove `D_N=1` for the full endpoint.

## 4. Exact adjacent-window support

For

```text
L_q={(s,m,k):0<=s<=q, 0<=m<M, 0<=k<E},                    (4.1)
```

compare `L_q` with `L_(q+1)`.  A top-layer cell with `s=q+1,k>0` has its
`C` role on `(q,m,k-1)` in the old window.  Iterating (1.1) gives the exact
forward collar

```text
C_q={(q+1-a,m,k-a):
       0<=m<M, 0<=k<E, 0<=a<=min(k,q+1)}.                  (4.2)
```

The complement `L_q\C_q` is a union of fixed `s-k` diagonals.  Since (1.1)
preserves `s-k`, no Spencer role crosses from this common bulk into the
collar.  Consequently the incidence is supported on the boundary collar,
while all role-labelled columns in the complement cancel literally between
the adjacent windows.

The exact count and maximum return coefficient are

```text
|C_q|=M(E+sum_(k=0)^(E-1) min(k,q+1)),
max |sk|=(q+1)(E-1).                                      (4.3)
```

For `q>=E-2`, `|C_q|=ME(E+1)/2`, independent of `q`.  Since the coherence
contraction uses only coefficients `0,+1,-1`, its localization and basis
change do not accumulate along the collar.  Only the displayed endpoint
coefficient has logarithmic height

```text
log((q+1)(E-1)+1).                                        (4.4)
```

## 5. Comparison with the four-return shift complex

The split shift complex declares separate lower/upper multiplier and jet
coordinate faces and assigns them evaluation zero.  The actual incidence
(2.5) is diagonal and non-product:

```text
same-window whole derivative R
 - same-window derivative-on-jet S
 - old-window Spencer return C.                            (5.1)
```

For a downward-closed `(s,k)` rectangle, the lower multiplier and lower jet
returns vanish because `sk=0` on either lower face.  On adjacent upper
windows the nonzero return crosses both indices simultaneously.  Therefore
it cannot be identified with the direct sum of two independent unit shifts.

There is an even stronger evaluation obstruction.  Take the chart
`Q=V-U`, node `m=0`, `P(Z,W)=Z`, `s=k=1`, and evaluate at `X=1`.  Then

```text
(R,S,C)=(2,1,1),       R-S-C=0.                            (5.2)
```

The actual return alone evaluates to `1`, not zero.  Each two-term omission
is also nonzero:

```text
R-S=1,       R-C=1,       -S-C=-2.                         (5.3)
```

Hence any evaluation-compatible differential containing the return must
retain all three typed roles.  A map sending `C` alone to an
evaluation-zero split face is impossible, already in this minimal packet.

In the monic chart the same obstruction appears directly in the legacy
coefficient-Toeplitz matrix.
With `(s,m,k)=(1,0,1)`, the return is `-1` times the literal destination
column `(0,0,0)`, whose evaluation at `(u,j,r)=(1,1,0)` equals one.  Thus
the raw `-sk` arrow is not a boundary under the production evaluation.

## 6. Consequence for the full endpoint

The displayed Spencer component now has the following exact ledger:

```text
same selected P and saturated rho                         YES
literal production destination label                     YES
square-zero after typed R/S/C completion                  YES
evaluation augmentation                                  YES
boundary-collar support on q -> q+1                       YES
local coherence localization denominator                 1
local basis-change height                                 O(1)
return coefficient height                                 O(log(qE))
```

What is not supplied is a contraction of the complete folded production
complex.  The `R` role is a target derivative and the `S` role uses the
derivative collar; the complete global basis must include both and then
totalize them with colour, ordinary-jet, relation-resolution and constant
rows.  The current incidence proves that the displayed return itself causes
no finite localization loss.  It does not prove that the remaining global
`D_N` is boundary-sized.

## 7. Status

```text
ACTUAL R/S/C SPENCER INCIDENCE                 EMITTED
SAME-P LEIBNIZ SQUARE-ZERO                     PROVED
PRIMITIVE UNIT COHERENCE CONTRACTION           PROVED
LOCAL SPENCER D                                1
ALL-q DIAGONAL COLLAR SUPPORT                  PROVED
RETURN HEIGHT                                  LOGARITHMIC IN qE
RETURN-ONLY EVALUATION COMPATIBILITY           REFUTED
VERBATIM SPLIT-FOUR-FACE COMPARISON            REFUTED
COMPLETE FOLDED PRODUCTION HOMOTOPY            OPEN
GLOBAL ENDPOINT D_N BOUNDARY CONTROL           OPEN
FREA                                           OPEN
SCHANUEL                                       NOT CLAIMED
```

## 8. Checker

Run

```text
python computations/check_roy_linear_prime_typed_spencer_incidence.py
```

The checker derives (2.7) symbolically from one coefficient-bearing `P`,
builds the global role matrices, verifies their unit Smith contraction,
checks the collar for `0<=q<=8`, and proves both evaluation obstructions in
Section 5 using exact arithmetic.
