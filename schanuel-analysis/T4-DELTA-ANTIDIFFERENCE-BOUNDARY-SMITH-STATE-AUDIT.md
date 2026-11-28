# T4 delta-antidifference boundary Smith state

Date: 2026-11-27

## 0. Verdict

Let `P_B^q(T)` be the `Z_p`-lattice of polynomials of degree at most `T`
whose Hasse jets of orders below `q` are integral at `0,...,B-1`.  Forward
difference gives an exact boundary reduction

```text
Delta : P_B^q(T)/Z_p -> P_(B-1)^q(T-1).             (0.1)
```

For `g` in the target, let `Sigma g` be the unique polynomial satisfying

```text
Delta(Sigma g)=g,                 (Sigma g)(0)=0.   (0.2)
```

Then the complete obstruction to lifting `g` through (0.1) is the finite
left-boundary state

```text
beta_(q,T)(g)=((Sigma g)^[i](0) mod Z_p)_(1<=i<q)
              in (Q_p/Z_p)^(q-1).                  (0.3)
```

In particular,

```text
P_(B-1)^q(T-1) / Delta(P_B^q(T))
  is isomorphic to im(beta_(q,T)),                  (0.4)
```

so one node/degree reduction leaves at most `q-1` boundary coordinates,
independently of `B` and `T`.  This is the correct remnant of complete
Pascal-window elimination: the value coordinate is absorbed by the additive
constant, but the other `q-1` Hasse coordinates do not disappear merely
because the Pascal coefficient window is unimodular.

If `alpha_B(T)` is the last-coordinate residual depth, put

```text
epsilon_B(T)=v_p(T)+alpha_(B-1)(T-1)-alpha_B(T).    (0.5)
```

Then `epsilon_B(T)>=0`; it is exactly the length of the cyclic leading-
coefficient image of the boundary module (0.4).  The endpoint gain obeys

```text
g_B(T):=alpha_B(T)-alpha_(B+1)(T)
       =g_(B-1)(T-1)+epsilon_(B+1)(T)-epsilon_B(T). (0.6)
```

Thus all factors `T,T-1,...` in repeated difference reduction cancel from
the adjacent gain.  What remains is a difference of boundary-state defects,
not a product of independent factor costs.  Formula (0.6) is the precise
once-paid recurrence sought after the full-window cancellation.

For fixed nonnegative tail offset

```text
s=T-(B+q-1)>=0,                                     (0.7)
```

the pair `(B,T)` can be reduced until

```text
B0=floor(s/(q-1))+2,   T0=B0+q-1+s.                (0.8)
```

At this first full-row-rank state the rational Pade kernel has the minimal
dimension

```text
d0=B0*q-T0=q-1-(s mod (q-1)),       1<=d0<=q-1.    (0.9)
```

The terminal Smith state is therefore a one-row functional on a saturated
kernel of only `d0` columns.  The unsolved part is to prove that the
successive differences of the cyclic images in (0.6), after the known
factorial baseline, are jointly killed by one `lcm(1,...,T)`.  The present
reduction prevents repeated charging, but does not prove this joint killing.

Kawashima's 2025 explicit Pade construction is genuinely on the same
log-power family when `m=1, omega_1=0`: Proposition 3.8 transports perfect
exponential Pade systems to polynomial multiples of
`1,log(1+z),...,log^(q-1)(1+z)`, and Corollary 3.9 supplies explicit normal
systems.  It does not close (0.6).  In this specialization Lemma 4.2 clears
each displayed approximant by

```text
(q-1)! (n+2)!^q d_(n+1)^q,                         (0.10)
```

not by one copy of `d_(n+1)`.  Moreover the explicit uniform system with
polynomial degree `n=B-1` has vanishing order `qB-1`, the maximal Pade
regime, whereas the active T4 range is `q>=2 ceil(T/B)`.  The unrestricted
single-log claim is in fact false in that maximal regime:

```text
(q,B,T,p)=(2,10,19,3),
alpha_10(19)=10, alpha_11(19)=6,
gain=4>ceil(log_3 19)=3, baseline=0.                (0.11)
```

Here `4=2 v_3(d_10)`, exactly matching the two lcm copies allowed by
Kawashima's specialized denominator.  This does not refute the required T4
claim because `(0.11)` violates the half-rank hypothesis.  It does prove
that neither perfectness nor Lemma 4.2 can be promoted to a one-lcm boundary
Smith theorem without using that hypothesis and the saturated recurrence
(0.6).

