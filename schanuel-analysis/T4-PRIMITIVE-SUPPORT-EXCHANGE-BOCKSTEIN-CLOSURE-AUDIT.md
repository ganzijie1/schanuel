# Primitive support exchange: failure and Bockstein-closure repair

Date: 2026-11-28

## 0. Verdict

For the exponential jet matrix

```text
J_T[h;(i,j)]=(h)_i j^(h-i),
K_Z=ker(J_T:Z^D -> Z^T),       D=(A+1)(B+1),
r=D-T,                                                   (0.1)
```

let `q_rho` denote the primitive integral type-I cofactor circuit attached to
a normal profile

```text
0<=rho_j<=A+1,        sum_j rho_j=T+1.                 (0.2)
```

The literal `PrimitiveSupportExchange` target is false: adjacent profiles do
not necessarily transport enough minimum-`v_2` deletion support to construct
a mod-two unitriangular basis of `K_Z`.

A strict small counterexample is

```text
(A,B,T)=(1,6,10),     D=14,     r=4.                  (0.3)
```

There are 77 profiles satisfying (0.2).  Their primitive circuits span the
four-dimensional rational kernel, but their reductions modulo two have rank
only three.  Hence no selection of primitive profile circuits has an odd
`4 x 4` coordinate minor.  Moreover, no single adjacent profile pair can be
added or subtracted and divided by two to supply the missing fourth parity
direction.

There is, however, an exact repair.  Let `L_prof` be the integer span of all
primitive profile circuits and close it under Bockstein division:

```text
L^(0)=L_prof,
L^(n+1)=L^(n)+(1/2)(L^(n) intersect 2Z^D).            (0.4)
```

Because `K_Z` is saturated, every lattice in (0.4) remains inside `K_Z`.
The union is precisely the 2-saturation of `L_prof` in `K_Z`.  If the profile
circuits span `K_Q`, this process terminates after the largest 2-primary
elementary-divisor exponent of `K_Z/L_prof`, and its terminal lattice has odd
index in `K_Z`.

In (0.3), one Bockstein step is enough.  For

```text
alpha=(0,1,2,2,2,2,2),
beta =(2,0,1,2,2,2,2),                               (0.5)
```

the two primitive circuits have the same parity, and

```text
h=(q_alpha+q_beta)/2
 =(-12,-5,3,0,800,75,8700,4600,-300,11025,
   -8063,4620,-1128,265).                             (0.6)
```

Together with three profile circuits, `h` has an odd `4 x 4` coordinate
minor.  Thus the corrected object is a **Bockstein-closed profile packet**,
not a packet consisting only of profile circuits and local adjacent
exchanges.

This repairs finite-place saturation in the example but does not yet solve
the active problem.  One still needs uniform bounds for:

```text
- rational profile spanning;
- Bockstein closure depth;
- height growth through closure;
- the same bounds after every restriction/contraction relevant to an
  all-Harder--Narasimhan quotient argument.                         (0.7)
```

```text
ADJACENT_PRIMITIVE_SUPPORT_EXCHANGE_STAIRCASE:      FALSE
FINITE_PROFILE_RATIONAL_SPAN_IN_COUNTEREXAMPLE:     PROVED
FINITE_PROFILE_MOD2_SPAN_IN_COUNTEREXAMPLE:         3_OF_4
SINGLE_ADJACENT_HALF_EXCHANGE_REPAIRS_EXAMPLE:      FALSE
BOCKSTEIN_CLOSURE_EQUALS_2SATURATION:               PROVED
ONE_STEP_GLOBAL_HALF_SUM_REPAIRS_EXAMPLE:           PROVED
REPAIRED_PACKET_ODD_COORDINATE_MINOR:               PROVED
ACTIVE_UNIFORM_2SATURATION_DEPTH:                   OPEN
HEREDITARY_ALL_HN_BOCKSTEIN_PACKET:                 OPEN
BOST_ALL_HN_PROFILE_PACKET_SUPPLIED:                FALSE
SCHANUEL_PROVED:                                    FALSE
```

## 1. Moment-normalized circuits and adjacent transport

The adjacent recurrence can be written exactly.  For a profile `rho`, set

```text
Q_rho(X)=product_j (X-j)^(rho_j),       n=|rho|,
R_rho(z)=sum_(finite poles a) Res_(X=a) e^(Xz)/Q_rho(X).   (1.1)
```

Expansion at infinity gives

```text
R_rho^(h)(0)=0 for h<n-1,
R_rho^(n-1)(0)=1.                                    (1.2)
```

Partial fractions show that `R_rho` is a rational linear combination of
`z^i e^(jz)`, `0<=i<rho_j`.  Thus it is the moment-normalized representative
of the perfect-system line.

Let `q_rho=C_rho R_rho` be its primitive integral representative, oriented
so that `C_rho>0`.  From (1.2),

```text
C_rho=q_rho^(n-1)(0) in Z_(>0).                      (1.3)
```

