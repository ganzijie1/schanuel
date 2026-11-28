# Derivative-orbit high-precision theta pairing audit

Date: 2026-11-28

## 0. Verdict

There is an exact algebraic realization of the proposed multilevel-theta
multiplicity lift.  One Roy-small exponential polynomial of exact origin
order `nu` produces a same-label clean/boundary frame of rank `2r` after two
coordinated changes:

1. use the derivative orbit `P,DP,...,D^(2r-1)P`;
2. raise the truncated-log precision from the filtration anchor `T` to
   `L>=nu+1`.

The second clause is essential.  At the old precision `L=T`, truncation
boundary terms can collapse the boundary orbit even though the analytic
derivative orbit is triangular.  At `L>=nu+1`, the literal tail polynomials
have distinct `X`-adic orders and are therefore independent.

```text
DERIVATIVE-ORBIT CLEAN RANK r:                       PROVED
OLD-PRECISION L=T BOUNDARY RANK r:                  FALSE IN EXACT PACKETS
HIGH-PRECISION L>=nu+1 BOUNDARY RANK r:             PROVED
SAME-LABEL PAIRED RANK 2r OVER A LARGE NODE POOL:   PROVED ALGEBRAICALLY
ROY SMALLNESS OF 2r DERIVATIVES:                    PROVED WITH o(U) LOSS
COEFFICIENT HEIGHT OF 2r DERIVATIVES:               PROVED WITH o(N) LOSS
HIGH-PRECISION ROW ACCEPTED BY LITERAL T4 CONSUMER: OPEN
SUBCRITICAL CLEARING/NODE/METRIC COST:              OPEN
SCHANUEL PROVED:                                    FALSE
```

This replaces the false conservative `(NJ_r)` target by a moving,
same-object derivative flag.  It is the first route in the archive that
proves both rank halves from the actual multiplicity mechanism rather than
from a generic orientation hypothesis.

## 1. Setup

Let

```text
P in Z[Z,W],       deg_Z P<=A,       deg_W P<=B,
D=partial_Z+W partial_W,
f(z)=P(z,exp z),
ord_0 f=nu,
0<2r<=nu+1,        r<=B.                            (1.1)
```

Put

```text
Q_h=D^hP                  (0<=h<2r),
T=nu-2r+1.                                             (1.2)
```

Since `D^hP(z,exp z)=f^(h)(z)`, one has

```text
ord_0 Q_h(z,exp z)=nu-h.                              (1.3)
```

The orders in (1.3) are distinct, so the `2r` polynomials `Q_h` are
linearly independent.  Moreover

```text
Q_h in Lambda_(T+r)   for 0<=h<r,
Q_h in Lambda_T       for r<=h<2r.                   (1.4)
```

Thus the first half of the orbit is the deeper block and the second half is
the clean quotient block.

## 2. Exact clean anti-triangular block

Let `b_k(Q)` be the coefficient of `z^k` in `Q(z,exp z)`.  On the columns

```text
Q_r,Q_(r+1),...,Q_(2r-1)
```

and rows `b_T,...,b_(T+r-1)`, (1.3) gives a reverse triangular matrix.  Its
anti-diagonal entries are nonzero multiples of `f^(nu)(0)`:

```text
b_(nu-h)(Q_h)=f^(nu)(0)/(nu-h)! !=0.                 (2.1)
```

All entries below the order boundary vanish.  Hence

```text
rank J_[T,T+r)(span(Q_0,...,Q_(2r-1)))=r,
span(Q_h:h<2r) intersect Lambda_(T+r)
  =span(Q_0,...,Q_(r-1)).                            (2.2)
```

This is an intrinsic moving flag.  It does not assert the false statement
that the next jets at the earlier conservative cutoff are nonzero.

## 3. High-precision truncated-log quotient

For `L>=T`, set

```text
ell_L(X)=sum_(1<=k<L)(-1)^(k-1)X^k/k,
u_i^(L)(X)=ell_L(X)^i mod X^L.                       (3.1)
```

Write

```text
D^rQ(Z,1+X)=sum_(i=0)^A Z^i q_(r,i)(X)
```

and define

```text
H_(r,T,L)(Q;X)=sum_i u_i^(L)(X)q_(r,i)(X),
Beta_(r,T,L)(Q;X)=X^(-(T-r))H_(r,T,L)(Q;X).          (3.2)
```

