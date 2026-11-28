# Spencer normal couplers: contact classification and a surviving candidate

Date: 2026-11-28

## 0. Verdict

Use normal coordinates along the exponential curve,

```text
u=X-e^Z,  delta=partial_Z+X partial_X=partial_Z+u partial_u. (0.1)
```

For an operator of the form

```text
C=sum_(a=0)^A M_a(Z,X) partial_X^a delta^s,          (0.2)
```

the formal-local necessary and sufficient conditions for
`C(F_T) subset F_T`, in the relevant regime `0<=s<=T`, are

```text
ord_Z M_0(Z,e^Z)>=s,
ord_Z M_a(Z,e^Z)>=T  for every a>=1.                 (0.3)
```

For arbitrary `s`, replace the first contact order by `min(s,T)`.

The same conditions are necessary in a finite coefficient box whenever its
normal source jets through the required order are onto; without that stable
range, the exact finite criterion is simply `J_target C K_source=0` for a
kernel matrix `K_source`.

Unlike the Taylor breakers, (0.2) can restore the missing transverse jets.
Choose a Hermite--Pade multiplier `M` satisfying

```text
M(Z,e^Z)=O(Z^T),
e^Z partial_XM(Z,e^Z)=1+O(Z^r).                     (0.4)
```

Then

```text
C_M=M partial_X delta^s                              (0.5)
```

preserves `F_T`, while its output transverse derivative contains
`partial_X delta^sP` with unit leading coefficient.  Under the corresponding
finite normal-jet surjectivity condition it generates all first `r`
transverse channels.  Thus the transverse no-go has a genuine algebraic
escape.

The escape is not yet a height theorem.  Constructing (0.4) in bidegree
`(d,q)` requires at least `T+r` coefficients, and its normalized denominator
and primitive height are controlled by an explicit confluent-Hermite integer
matrix.  At active scale, the remaining problem is to obtain such a
multiplier with compatible typed boundaries and subcritical height.

Correction: (0.4) is a convenient identity normalization, not the minimum
condition for transverse rank.  It is enough that
`M_X(0,1)!=0`, because multiplication by
`e^Z M_X(Z,e^Z)` is then invertible modulo `Z^r`.  The minimal rank-existence
screen therefore has `T+1` rows.  See
`T4-SPENCER-UNIT-NORMAL-GAIN-REDUCTION-AUDIT.md`.

```text
FORMAL_CONTACT_CLASSIFICATION:                      NECESSARY_AND_SUFFICIENT
NORMAL_TERM_CONTACT_ORDER:                          T
TANGENTIAL_TERM_CONTACT_ORDER:                      s
MINIMUM_NORMALIZED_COEFFICIENT_COUNT:               T+r
FINITE_AUGMENTED_HERMITE_CERTIFICATE:                EXACT
NORMALIZED_DENOMINATOR_CERTIFICATE:                  SMITH_NORMAL_FORM
SPENCER_COUPLER_PRESERVES_F_T:                       PROVED
SPENCER_COUPLER_CAN_GENERATE_TRANSVERSE_JETS:        PROVED_IN_STABLE_RANGE
ACTIVE_TYPED_SUBCRITICAL_HEIGHT:                     OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Exact contact classification

Expand a source germ in the normal coordinate:

```text
P(Z,u)=sum_(a>=0) p_a(Z)u^a/a!.                     (1.1)
```

Membership in `F_T` says only

```text
p_0(Z)=P(Z,e^Z)=O(Z^T);                             (1.2)
```

the normal germs `p_a`, `a>=1`, are independent.  From (0.1),

```text
(partial_u^a delta^sP)(Z,0)=(D+a)^s p_a(Z).         (1.3)
```

Writing `m_a(Z)=M_a(Z,e^Z)`, restriction of (0.2) to the curve is

```text
(CP)(Z,e^Z)=sum_a m_a(Z)(D+a)^s p_a(Z).             (1.4)
```

For `a=0` and `s<=T`, `D^sp_0=O(Z^(T-s))`, so contact `s` is sufficient and
necessary.  For `s>T`, its order can be zero and contact `T` is necessary,
giving the uniform answer `min(s,T)`.
For each `a>=1`, `(D+a)^sp_a` is arbitrary, so contact `T` is sufficient and
necessary.  Independence of the `p_a` rules out cancellation between
different normal orders.  This proves (0.3).

For finite polynomials, sufficiency remains unconditional.  Necessity holds
whenever the finite source box realizes the normal jets used in the test.
The completely exact boundary-aware test is the rational matrix identity

```text
J_target C K_source=0,                              (1.5)
```

which is suitable for direct certification.

## 2. Minimum bidegree and the augmented Hermite matrix

Let `V_(d,q)` be the polynomials with

```text
deg_Z<=d, deg_X<=q,  n=(d+1)(q+1).                  (2.1)
```

The contact map

```text
M -> ([Z^h]M(Z,e^Z))_(0<=h<T)                      (2.2)
```

is a confluent Vandermonde matrix of rank `min(T,n)`.  Therefore a nonzero
contact-`T` multiplier exists exactly when

```text
(d+1)(q+1)>T.                                      (2.3)
```

To normalize the first `r` transverse jets as in (0.4), append the rows

```text
M -> ([Z^k]e^Z partial_XM(Z,e^Z))_(0<=k<r).        (2.4)
```

The exact finite existence certificate is

```text
rank [J_T;L_r]=T+r                                 (2.5)
```

together with solvability for right side `(0,...,0,1,0,...,0)`.  In
particular `n>=T+r` is necessary.  The finite Hermite argument in the
transverse-jet audit proves the useful sufficient stable-range condition

```text
d+1>r,
T<=(d+1-r)(q+1)+r.                                 (2.6)
```

Under (2.6), all `r` transverse rows are independent modulo the `T` contact
rows, so arbitrary normalized transverse data can be prescribed.  The
Pareto bidegree frontier is therefore governed by `n>=T+r`, with (2.6) an
explicit rigorous region on that frontier.  There is no unique scalar
"minimum bidegree": decreasing `d` requires increasing `q`, and conversely.

At the active powers, choices with roughly

```text
(d+1)(q+1)>T+r,
d<m, q<B                                            (2.7)
```

exist at the dimension level because `m(B+1)` has power `9/5`, whereas `T`
has power `27/20`.  Typed source dimensions and height still have to be
checked for a concrete schedule.

## 3. How the normal coupler restores transverse channels

Put `Q=partial_X delta^sP` and `Y=MQ`.  Since `M` has contact `T`,

```text
Y(Z,e^Z)=O(Z^T)                                    (3.1)
```

for every source `P`, proving preservation.  Differentiating normally gives

```text
e^Z partial_XY(Z,e^Z)
 =[e^Z partial_XM(Z,e^Z)]Q(Z,e^Z)
  +M(Z,e^Z)e^Z partial_XQ(Z,e^Z).                  (3.2)
