# T4 `(BT_r)` truncated-log tail / prime-pool restriction audit

Date: 2026-11-28

## 0. Verdict

Write

```text
S=S_short subset Lambda_T,
K_r=S intersect Lambda_(T+r),
r=N^(3/5+o(1)).                                      (0.1)
```

At the common derivative depth `h=r`, the literal boundary labels are

```text
R_p(P)=p^r E_r(P;p),                                 (0.2)
```

where `E_r(P;X)` is a polynomial of degree `<B`.  For any set `Pcal` of at
least `B` distinct nonzero nodes, there is an exact rank identity

```text
rank((p^r E_r(-;p))_(p in Pcal) on K_r)
   =dim E_r(K_r).                                    (0.3)
```

Thus an overcomplete prime pool solves the evaluation/selection part of
`(BT_r)` completely.  It cannot create tail rank: `(BT_r)` is equivalent to

```text
dim E_r(K_r)>=r                                      (0.4)
```

once `|Pcal|>=B`.  If `(NJ_r)` also holds, the clean rows form a uniform
Vandermonde matroid on distinct primes, so any `r` boundary pivot labels are
automatically clean-independent.  Linear matroid intersection then has no
additional obstruction and preserves the same labels.

The current Roy-short information does not prove (0.4).  Even granting the
strong ambient conjecture

```text
E_r:Lambda_(T+r) -> Poly_(<B) is onto,               (0.5)
```

restriction only gives

```text
dim E_r(K_r)>=B-codim_(Lambda_T)(S).                 (0.6)
```

with the right side truncated at zero.  At the active scales

```text
B,r=N^(3/5+o(1)),
codim S<=C=N^(17/10+o(1)),                           (0.7)
```

this yields nothing.  The bound is sharp.  There is a codimension-`B`
subspace `S` for which the next `r` jets are onto, ambient `E_r` is onto,
but `E_r(S intersect Lambda_(T+r))=0`.  The checker constructs this
subspace inside a literal finite origin-jet packet.  A scalable coordinate
version has a unit integral basis, so generic short-vector supply and
dimension alone cannot exclude the obstruction.

Toeplitz/Forney structure can prove or organize (0.5), but it does not
control the position of `S_short` relative to `ker E_r`.  A new
same-object restricted-tail transversality theorem remains necessary.

```text
LITERAL_E_R_FORMULA:                                PROVED
PRIME_POOL_RANK_EQUALS_RESTRICTED_TAIL_IMAGE:        PROVED
SAME_LABEL_BOUNDARY_PIVOTS_KEEP_CLEAN_VANDERMONDE:   PROVED
MATROID_INTERSECTION_ADDS_NO_LOSS_AFTER_NJ_R:        PROVED
AMBIENT_TRUNCATED_LOG_TAIL_SURJECTIVITY:              OPEN_GENERAL_FULL_RANK_IN_TESTS
CODIMENSION_ONLY_RESTRICTION_BOUND:                  SHARP
ACTIVE_CODIMENSION_FORCES_BT_R:                      FALSE
BT_R_ON_ACTUAL_DEEPER_SHORT_KERNEL:                  OPEN
NJ_R_AT_CONSERVATIVE_T_CONS:                         FALSE, RANK ZERO
NJ_R_AT_INTRINSIC/ADAPTIVE_BOUNDARY:                 OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Literal formula for `E_r`

Put `X=W-1` and write

```text
P(Z,1+X)=sum_(i=0)^A Z^i p_i(X),
ell_T(X)=sum_(1<=k<T)(-1)^(k-1)X^k/k,
u_i^(T)(X)=ell_T(X)^i mod X^T.                       (1.1)
```

Let

```text
D=partial_Z+W partial_W,
D^r P(Z,1+X)=sum_(i=0)^A Z^i q_(r,i)(X).             (1.2)
```

For `P in Lambda_T`, define the truncated-log quotient

```text
Q_(r,T)(P;X)
 =X^(-(T-r)) sum_(i=0)^A u_i^(T)(X)q_(r,i)(X).       (1.3)