There is a further exact compression in the active half-rank range

```text
q>=2 ceil(T/B), equivalently T<=B floor(q/2).       (0.12)
```

Write `T+1=qd+k`, `0<=k<q`.  The balanced Pade columns consisting of all
orders `0,...,q-1` at exponent nodes `0,...,d-1`, followed by orders
`0,...,k-1` at node `d`, form a square integral anchor `A_(q,T)`.  Half rank
implies `d<B`, so this same anchor is contained in both endpoint systems.
Its determinant is

```text
det A_(q,T)
 = +/- (product_(b=1)^(d-1) b!)^(q^2) (d!)^(qk).   (0.13)
```

Relative to this common anchor, the boundary Smith problem is the integral
saturation of one explicit Schur kernel.  After taking the delta boundary
quotient, its dual has the minimal presentation

```text
C_B(T)^vee = Z^(q-1) / R_B(T),
R_B(T)=pi(ker_Z H_B(T+1)).                          (0.14)
```

Here `pi` sums relation coefficients over all nodes at each fixed positive
Hasse order.  Adding a node appends columns to the Schur kernel and gives
`R_B(T) subset R_(B+1)(T)`, so the transition is the identity on
`Z^(q-1)` modulo two nested relation lattices.

The full state is still too coarse arithmetically.  In the valid half-rank
instance `(q,B,T,p)=(17,7,51,2)`, the exponent of `C_B(T)` is `2^7`, larger
than `2^ceil(log_2 51)=2^6`, while the actual endpoint cyclic gain is only
one.  Thus a proof must retain the moving cyclic leading-coefficient
functional on (0.14); bounding the whole boundary state by one lcm is false
even under half rank.

