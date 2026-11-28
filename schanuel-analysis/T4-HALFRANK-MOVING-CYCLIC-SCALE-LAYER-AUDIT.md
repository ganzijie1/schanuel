# T4 half-rank moving-cyclic scale-layer audit

## 0. Status

This note refines the open half-rank layer-exchange step from
`T4-DELTA-ANTIDIFFERENCE-BOUNDARY-SMITH-STATE-AUDIT.md`.

The useful outcome is a separation of three statements which must not be
identified:

1. the Smith layers of a finite lattice quotient;
2. the binary layers of the vertical cyclic quotient
   `R_B(T-1)/R_B(T)`;
3. a scale decomposition of the *signed* quantity `gain-baseline`.

The first two have exact formulas.  The most direct formula for the third is
false as a once-positive-per-scale path statement, even in the half-rank
range.  The failure is a filtered-extension carry, not a failure of the
observed logarithmic bound.

## 1. Smith layers modulo `p^s`

Let `U=Z_p^r`, let `R subset U` have finite index, and write

```text
U/R = direct_sum_i Z/p^(a_i)Z.                         (1.1)
```

For `s>=1` define

```text
lambda_s(R)
 = dim_Fp ((R+p^(s-1)U)/(R+p^s U))
 = dim_Fp (p^(s-1)(U/R)/p^s(U/R)).                    (1.2)
```

Then

```text
lambda_s(R)=#{i:a_i>=s},
length_Zp(U/R)=sum_(s>=1) lambda_s(R).                 (1.3)
```

For the relation lattice of the preceding audit, put

```text
V_B(T)=R_B(T-1)/R_B(T).
```

The one-new-coefficient map proves that this quotient is cyclic of length
`epsilon_B(T)`.  Hence its complete scale profile is the binary indicator

```text
v_s(B,T)
 = dim_Fp(p^(s-1)V_B(T)/p^s V_B(T))
 = 1_{s<=epsilon_B(T)}.                               (1.4)
```

In particular,

```text
epsilon_(B+1)(T)-epsilon_B(T)
 = sum_(s>=1)(v_s(B+1,T)-v_s(B,T)).                   (1.5)
```

This is a valid layer formula for the mixed vertical-edge defect.

## 2. Exact signed formula for `gain-baseline`

Write

```text
g_B(T)=alpha_B(T)-alpha_(B+1)(T),
b_B(T)=v_p((floor(T/B))!/(floor(T/(B+1)))!),
eta_B(T)=g_B(T)-b_B(T).                               (2.1)
```

The adjacent recurrence gives

```text
eta_B(T)=eta_(B-1)(T-1)+kappa_B(T),                   (2.2)
kappa_B(T)=epsilon_(B+1)(T)-epsilon_B(T)
             +b_(B-1)(T-1)-b_B(T).                   (2.3)
```

Legendre's formula supplies an exact scale expansion.  Define

```text
F_s(B,T)=floor(floor(T/B)/p^s)
          -floor(floor(T/(B+1))/p^s).                 (2.4)
```

Then

```text
b_B(T)=sum_(s>=1) F_s(B,T),                           (2.5)
kappa_B(T)=sum_(s>=1) kappa_(B,T;s),                  (2.6)
kappa_(B,T;s)
 =v_s(B+1,T)-v_s(B,T)
   +F_s(B-1,T-1)-F_s(B,T).                            (2.7)
```

Thus the requested indicator formula exists, but only the vertical part is
binary.  A factorial layer `F_s` is a multiplicity, and can exceed one.
Indeed, if `r=floor(T/B)` and `u=floor(T/(B+1))`, then

```text
F_s(B,T)=#{n:u<n<=r and p^s divides n}.                (2.7a)
```

This is the `p`-ordering interpretation.  In the Newton basis for
integer-valued polynomials on consecutive integers, the `n`-th denominator
is `n!`; passing from the block ending at `u` to the block ending at `r`
adds every `p^s`-divisible Newton pivot in `(u,r]`.  Several such pivots can
occur at the same scale.  Consequently no change of notation can turn the
factorial contribution in (2.7) into one binary event without adding an
extra state that records those pivots and their cancellations.

There is also a pointwise formula

```text
eta_B(T)=sum_(s>=1)(1_{s<=g_B(T)}-F_s(B,T)),          (2.8)
```

because the moving endpoint quotient is cyclic of length `g_B(T)`.  Formula
(2.8) is exact but does not prove the logarithmic estimate: one must still
exclude uncancelled endpoint layers above the allowed `p`-power range.

## 3. Half-rank counterpatterns to the naive path theorem

The literal assertion

```text
for fixed T-B and fixed s, kappa_(B,T;s)>0
at most once in the half-rank range                         (3.1)
```

is false.

First, a single local square can contribute multiplicity two.  At