```

The origin-jet conditions make (1.3) a polynomial, and the proved split is

```text
Q_(r,T)=J_(<r)A_r+X^r E_r,       deg E_r<B.          (1.4)
```

On `Lambda_(T+r)`, the next `r` jets vanish and hence the clean term is
zero.  Therefore the boundary tail has the particularly simple literal
formula

```text
E_r(P;X)
 =X^(-T) sum_(i=0)^A u_i^(T)(X)q_(r,i)(X),
 P in Lambda_(T+r).                                  (1.5)
```

This is the object in `(BT_r)`.  It is not the complete return `P(Z,p)`,
nor the full derivative-conormal stack over many depths.

In monomial bases, (1.5) is a finite convolution of truncated logarithm
coefficients with the binomial/Krylov coefficients of `D^r`.  Its matrix is
a finite log-Toeplitz boundary matrix.  Translation-code and Forney theory
describe its rational kernel and degree profile.  They do not imply that a
separately selected subspace avoids that kernel.

## 2. Exact overcomplete prime-pool theorem

Let

```text
U=E_r(K_r) subset Poly_(<B).
```

For distinct nodes `p_1,...,p_m`, define

```text
ev_Pcal:Poly_(<B)->Q^m,
F |-> (F(p_1),...,F(p_m)).                           (2.1)
```

If `m>=B`, this map is injective: a polynomial of degree `<B` with `B`
distinct roots is zero.  Multiplication by the invertible diagonal
`diag(p_1^r,...,p_m^r)` does not change rank.  This proves (0.3).

Consequently:

```text
BT_r over an overcomplete pool
 <=> dim U>=r.                                       (2.2)
```

If `dim U=d`, row-pivot selection produces `d` labels whose evaluations on
`U` are independent.  Selecting any `r<=d` of those pivots gives the
required boundary labels.  No random prime distribution or anti-
concentration is needed after `m>=B`.

The finite factors remain on the same rows.  For source vectors
`P_1,...,P_r` and selected labels `I`,

```text
det(R_I(P_j))
 =(product_(p in I)p^r) det(E_r(P_j;p)).             (2.3)
```

This is an exact raw determinant identity.  Any later primitive saturation
must still charge its content, but prime-pool selection itself does not
change labels or discard the displayed factors.

## 3. Why matroid intersection becomes exact here

Assume `(NJ_r)`.  At common depth `h=r`, the clean row at node `p` is a
fixed invertible triangular transform of

```text
(1,p,...,p^(r-1)).                                   (3.1)
```

Thus every `r` distinct labels are independent in the clean matroid.  On a
pool of distinct primes, that matroid is the uniform matroid `U_(r,m)`.
The boundary matroid has rank `dim E_r(K_r)` by (0.3).  Hence its common
independent-set number with the clean matroid is exactly

```text
min(r,dim E_r(K_r)).                                 (3.2)
```

This is stronger than a generic matroid-intersection lower bound: once
`(NJ_r)` is granted, the min-max condition reduces precisely to `(BT_r)`.

For primes in one interval `[P,2P)`, the clean Vandermonde is also a unit at
every selected label prime.  Indeed, for distinct selected primes
`p_i,p_j,p_k`, one has `0<|p_j-p_i|<P<=p_k`, so `p_k` cannot divide the
difference.  This retains the existing finite-place owner convention.

## 4. The sharp restriction inequality

Let `V=Lambda_T tensor Q`, `F=Lambda_(T+r) tensor Q`, and let
`E=E_r:F->Q^B`.  For every subspace `S subset V`,

```text
codim_F(S intersect F)<=codim_V S.                  (4.1)
```

Therefore restricting a linear map loses at most that codimension:

```text
rank(E|_(S intersect F))
 >=max(0,rank(E)-codim_V S).                         (4.2)
