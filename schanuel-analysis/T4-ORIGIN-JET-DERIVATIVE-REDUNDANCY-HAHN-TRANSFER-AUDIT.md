# Derivative redundancy and the Hahn base case for origin-jet Pluecker energy

Date: 2026-11-28

## 0. Verdict

For the ordinary-coefficient origin-jet matrix

```text
J_s(A,B)[k,(i,j)]=(k)_i j^(k-i),
0<=k<s, 0<=i<=A, 0<=j<=B,
```

write `Delta_s(A,B)` for its top determinantal divisor and

```text
H_s(A,B)=det(J_s J_s^t)/Delta_s(A,B)^2,
g_s(A,B)=Delta_(s+1)(A,B)/Delta_s(A,B),
Q_s(A,B)=H_(s+1)(A,B)/H_s(A,B).
```

This audit proves two genuine monotonicity mechanisms.

First, differentiation removes one derivative layer without worsening the
normalized one-step Pluecker multiplier:

```text
Q_s(A,B) >= Q_(s-1)(A-1,B)                         (0.1)
```

whenever both sides have full row rank.  More precisely, if `kappa_s(A,B)`
is the squared minimum origin-jet norm of a monic polynomial of degree `s`,
then

```text
kappa_s(A,B) >= s^2 kappa_(s-1)(A-1,B),
g_s(A,B) | s g_(s-1)(A-1,B).                       (0.2)
```

The stronger form allows any family of pairwise disjoint derivative
windows `W_h=[r_h,r_h+a_h]`.  If every associated core packet has full row
rank, then

```text
Q_s(A,B)
 >= sum_h m_h^2 Q_(s-r_h)(a_h,B),                  (0.3)
m_h=(s)_(r_h) g_(s-r_h)(a_h,B)/g_s(A,B)
    in Z\{0}.                                       (0.4)
```

Thus derivative redundancy is additive across disjoint windows, with
explicit nonzero integer-square coefficients.

Second, for ordinary values (`A=0`) the discrete Gram/Hahn norm gives the
closed formula

```text
Q_s(0,B)
 = (B+s+1)! (s!)^2
   / ((2s+1)(B-s)!((2s)!)^2).                      (0.5)
```

Consequently

```text
H_(s+1)(A,B) >= H_s(A,B)
        whenever s <= A+floor(B/2).                (0.6)
```

This is a rigorous enlargement of the previously proved trivial initial
range.  It does **not** reach the active cutoff:

```text
A=N^(24/20+o(1)), B=N^(12/20+o(1)),
T=N^(27/20+o(1)).                                  (0.7)
```

Thus neither (0.1) nor total positivity of the ordinary Vandermonde base
proves `LowRateHermitePlueckerMonotonicity` at `s=T`.  The window theorem
does reduce the active problem to the half-rate core (5.7), but that core
theorem remains open.  A complete proof must exploit the repeated-node
Hermite structure at positive derivative depth; ordinary total positivity
and whole-layer differentiation do not supply it.

```text
DERIVATIVE_REDUNDANCY_TRANSFER_Q:                   PROVED
DISJOINT_DERIVATIVE_WINDOW_INTEGER_SQUARE_BOUND:    PROVED
CHARACTERISTIC_IDEAL_DIVISIBILITY:                  PROVED
ORDINARY_VALUE_HAHN_MULTIPLIER_FORMULA:              PROVED
MONOTONICITY_FOR_S_LE_A_PLUS_FLOOR_B_OVER_2:         PROVED
HALF_RATE_HERMITE_CORE_MONOTONICITY:                 OPEN
ACTIVE_T_INSIDE_PROVED_MONOTONICITY_REGION:          FALSE
LOW_RATE_HERMITE_PLUECKER_MONOTONICITY:              OPEN
ACTIVE_INTRINSIC_SCHUR_SMITH_BOUND:                  OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. The characteristic quotient and Christoffel quotient

Let

```text
V_s(A,B)={ (p^(i)(j))_(i,j) : deg p<=s } subset R^n
```

and let `L_s=V_s intersect Z^n`.  The leading-coefficient image of `L_s`
is a rank-one subgroup of `Q`, namely

```text
lc(L_s)=(1/g_s(A,B)) Z.                             (1.1)
```

This is the standard determinantal-divisor description of the last
characteristic ideal: adjoining the row of `x^s` multiplies the top
determinantal divisor by `g_s`.

Let

```text
kappa_s(A,B)=min {sum_(j=0)^B sum_(i=0)^A |p^(i)(j)|^2:
                  p monic, deg p=s}.                (1.2)