```text
DELTA_NODE_WINDOW_MAP:                              PROVED
ANTIDIFFERENCE_BOUNDARY_STATE_DIMENSION:             q-1
BOUNDARY_QUOTIENT_AS_BETA_IMAGE:                     PROVED
LAST_COORDINATE_DEFECT_RECURRENCE:                   PROVED
ADJACENT_GAIN_ONCE_PAID_RECURRENCE:                  PROVED
BOUNDARY_STATE_VERTICAL_EDGE_IS_CYCLIC:              PROVED
GAIN_AS_RELATION_LATTICE_SQUARE_DEFECT:              PROVED
FIXED_TAIL_MINIMAL_KERNEL_DIMENSION:                 PROVED
BALANCED_PADE_COMMON_ANCHOR:                         PROVED
DELTA_BOUNDARY_DUAL_RELATION_RANK:                   q-1
FULL_BOUNDARY_ONE_LCM_UNDER_HALFRANK:                FALSE
HALFRANK_6363_INSTANCE_SCAN:                         PASS_EVIDENCE_ONLY
UNRESTRICTED_SINGLE_LCM_BOUND:                       FALSE
KAWASHIMA_PADE_SAME_LOG_FAMILY:                      PROVED_IN_SOURCE
KAWASHIMA_SPECIALIZED_LCM_POWER:                     q
KAWASHIMA_DIRECT_ONE_LCM_SMITH_BRIDGE:               NOT_SUPPLIED
HALFRANK_SATURATED_LAYER_EXCHANGE_LOG_BOUND:         OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Exact `q-1`-coordinate boundary state

Hasse differentiation commutes with translation and difference, hence

```text
(Delta f)^[i](a)=f^[i](a+1)-f^[i](a).              (1.1)
```

If `g in P_(B-1)^q(T-1)` and `f=Sigma g`, then for every `a<B-1`,

```text
f^[i](a+1)=f^[i](0)+sum_(u=0)^a g^[i](u).          (1.2)
```

All terms in the sum are integral.  Therefore all jets of `f` on the old
window are integral if and only if its jets at zero are integral.  The order
zero jet is already zero by (0.2), leaving precisely (0.3).  Constants in
`P_B^q(T)` are exactly the integral kernel of `Delta`, proving (0.4).

There is a completely explicit finite matrix for `beta`.  In monomial
coordinates, write

```text
g=sum_(r<T)c_r X^r,       Sigma g=sum_(k=1)^T a_k X^k.
```

The difference matrix is

```text
U_T[r,k]=binom(k,r),       0<=r<T, 1<=k<=T, r<k,   (1.3)
```

and zero otherwise.  It is triangular over `Q` with diagonal
`1,2,...,T`; hence `a=U_T^(-1)c`.  The universal boundary matrix is simply
the first `q-1` rows of `U_T^(-1)`.  This is an explicit finite state, not an
existence argument involving an infinite high-log tail.

## 2. Smith recurrence and cancellation of repeated factors

Let `J_B(T)` be the ideal of leading coefficients of `P_B^q(T)`.  By the
last-coordinate duality,

```text
J_B(T)=p^(-alpha_B(T)) Z_p.                         (2.1)
```

Since the leading coefficient of `Delta f` is `T` times that of `f`,

```text
T J_B(T) subset J_(B-1)(T-1).                      (2.2)
```

The quotient is the leading-coefficient image of (0.4), so its length is
`epsilon_B(T)` from (0.5).  Solving (0.5) for `alpha_B(T)` and subtracting
the corresponding formula for `B+1` proves (0.6).  In particular, the
`v_p(T)` term cancels exactly before any iteration.  Charging it once per
factor or once per node would double-count a term absent from the actual
adjacent recurrence.

For (0.9), the old Hasse matrix has `Bq` columns and the prefix through
degree `T-1` has `T` independent rows.  Its rational kernel dimension is

```text
d(B,T)=Bq-T=(B-1)(q-1)-s.                          (2.3)
```

Full row rank requires `d>=1`.  The least integer `B` satisfying this is
(0.8), and substitution gives (0.9).

## 3. Why a complete Pascal window is not a zero boundary

The matrices

```text
(binom(lq+a,i))_(0<=a,i<q)
```

are unimodular, but every such high-log window is coupled to the same `q`
low-log columns.  They are not independent pivot blocks in the old shift
lattice.  Equation (0.4) identifies what remains after the legal coupled
elimination: `q-1` antidifference boundary jets.  Thus complete-window
unimodularity removes bulk coordinates but does not imply a zero Smith
state.

Outside half rank this distinction is visible even when the high tail is an
integer number of complete windows.  For example

```text
(q,B,T,p)=(5,12,30,3)
```

has tail length `T-(B+q-1)+1=15=3q`, but exact DVR saturation gives
`alpha_12(30)=9`, `alpha_13(30)=8`, hence gain one while its factorial
baseline is zero.  This example also lies outside the required half-rank
range and is used only to invalidate the stronger zero-boundary inference.

## 4. Kawashima interface audit

For `m=1` the separation condition between distinct `omega_i` is vacuous.
Taking `omega_1=0` in Proposition 3.8 gives the exact function system used
here, up to the harmless divided-power column scaling by `i!`.  Corollary
3.9 constructs explicit Pade vectors and Proposition 3.8 proves rational
normality.

Neither statement computes the integral saturated kernel in (0.4).  After
specializing Lemma 4.2 to `m=1`, all cross-omega products disappear, but the
displayed denominator still contains `d_(n+1)^q`, as well as the large
factorial part in (0.10).  Rational normality guarantees nonzero boundary
determinants; it does not assign their Smith factors or show that the `q`
lcm copies collapse to one after the T4 factorial baseline.

The exact example (0.11) is the uniform Pade index with `n=9`: two
polynomials of degree at most nine and vanishing order nineteen.  Since
`v_3(d_10)=2`, Lemma 4.2 permits depth four, and the adjacent Smith gain is
indeed four.  Consequently any successful use of the Pade matrix in the
active half-rank range must add a new theorem showing that the saturated
boundary images in (0.6) share one common lcm owner.  That theorem is not in
Proposition 3.8, Corollary 3.9, or Lemma 4.2.

## 5. Balanced Pade anchor and minimal relation lattice

Put `E_(a,i)=(1+z)^a log(1+z)^i/i!`.  In divided-log coordinates,

```text
[gamma_n] E_(a,i)=binom(n,i)a^(n-i).                (5.1)
```

Initial Hasse orders of multiplicities `r_a` at distinct nodes have the
Hasse-normalized confluent Vandermonde determinant

```text
product_(a<b)(b-a)^(r_a r_b).                       (5.2)
```

Taking `r_0=...=r_(d-1)=q` and `r_d=k` proves (0.13).  Condition (0.12)
gives `d=floor((T+1)/q)<B`, so every anchor column belongs to the old lattice
after the integral finite-difference change between `(1+z)^a` and `z^m`.

Let `F_B=Z^(Bq)` freely generate the functionals
`lambda_(a,i):f -> f^[i](a)`, and let `H_B:F_B -> Z^(T+1)` send them to
their monomial coefficient rows.  Dualizing (0.4) gives the presentation

```text
F_B /
 (ker_Z H_B
  + <lambda_(0,0)>
  + <lambda_(a+1,i)-lambda_(a,i)>_(a<B-1,i<q)).     (5.3)