```

Even if `rank(E)=B`, the active estimate `C>>B` makes (4.2) zero.  Increasing
the number of evaluation primes does not alter (4.2), because all their
rows factor through the same `B`-dimensional map `E`.

The inequality is sharp while preserving the next-jet quotient.  Suppose
the next-jet map

```text
J:V->Q^r,          F=ker J                           (4.3)
```

is onto and `E:F->Q^B` is onto.  Choose a complement `U` of `F` on which
`J` is an isomorphism, and put

```text
S_bad=U direct_sum ker E.                            (4.4)
```

Then

```text
codim_V S_bad=B,
rank(J|S_bad)=r,
S_bad intersect F=ker E,
rank(E|_(S_bad intersect F))=0.                      (4.5)
```

Thus even `(NJ_r)`, ambient tail surjectivity, and a short-space codimension
far smaller than the ambient dimension do not imply `(BT_r)`.

The checker realizes (4.4) in the literal packet

```text
(A,B,T,r)=(3,4,8,3),                                 (4.6)
```

where the next-jet rank is `3` and the literal tail rank is `4`.  It obtains
a codimension-four `S_bad` with full next-jet rank and zero restricted tail.
This is a finite exact witness, not an assertion that the actual Roy-short
span equals `S_bad`.

There is also a scalable integral coordinate model.  Take

```text
V=U direct_sum Y direct_sum Z,
F=Y direct_sum Z,
J=projection to U,
E=projection of F to Y,
S_bad=U direct_sum Z.                                (4.7)
```

All spaces have standard unit integral bases.  Taking `dim U=r`,
`dim Y=B`, and arbitrarily large `dim Z` matches the active rank hierarchy
and shows that a supply of many individually short vectors, without a
same-object orientation theorem, still permits complete `(BT_r)` failure.

## 5. What overcomplete depths can and cannot change

At one fixed depth, the target cap is `B`; no number of primes raises it.
Using several derivative depths replaces `E_r` by a larger direct sum of
tail maps and may beat a codimension bound.  But that is a different gate:
the clean rows then have different triangular flags and the finite factors
are `p^(T-h)` at different `h`.  One must prove a new same-label matroid
intersection theorem and retain each depth's finite owner.

Even taking `r` depths gives boundary target rank at most `rB`, whose active
power is `6/5`, still below `C` of power `17/10`.  Taking all `A` depths can
reach power `A+B=9/5` and underlies the already proved selected-level
derivative-conormal survival theorem.  It does not prove the fixed-depth
statement `(BT_r)` or the common-depth Vandermonde certificate.

Hence the overcomplete derivative theorem is a possible redesign of the
consumer, not a proof of the present filtered gate.

## 6. Minimal missing theorem

The exact remaining supplier is:

```text
RoyShortRestrictedTruncatedTail(N):
  first anchor T at an intrinsic/adaptive common-order boundary where the
  clean next-jet block is not inside the Cauchy forced-zero collar;
  use the actual affine-box Roy-short span S_short subset Lambda_T;
  put K_r=S_short intersect Lambda_(T+r) for the same r and same origin flag;
  prove dim E_r(K_r)>=r using the literal formula (1.5);
  choose at least B admissible label primes in one short interval;
  select r boundary pivots from their evaluations;
  retain the same labels for the clean Vandermonde rows and the factors p^r;
  charge coefficient clearing, saturation and every selected local content;
  transport the resulting paired determinant to the literal T4/T2 metric.
```

The genuinely new clause is the third one.  Prime density, Vandermonde,
Toeplitz rank, Forney indices and matroid intersection are exact compilers
after it; none currently proves it.

## 7. Reproduction

Run:

```powershell
python computations/check_t4_bt_r_truncated_log_tail_prime_pool_restriction.py
```

The checker verifies the literal tail formula on deeper origin kernels,
ambient tail ranks, the prime-pool rank identity, same-label pivot
selection with exact row factors, the sharp literal restriction witness,
and the scalable unit-coordinate obstruction.