For `Q in Lambda_T`, the first `T-r` coefficients in (3.2) agree with the
analytic substitution and vanish, so `Beta` is a polynomial.  Its first
`r` coefficients are the clean adjacent jets.  If
`Q in Lambda_(T+r)`, they vanish and

```text
Beta_(r,T,L)(Q;X)=X^r E_(r,T,L)(Q;X).                (3.3)
```

The degree bound is

```text
deg E_(r,T,L)<=L+B-T-1.                              (3.4)
```

The old packet uses `L=T`, for which only coefficients below the truncation
boundary agree with the analytic logarithm.  After division by `X^T`, the
truncation error starts in degree zero.  Therefore analytic derivative
orders do not control `ord_X E_(r,T,T)`.  Exact packets in the checker have
boundary-orbit ranks `2,2,2` for target ranks `3,4,2`, respectively.

## 4. Boundary triangularity at `L>=nu+1`

Take `Q_h=D^hP`, `0<=h<r`.  The analytic series associated with (3.3) is

```text
X^(-T) f^(r+h)(log(1+X)).                            (4.1)
```

Its exact `X`-adic order is

```text
nu-r-h-T=r-1-h.                                      (4.2)
```

The precision condition `L>=nu+1` makes the truncated and analytic
substitutions agree through all coefficients needed in (4.2).  Consequently

```text
ord_X E_(r,T,L)(D^hP;X)=r-1-h,       0<=h<r.         (4.3)
```

The orders in (4.3) are distinct.  Hence

```text
dim span{E_(r,T,L)(D^hP;X):0<=h<r}=r.                (4.4)
```

For the minimal precision `L=nu+1`, (3.4) becomes

```text
deg E<=B+2r-1.                                       (4.5)
```

Thus evaluation on any `B+2r` distinct nonzero nodes is injective on the
whole possible tail space.  Boundary row pivots give `r` labels.  The clean
rows on the same distinct labels are the usual triangular transform of a
Vandermonde packet, hence are independent.  The filtered common-label lemma
then gives a rank-`2r` paired frame on the derivative orbit.

The rowwise finite factor is still explicit.  Evaluating (3.2) at `X=p`
and clearing the common truncated-log denominator produces a factor
`p^(T-r)` before `Beta`, while (3.3) contributes the additional `p^r` on
the deeper block.  These factors must remain on their selected rows.

## 5. Roy-smallness and coefficient height

The derivation preserves the bidegree box.  In the monomial coefficient
norm,

```text
H(D^hP)<=(A+B)^h H(P).                               (5.1)
```

For `h<2r` on the active schedule,

```text
log H(D^hP)<=log H(P)+O(r log(A+B))
            =log H(P)+N^(3/5+o(1)).                  (5.2)
```

The added term is `o(N)`, so a harmless parameter margin keeps the full
orbit inside the coefficient-height budget.

If `f` is `exp(-U)`-small on a disk and one retains a fixed Cauchy margin,

```text
sup |f^(h)| <= h! rho^(-h) exp(-U),
log(h! rho^(-h))=N^(3/5+o(1))=o(U).                  (5.3)
```

Therefore all `2r` orbit vectors remain Roy-small with the same leading
exponent.  The derivative-orbit construction itself has no analytic
smallness deficit.

## 6. The two remaining costs

### 6.1 T4 ownership

The high-precision row is still a rational linear combination of the same
coefficient specializations at one label, so it is a legitimate row in the
complete coefficient fibre.  It is not, however, the previously emitted
literal T4 conormal row, which used precision `L=T`; generically it is not
even in the span of all old derivative-conormal rows at that same node.  Its
boundary fibre also grows from `Poly_(<B)` to `Poly_(<B+2r)`.  A complete
proof needs a based map

```text
HighPrecisionThetaT4Transport
```

that carries the `L=nu+1` selected rows, their labels, primitive clearing,
and their Gram to the same T4/T2 determinant line.

### 6.2 Critical clearing and evaluation height

One common denominator `(L-1)!` clears all powers `u_i^(L)` in one row.  Its
logarithm is `L log L+O(L)`.  Across `r` selected rows the rigorous raw
exterior cost is