```text
(q,p,B,T,s)=(8,2,2,7,1),
q=2 ceil(T/B),
epsilon_B(T)=epsilon_(B+1)(T)=0,
kappa_(B,T;1)=2.                                      (3.2)
```

The two units come from the Legendre layer
`F_1(1,6)-F_1(2,7)=2`.

Second, the same scale can become positive twice on one half-rank diagonal.
For

```text
(q,p,T-B,s)=(10,2,16,1),                              (3.3)
```

the consecutive values at `B=4,5,6` are

```text
kappa_(4,20;1)=+1,
kappa_(5,21;1)=-1,
kappa_(6,22;1)=+1.                                    (3.4)
```

All three points satisfy `q>=2 ceil(T/B)`.  The second positive event merely
replaces a token cancelled at the intervening step.  Therefore counting
positive local events discards essential cancellation.

## 4. The missing state is a filtered carry

The integer identity (2.2) does not canonically lift to an identity at every
Smith layer.  In a non-split extension, two `Z/p` layers may combine into a
`Z/p^2` layer.  Equivalently, taking `p^(s-1)G/p^sG` is not exact on arbitrary
short exact sequences.

Define the pointwise endpoint-minus-factorial layer

```text
h_s(B,T)=1_{s<=g_B(T)}-F_s(B,T).                      (4.1)
```

Although `sum_s h_s=eta`, in general

```text
h_s(B,T)-h_s(B-1,T-1) != kappa_(B,T;s).               (4.2)
```

The discrepancy has total sum zero over `s`; it is precisely a carry between
adjacent Bockstein/Smith layers.  Consequently the next viable theorem cannot
be raw once-positivity.  It must control the *outstanding signed prefix* after
carry, or construct a filtered exact sequence whose connecting maps account
for that carry.

At the level of numerical lengths the carry is already explicit.  Put

```text
g=g_B(T),                  g0=g_(B-1)(T-1),
e=epsilon_(B+1)(T),        e0=epsilon_B(T),
tau_s=min(s,g0)+min(s,e)-min(s,g)-min(s,e0),          (4.3)
tau_0=0.
```

The length recurrence `g-g0=e-e0` implies that `tau_s` has finite support,
and direct subtraction gives

```text
h_s(B,T)-h_s(B-1,T-1)
 = kappa_(B,T;s)+tau_(s-1)-tau_s.                     (4.4)
```

Thus existence of integer carry variables is not open.  What remains open is
to realize (4.3) functorially as the rank of connecting maps in the filtered
nested relation-lattice square, and then exploit that realization to control
the positive outstanding mass.  Formula (4.3) alone is a rearrangement of
four cyclic lengths and supplies no sign or support bound strong enough for
the logarithmic estimate.

A suitable proof target is:

```text
HALFRANK FILTERED-CARRY TARGET.
Realize the explicit tau_s in (4.3) by the Bockstein connecting maps of the
actual nested relation-lattice square, and show that the positive outstanding
mass after cancellation is supported on at most one state for every p-power
p^s<=T.                                                (4.5)
```

The telescoping in `s` recovers (2.2).  Unlike (3.1), (4.3)-(4.5) allows the
observed `+1,-1,+1` replacement and the multiplicity-two factorial event.
The remaining mathematical work is categorical control of `tau_s`, not its
numerical existence.

```text
MOD_P_POWER_SMITH_LAYER_FORMULA:              PROVED
VERTICAL_CYCLIC_LAYER_INDICATOR:               PROVED
GAIN_MINUS_BASELINE_SCALE_SUM:                 PROVED
NAIVE_SIGNED_ONCE_POSITIVE_PER_SCALE=FALSE
NUMERICAL_FILTERED_CARRY_FORMULA:              PROVED
FILTERED_BOCKSTEIN_CATEGORICAL_CONTROL=OPEN
SCHANUEL_PROVED=FALSE
```

## 5. Finite evidence and limits

The checker scans all half-rank local squares with

```text
3<=q<=12, 2<=B<=10, p<=B, 2<=T<=B floor(q/2).         (5.1)
```

There are 6205 primewise squares.  In this range, the purely vertical positive
interval

```text
epsilon_B(T)<s<=epsilon_(B+1)(T)                      (5.2)
```

does not repeat for fixed `(q,p,T-B,s)`.  A separate expanded search through
`13<=q<=16`, `B<=12` also found no repetition in 8252 further squares.  This
is evidence for a vertical once-paid lemma, not a proof.

By contrast, the signed Legendre decomposition (2.7) has both multiplicity
greater than one and repeated positive events in (5.1), as (3.2)-(3.4) show.
No finite scan is promoted to the open filtered-carry theorem.

## 6. Reproduction

Run:

```powershell
python computations/check_t4_halfrank_moving_cyclic_scale_layer.py
```

The checker verifies (1.2)-(1.5), (2.2)-(2.8), the two exact half-rank
counterpatterns, and the 6205-square vertical-layer scan.