```

The second term vanishes to order `T`, while the bracket in the first term
is a unit modulo `Z^r` by (0.4).  Hence the first `r` output transverse jets
are an invertible triangular transform of the first `r` jets of
`Q(Z,e^Z)`.

Normal source jets are unconstrained by `F_T`; in a finite box their
surjectivity is another explicit augmented-matrix rank test.  When it holds,
(0.5) generates all `r` channels that every middle-order Taylor breaker
misses.

A small exact certificate used by the checker is

```text
M=(3XZ^2-12XZ+12X+Z^3+3Z^2-12)/12.                (3.3)
```

It satisfies

```text
M(Z,e^Z)=Z^5/120+O(Z^6),
e^Z M_X(Z,e^Z)=1+O(Z^2).                           (3.4)
```

Thus it is a literal contact-`5`, two-transverse-channel multiplier.  On the
finite source example in the checker, `M partial_X delta` preserves `F_5`
and its output transverse matrix has rank two.

## 4. Exact denominator certificate

Use derivative-normalized longitudinal and transverse rows.  Their entries
are integers.  Let the resulting full-row-rank matrix be `A_(d,q,T,r)` and
let `b` encode the normalized data in (0.4).  If

```text
U A V=diag(s_1,...,s_(T+r))                         (4.1)
```

is a Smith normal form, the least positive common denominator of a rational
solution of `Ac=b` is exactly

```text
D_min=lcm_i s_i/gcd(s_i,(Ub)_i),                   (4.2)
```

with zero transformed right-side entries omitted in the usual way.  This is
the correct denominator invariant; bidegrees alone do not determine it.
The example (3.3) has normalized denominator `12` in the standard monomial
basis.

Clearing `D_min` produces an integral multiplier but multiplies its normal
gain and coefficient norm by the same scale.  A primitive integer kernel
vector exists for homogeneous contact alone, so homogeneous contact has no
intrinsic denominator; the denominator appears after fixing a unit normal
gain.  Any active construction must therefore audit both `D_min` and the
smallest solution height, not merely contact dimension.

## 5. Remaining gate

The candidate (0.5) escapes the transverse rank obstruction, but a complete
packet still needs all of the following finite certificates:

```text
J_target C K_source=0;
rank_Q Toeplitz(outputs)=m(B+1)-T;
all outputs integral after the chosen normalization;
max log norm <= global average + o(N).              (5.1)
```

The new result supplies the first condition and removes the known transverse
annihilator.  It does not establish the second through fourth conditions at
active scale.

## 6. Reproduction

Run

```powershell
python computations/check_t4_spencer_normal_coupler_contact.py
```

The checker verifies (3.3)--(3.4), exact finite preservation, recovery of
two transverse channels, augmented Hermite ranks, and the report markers.