```text
r L log L.                                           (6.1)
```

If `nu` is at the first Cauchy boundary `U/log U`, (6.1) lies at the active
gain scale `rU=N^(39/20+o(1))`; leading constants and same-line adelic
cancellation decide the result.  If `nu` is allowed to approach the ambient
dimension, the raw bound is supercritical.  Likewise, evaluating degree
`B+2r-1` polynomials at growing primes must be booked on the same line.
For selected primes `p>L`, rowwise primitive reduction is a `p`-unit and
therefore preserves the factors `p^(T-r)` and `p^T`; it does not remove the
small-prime factorial cost.  A direct maximal-minor-content calculation now
shows that reducing `r log((L-1)!)` to one copy of the factorial is false for
the emitted coefficient rows: for primes `L/2<q<L`, explicit Vandermonde
unit minors have zero `q`-valuation.  The rigorous raw ledger is therefore
rowwise.  Any improvement must instead identify an already-owned old
`F_T^r` determinant line and charge only the relative halo ratio
`F_L/F_T`; it cannot come from primitive content of these rows alone.

Therefore the rank problem is solved for the new orbit packet, but the
height theorem becomes:

```text
DerivativeOrbitHighPrecisionHeight:
  prove jet escape giving nu=O(U/log U), and/or construct a literal common
  F_T owner so only the relative halo ratio is new;
  cancel the remaining node factors adelically on the literal T4/T2 line;
  control the primitive residual row heights and the canonical-correlation
  determinant after this cancellation.
```

The sharper exact-order audit rules out the narrower target
`nu=T_cons+O(r polylog N)`: Cauchy integrality forces every raw generator to
vanish through the Lambert-W boundary
`K_C=U/W(U/(eR))+O(1)`, whose gap above `T_cons` is much larger than `r`.
An exact-jet colour refinement gives a stronger negative result.  The current
existence-only affine-box module does not force either escape within
`O(r polylog N)` after `K_C` or a universal `nu=O(U/log U)`: one may refine
the colour classes by all those exact jet values while retaining a huge Roy
fibre.  A positive route now needs an `AntiConcentratedRoySelection` theorem,
not a consequence of the unspecified-largest-fibre argument.

### 6.3 Single-prime confluent replacement

The distinct-node implementation is also unnecessary.  For the high tails
`E_h`, `0<=h<r`, form the Hasse Wronskian

```text
W_E(X)=det(partial^[k] E_h(X))_(0<=k,h<r).
```

Their distinct initial orders make `W_E(0)` nonzero.  After clearing the
common denominators, choose one prime `p>L` avoiding this integer and the
clean basis determinant.  Then `W_E(p)` is a `p`-unit and the labels
`(p,0),...,(p,r-1)` give the same-label paired rank `2r`.  On the complete
shared halo `Poly_<2r`, the Hasse-jet translation matrix at `p` is upper
triangular with determinant one and inverse the translation at `-p`.

Thus no multinode fold is required.  The remaining transport is the literal
single-prime based map and its weighted-T2 projected Gram, including the
actual old/halo cross pairing; rank, Smith and marginal Gram data do not
determine that pairing.

## 7. Consequence

Multilevel theta lifting is not merely an analogy here.  The derivative
orbit plus higher logarithmic precision and one-prime Hasse confluence give
an exact same-label paired-rank theorem with unimodular algebraic halo
return.  They remove both generic-orientation work at the conservative
next-jet flag and the multinode fold.  The active route should now prioritize
the literal single-prime T4 transport, its actual weighted-T2 cross Gram, and
the critical adelic height ledger, rather than continue trying to prove the
false `NJ_r(T_cons)` or universal jet-escape statements.

## 8. Reproduction

Run

```powershell
python computations/check_t4_derivative_orbit_high_precision_theta_pairing.py
python computations/check_t4_single_prime_confluent_high_precision_pairing.py
```

The checkers use exact rational arithmetic.  They verify the clean
anti-triangular rank, the exact deeper orbit, failure of the old-precision
tail rank, restoration of the distinct tail orders at `L=nu+1`, the degree
bound, Hasse-Wronskian nonvanishing, p-unit prime selection, unimodular Hasse
translation, and same-label paired rank in several literal packets.