```

The difference relations identify all node copies of each order and the
constant kills order zero.  Collapsing them proves (0.14).  Ordering the
Hasse columns as `[A|C_B]`, the rational kernel is the Schur graph

```text
[-A^(-1) C_B ; I].                                  (5.4)
```

Intersect (5.4) with the integral column lattice and apply `pi` to obtain
`R_B(T)`.  Since `A` is common to adjacent endpoints and only endpoint
columns are appended to `C_B`, this is an explicit finite transition with
no repeated factor charge.

There is an equivalent log-Toeplitz formula requiring no large kernel basis.
Put

```text
U_q=sum_(0<=i<q) Z_p gamma_i,
M_(B-1)=sum_(0<=m<B-1) z^m U_q   mod z^(T+1).
```

Writing each relation coefficient polynomial as
`P_i(1+z)=pi_i+z Q_i(z)` gives

```text
R_B(T)=U_q intersect z M_(B-1).                    (5.5)
```

The constant coordinate of this intersection is automatically zero, so it
is a lattice in `Z_p^(q-1)`.  Since `M_(B-1) subset M_B`, the transition

```text
R_B(T) subset R_(B+1)(T)                            (5.6)
```

is literal inclusion.  Complete Pascal windows may compute this
intersection, but (5.5) prevents them from being charged as independent
denominator-clearing blocks.

Let

```text
c_B(T)=length_Zp(U_q/R_B(T)).                        (5.7)
```

The determinant of `Delta` on polynomials with zero constant term is `T!`.
Dualizing the boundary complex therefore gives

```text
c_B(T)=v_p(T!)+D_(B-1)(T)-D_B(T+1),                 (5.8)
epsilon_B(T)=c_B(T)-c_B(T-1).                       (5.9)
```

Since increasing the cutoff imposes one coefficient condition,
`R_B(T) subset R_B(T-1)` and

```text
R_B(T-1)/R_B(T) is cyclic of length epsilon_B(T).   (5.10)
```

Consequently (0.6) is the mixed vertical-edge defect in the literal nested
lattice square

```text
R_B(T)       subset R_(B+1)(T)
  |                    |
  v                    v
R_B(T-1)     subset R_(B+1)(T-1).                   (5.11)
```

This is the strict finite-state invariant needed for a scale proof.  After
removing the factorial edge, the open assertion is that the positive mixed
defect of (5.11) occurs at most once for each scale `p^e<=T`.  It is stronger
than controlling rational rank and weaker than falsely requiring the whole
state `U_q/R_B(T)` to be killed by one lcm.

An exact half-rank scan over

```text
2<=q<=12, 2<=B<=10, p<=B, 2<=T<=B floor(q/2)       (5.12)
```

checks 6363 primewise instances.  The smallest target margin is one.  Its
nontrivial extremal record is

```text
(q,B,T,p)=(12,10,55,3),
alpha_B=12, alpha_(B+1)=9, gain=3,
baseline=0, floor(log_3 55)=3, ceil(log_3 55)=4.    (5.13)
```

This suggests a floor-log strengthening, but is finite evidence only.  The
checker verifies the floor-log strengthening on every instance in (5.12),
with equality in (5.13).  The
remaining theorem is now sharply localized: the moving cyclic functional on
the nested relation lattices in (0.14), after the factorial level, must cross
at most one new layer per `p`-power scale.

## 6. Reproduction

Run:

```powershell
python computations/check_t4_delta_antidifference_boundary_smith_state.py
```

The checker verifies the difference and antidifference matrices, the exact
boundary propagation identity, the defect and adjacent-gain recurrences,
the fixed-tail dimension formula, both exact out-of-range counterexamples,
and the specialized denominator arithmetic.  Finite checks are not promoted
to the open half-rank theorem.