```

Schur complementation and (1.1) give

```text
Q_s(A,B)=kappa_s(A,B)/g_s(A,B)^2.                   (1.3)
```

This is the one-step version of the intrinsic Schur--Smith identity.  It is
important that the same characteristic quotient occurs in both factors;
separate bounds that ignore (1.1) generally lose the needed cancellation.

## 2. Disjoint derivative-window amplification

Let

```text
W_h=[r_h,r_h+a_h] subset {0,...,A}                  (2.1)
```

be pairwise disjoint integer intervals.  Assume `0<=r_h<=s` and

```text
s-r_h+1 <= (a_h+1)(B+1),                            (2.2)
```

so that the core matrix defining `Q_(s-r_h)(a_h,B)` has full row rank.
For any monic polynomial `p` of degree `s`, put

```text
q_h=p^(r_h)/(s)_(r_h).
```

Then `q_h` is monic of degree `s-r_h`, and disjointness of the windows
gives the Archimedean inequality

```text
||p||_(A,B)^2
 >= sum_h (s)_(r_h)^2 ||q_h||_(a_h,B)^2
 >= sum_h (s)_(r_h)^2 kappa_(s-r_h)(a_h,B).         (2.3)
```

For the integral half, choose an integral full jet whose representing
polynomial has leading coefficient `1/g_s(A,B)`.  Its `r_h`-th derivative
has integral jets of orders `0,...,a_h` and leading coefficient
`(s)_(r_h)/g_s(A,B)`.  The core version of (1.1) therefore gives

```text
(s)_(r_h)/g_s(A,B)
 =m_h/g_(s-r_h)(a_h,B),
m_h in Z\{0}.                                       (2.4)
```

Dividing (2.3) by `g_s(A,B)^2` and using (1.3) proves (0.3)--(0.4).
The integer squares are not optional constants: they record the exact
index between the full characteristic ideal and the characteristic ideal
seen by each derivative window.

Taking one window `[1,A]` recovers (0.1).  More generally, taking a single
window `[r,r+a]` gives

```text
Q_s(A,B)>=Q_(s-r)(a,B).                             (2.5)
```

This includes monotonicity under discarding unused upper derivative layers
(`r=0`) and simultaneous degree/layer lowering (`r>0`).

## 3. Differentiation cannot worsen the normalized multiplier

For every monic degree-`s` polynomial `p`, `p'/s` is monic of degree
`s-1`, and

```text
sum_j sum_(i=0)^(A-1) |(p'/s)^(i)(j)|^2
 <= (1/s^2) sum_j sum_(i=0)^A |p^(i)(j)|^2.
```

Taking infima proves the Archimedean half of (0.2).

For the integral half, choose an element of `L_s(A,B)` with leading
coefficient `1/g_s(A,B)`.  Its derivative has integral derivatives of
orders `0,...,A-1` at every node and leading coefficient
`s/g_s(A,B)`.  By (1.1) for `(s-1,A-1,B)`,

```text
s/g_s(A,B) in (1/g_(s-1)(A-1,B)) Z.
```

Equivalently,

```text
g_s(A,B) divides s g_(s-1)(A-1,B).                  (3.1)
```

Combining the two parts with (1.3) proves (0.1).  Iteration yields

```text
Q_s(A,B) >= Q_(s-l)(A-l,B)                          (3.2)
```

for every `l` for which all intermediate packets retain full row rank.
This is an exact redundancy transfer, not numerical evidence.

There is also a useful operator explanation.  If `r_k` is row `k` and `S`
shifts each node block from derivative order `i+1` to `i`, then

```text
r_k S=k r_(k-1)(I-P_A),
[X,S]=I-(A+1)P_A,                                   (3.3)
```

where `X` is multiplication by `x` on jets and `P_A` is the projection to
the top derivative coordinate at every node.  The Weyl relation fails only
in a boundary space of rank `B+1`.  Formula (0.1) is the determinant-free
consequence obtained without estimating that boundary observability term.

## 4. Exact ordinary-value base case

For `A=0`, the maximal minors of `J_s(0,B)` are Vandermonde determinants on
`s`-subsets of `{0,...,B}`.  Consecutive integer nodes have

```text
g_s(0,B)=s!.                                        (4.1)
```

The monic discrete Gram (equivalently Hahn) polynomial of degree `s` for
counting measure on `{0,...,B}` has squared norm

```text
kappa_s(0,B)
 =(B+s+1)! /
   ((2s+1)(B-s)! binom(2s,s)^2).                    (4.2)
```

For completeness, this normalization follows from the finite Rodrigues
formula

```text
P_s(x)=s!/(2s)! Delta^s
       [(x)_(falling s)(x-B-1)_(falling s)].         (4.3)
```

The leading coefficient is one because an `s`-fold forward difference
multiplies the leading coefficient of a degree-`2s` polynomial by
`(2s)!/s!`.  Repeated finite summation by parts shows that `P_s` is
orthogonal to `1,x,...,x^(s-1)`; the two falling factorials kill all
boundary terms.  Applying the same summation by parts to `P_s^2`, followed
by the Chu--Vandermonde factorial sum, gives (4.2).  This is also an
independent direct derivation of the Cauchy--Binet Vandermonde sum used in
the checker.