If `rho=sigma+e_s`, cancellation of `(X-s)` in (1.1) yields

```text
(partial_z-s)R_(sigma+e_s)=R_sigma.                  (1.4)
```

Therefore

```text
(partial_z-s)q_(sigma+e_s)=m_s(sigma) q_sigma,
m_s(sigma)=C_(sigma+e_s)/C_sigma in Z_(>0).          (1.5)
```

The quotient is an integer because the left side is integral and `q_sigma`
is primitive: a rational scalar times a primitive integer vector is integral
only when that scalar is an integer.

For two extensions of the same lower profile,

```text
m_t(partial_z-s)q_(sigma+e_s)
 =m_s(partial_z-t)q_(sigma+e_t).                     (1.6)
```

This is the exact adjacent-profile exchange relation.  Modulo two it has two
different regimes:

```text
m_s odd:  (partial_z-s) q_(sigma+e_s)=q_sigma mod 2;
m_s even: (partial_z-s) q_(sigma+e_s)=0       mod 2. (1.7)
```

Thus the parity of the normalization multiplier is compulsory state.  The
scalar confluent determinant diamond does not record all of it, because
`C_rho` is obtained only after taking the gcd of every cofactor, including
internal-deletion Schur minors.

Even in the odd regime, `(partial_z-s)` need not be invertible modulo two;
its kernel contains integration constants in the `e^(sz)` block.  Hence
(1.6) transports a parity image but does not uniquely transport the deleted-
coordinate support.  This is the formal reason a local staircase theorem
requires more than adjacent normality.

## 2. The finite counterexample

Use coefficient order

```text
(i,j)=(0,0),(1,0),(0,1),(1,1),...,(0,6),(1,6).      (2.1)
```

At (0.3), profiles have entries in `{0,1,2}` and total 11.  There are exactly
77 such profiles.

Four profile circuits, for

```text
rho^1=(0,1,2,2,2,2,2),
rho^2=(0,2,1,2,2,2,2),
rho^3=(1,0,2,2,2,2,2),
rho^4=(2,0,1,2,2,2,2),                              (2.2)
```

have a nonzero rational coordinate minor.  For coordinates `0,1,2,3`, its
determinant is

```text
1800.                                                (2.3)
```

Consequently all profile circuits span `K_Q`, whose dimension is four.

Exact enumeration of all 77 primitive circuits gives only four parity
patterns:

```text
00001000000010,
00100000001000,
10000000100000,
10001000100010.                                     (2.4)
```

The fourth is the sum of the first and third, so their span has dimension
three.  Therefore

```text
[K_Z:L_prof] is even.                                (2.5)
```

This conclusion does not depend on a choice of four profiles: every profile
circuit was included.

Profiles are called adjacent when their difference is `e_s-e_t`.  For every
adjacent pair among the 77 profiles, the checker tests both sum and
difference.  Whenever division by two is integral, the resulting parity
vector remains in the three-dimensional space (2.4).  Thus one local
adjacent half-exchange cannot repair (2.5).

The scan establishing (0.3) as the first failure uses the declared finite
domain

```text
1<=A<=4, 1<=B<=7, D<=20,
B+1<=T<D,
number of profiles >=D-T,                            (2.6)
```

ordered by `(D,A,B,T)`.  “First” refers only to this exact bounded domain;
the counterexample itself is unconditional.

## 3. One global Bockstein step repairs it

The profiles `alpha,beta` in (0.5) are not adjacent.  Their primitive
circuits have the same reduction, so (0.6) is an integral exact-kernel
vector.  Take

```text
q_(rho^1), q_(rho^2), q_(rho^3), h.                 (3.1)
```

On coefficient coordinates `(0,1,2,4)`, the packet matrix has determinant

```text
-276625,
```

which is odd.  By the odd coordinate-minor criterion, the span of (3.1) has
odd index in `K_Z`.

This proves three distinct facts:

1. the profile circuits rationally span the full kernel;
2. they fail to span its reduction modulo two;
3. a divided global syzygy among profile circuits restores the missing
   parity direction.

The third operation is a first Bockstein lift.  It cannot be represented by
choosing a better subset of the original profile circuits.

## 4. General Bockstein-closure theorem

Let `K subset Z^D` be saturated and let `L subset K` be a full-rank lattice.
Define (0.4).

**Theorem 4.1 (binary saturation closure).**

1. Every `L^(n)` is an integral lattice contained in `K`.
2. The chain is increasing and stabilizes.
3. Its stable value is

   ```text
   Sat_2(L;K)={x in K:2^a x in L for some a>=0}.     (4.1)
   ```

4. The quotient `K/Sat_2(L;K)` has odd order.
5. The least stabilization depth equals the largest exponent among the
   2-primary invariant factors of `K/L`.

**Proof.**  If `y in L^(n) intersect 2Z^D`, write `y=2x`.  Since `y in K`
and `K` is saturated, `x in K`; hence the next lattice remains integral and
inside `K`.  Repeated division gives exactly the set (4.1).  In a Smith basis
for `K/L`, a cyclic factor `2^a u`, `u` odd, loses one power of two at each
step, proving stabilization, the odd terminal quotient, and the depth
statement.  QED.

**Corollary 4.2.**  The terminal lattice admits a basis whose coefficient
matrix has an odd maximal coordinate minor.  Conversely, closure may stop as
soon as such a minor is produced.

This is the rigorous replacement for the false local support-exchange
claim.  It uses profile circuits as generators but allows divided syzygies
among an entire packet.

## 5. Height cost of a closure layer

Suppose `b_1,...,b_r` is a basis of a current lattice with
`||b_i||_infinity<=H`.  A nonzero kernel vector of their parity matrix gives
coefficients `epsilon_i in {0,1}` such that

```text
y=sum_i epsilon_i b_i in 2Z^D.                      (5.1)
```

Then

```text
x=y/2 in K,
||x||_infinity<=rH/2.                               (5.2)
```

Adjoining `x` removes at least one binary index defect.  Thus a deliberately
chosen closure layer has logarithmic height cost at most `log r+O(1)` before
rebasing.  After `delta` layers, the naive accumulated charge is

```text
O(delta log r).                                      (5.3)
```

This is promising because division by two itself is height-decreasing.  But
it is not yet an active theorem: one needs a uniform bound for

```text
delta=v_2-exponent(K_Z/L_prof),                      (5.4)
```

and a simultaneous reduced basis, not merely one new vector per layer.  A
determinant valuation bounds the sum of binary invariant exponents, whereas
(5.4) is their maximum; confusing those quantities would reintroduce the
last-minimum problem.

## 6. Corrected active target

The failed statement should be replaced by:

**PrimitiveSupportBocksteinClosure.**  At active `(A,B,T)`:

1. primitive normal-profile circuits span `K_Q`;
2. their profile lattice `L_prof` has 2-saturation depth
   `delta=N^(o(1))`, or at least `delta log D=o(N^(9/10))`;
3. every closure layer has a parity-kernel combination whose support and
   coefficient height obey (5.2);
4. the terminal odd-saturated packet has a reduced basis of logarithmic
   height `N^(9/10+o(1))`;
5. the marked class `(0,0,1)` lies in the saturated kernel parity image.

Items 1--4 would supply the corrected 2-saturated short packet.  Item 5 is
still the separate marked Bockstein gate.

Adjacent recurrences (1.5)--(1.7) remain useful for constructing relations
inside a closure layer, but the finite counterexample proves that the proof
must permit multi-edge cycles or global packet syzygies.  A single-edge
induction is too restrictive.

## 7. Effect on the Bost all-HN quotient program

The distinction between rational span and integral saturation is essential
for Bost's slope method.

In the counterexample, `L_prof tensor Q=K_Q`.  Therefore profile circuits can
detect rational directions and rational quotients.  Nevertheless
`K_Z/L_prof` has nonzero 2-primary torsion.  At the finite place 2 this is a
real degree/index contribution.  A Bost argument that substitutes
`L_prof` for the saturated same-owner lattice `K_Z` loses that contribution
and can miss the marked parity class.

Thus the counterexample does **not** disprove rational all-HN detection.  It
does disprove the inference

```text
rational profile detection of every quotient
  => saturated adelic frame for every quotient.                     (7.1)
```

The Bockstein closure repairs the whole-lattice finite-place defect.  An
all-Harder--Narasimhan argument requires more: after every saturated
restriction, contraction, or quotient used to expose an HN piece, the
induced profile packet must again have controlled 2-saturation depth and
height.  Formally the missing supplier is

```text
HereditaryBocksteinPacket:
  sup_Q delta_2(L_prof(Q) subset K(Q))*log rank K(Q)
  =o(N^(9/10)),                                      (7.2)
```

with an odd coordinate-minor certificate and the literal quotient metric on
each `Q`.

Whole-kernel saturation alone does not imply (7.2).  Binary index can
concentrate in one terminal quotient even when the total or average degree is
small.  This is the same hereditary/last-slope boundary already identified
in the Bost audit, now with an explicit finite-place profile-packet model.

Consequently:

```text
- Bockstein closure is compatible with a future Bost compiler;
- it repairs the same-object finite lattice before metrics are applied;
- it does not supply all-HN quotient bounds without hereditary control;
- Bost's inequality cannot be used to prove the missing closure-depth bound
  circularly from the average degree.                               (7.3)
```

## 8. Reproduction

Run

```powershell
python .\check_t4_primitive_support_exchange_bockstein_closure.py
```

The checker uses bounded exact integer arithmetic.  It verifies the 77
profile circuits, rational rank four, parity rank three, failure of every
single adjacent half-exchange, the explicit global half-sum, its odd packet
minor, representative adjacent transport recurrences, and the report status
contract.  No active-size matrix or unbounded search is used.