Substitution of (4.1) into (1.3) proves (0.5).  The formula can also be
verified directly from the Cauchy--Binet Vandermonde sum; no asymptotic or
floating-point spectral estimate enters it.

The right side of (0.5) is increasing in `B`.  At `B=2s`, it simplifies to

```text
Q_s(0,2s)=product_(r=1)^s (2s+1+r)/(s+r)>1.         (4.4)
```

Thus `Q_s(0,B)>=1` whenever `2s<=B`.  If
`s<=A+floor(B/2)`, apply (3.2) with `l=min(A,s)`.
When `s<=A`, it ends at `Q_0(A-s,B)=B+1`; otherwise it ends at
`Q_(s-A)(0,B)` and (4.4) applies.  This proves (0.6).

## 5. Active reduction to a half-rate Hermite core

For a degree `s` in the active range, define

```text
a_*(s,B)=ceil(2(s+1)/(B+1))-1.                     (5.1)
```

Then the core packet has rate at most one half:

```text
(s+1)/((a_*+1)(B+1))<=1/2.                         (5.2)
```

At the active powers,

```text
a_*=N^(15/20+o(1)) << A=N^(24/20+o(1)),            (5.3)
```

so `[0,a_*]` is an available derivative window.  Formula (2.5) gives the
unconditional reduction

```text
Q_s(A,B)>=Q_s(a_*,B).                              (5.4)
```

Moreover, the full derivative range contains

```text
M=floor((A+1)/(a_*+1))
 =N^(9/20+o(1))                                    (5.5)
```

pairwise disjoint windows of length `a_*+1`.  Their left endpoints are
`r_h=h(a_*+1)`.  Since `A<s` at the active powers, all satisfy `r_h<=s`,
and their core rates are also at most one half because `s-r_h<=s`.
Consequently (0.3) gives

```text
Q_s(A,B)>=sum_(h=0)^(M-1)
             m_h^2 Q_(s-r_h)(a_*,B).               (5.6)
```

This identifies a precise sufficient theorem:

```text
HalfRateHermiteCoreMonotonicity:
  Q_d(a,B)>=1 whenever 2(d+1)<=(a+1)(B+1).         (5.7)
```

If (5.7) were proved, one window would establish active monotonicity, while
all windows would give `Q_s(A,B)>=M`.  **The statement (5.7) is open.**
Neither the exact Hahn result (which has `a=0`) nor total positivity of
prefix-confluent minors proves it for repeated derivative layers.

Thus (5.4)--(5.6) are proved reductions; the half-rate core theorem is not
being asserted as a theorem.

## 6. Why the current theorems still miss the active rectangle

At the active powers, `T/(A+B/2)=N^(3/20+o(1))`, so (0.6) is not close
enough to assert the required stepwise monotonicity.  Iterating (3.2) to the
largest rank-admissible `l` leaves parameters satisfying approximately

```text
A-l ~ T/(B+1),
s-l ~ (A-l+1)(B+1),                                (6.1)
```

namely a near-square confluent packet.  Its late-flag energy can decrease,
so replacing it by the ordinary Hahn formula is invalid.

This also identifies the exact limitation of a naive total-positivity
argument.  Total positivity controls the ordinary Vandermonde base and
prefix-confluent minors.  The energy `H_s(A,B)` sums all maximal minors and
divides by their common Smith content; non-prefix Hermite selections and the
repeated-node characteristic ideal remain.  Positivity alone supplies
neither an injection of normalized Pluecker coordinates nor the estimate

```text
log H_T-log H_(T+q)
 <= O((T^2/n) polylog n).                           (6.2)
```

## 7. Sharpened remaining interface

The preceding theorem suggests a more local target than unrestricted
Pluecker monotonicity.

```text
HermiteCellContraction:
  construct a balanced ordering of the (A+1)(B+1) jet cells such that
  deleting one cell and lowering degree by one changes the normalized
  Christoffel/characteristic quotient by exp(O((s/n) polylog n)).
                                                               (7.1)
```

If (7.1) can be iterated coherently over the `q` adjacent degrees, its total
cost is `O(Tq/n polylog n)`, which is even below (6.2).  A weaker block form
with total cost `O(T^2/n polylog n)` is sufficient.  Bhargava-style
`p`-orderings address the characteristic ideal in (7.1), while a repeated-
node Christoffel or discrete Sobolev estimate must control the Archimedean
factor on the **same ordering**.  Neither component by itself proves (7.1).

Thus the result of this audit is a theorem and a sharper reduction, not a
proof of the active intrinsic bound.

## 8. Reproduction

Run

```powershell
python computations/check_t4_origin_jet_derivative_redundancy_hahn_transfer.py
```

The checker verifies exact Smith divisibility, the integer-square
multiwindow inequality, exact rational inequalities in (0.1), the Hahn
formula against direct Smith--Gram energies, the proved monotonicity region,
asymmetric packets, the truncated Weyl relation, and the active half-rate
exponent reduction.
