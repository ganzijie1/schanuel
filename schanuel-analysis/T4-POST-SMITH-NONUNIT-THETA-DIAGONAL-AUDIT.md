# Post-Smith nonunit theta-diagonal audit

Date: 2026-11-27

## 1. Verdict

No currently emitted T4/Gamma-cone or simulated-multiplicity map contains a
proved nonunit theta diagonal **after the carrier and return maps are Smith
saturated**.  Every presently visible nonunit factor falls into one of three
classes:

1. it is the exact Smith index of the production, tail, moment, weighted-role,
   or Pluecker comparison map which displays it;
2. it disappears in the primitive Gamma mapping-cone replacement; or
3. it survives only before a scalar evaluation whose exterior powers of
   degree at least two are zero.

Consequently every existing candidate has zero corrected net gain, or fails
before a theta return is defined.  In particular, neither the fixed-window
Smith type `(1,2,2,2)` nor the all-window `2^(q+1)` tail torsion is a hidden
theta multiplicity.

The earliest finite falsifiable new candidate is at `q=1`.  Use the primitive
Gamma cone as the already-saturated carrier, and construct a **separate**
chain endomorphism `Theta_1` on its two distinct grade quotients together with
a rank-two same-object return.  A nonunit diagonal of `Theta_1` would then be
new because both surrounding comparison maps have unit Smith data.  The
existing `3 I_2` production restriction cannot fill this role: its threes are
the Smith factors of that restriction itself, and the declared evaluation
has rank one.

```text
EXISTING_POST_SMITH_NONUNIT_THETA_DIAGONAL: NONE
Q2_ESCAPE_1_2_2_2_IS_THETA_GAIN: FALSE
ALL_WINDOW_TAIL_2_PRIMARY_TORSION_IS_THETA_GAIN: FALSE
ACTUAL_3I_PACKET_POST_SMITH_NET_GAIN: ZERO
PRIMITIVE_GAMMA_CARRIER_SMITH_COST: ZERO
CURRENT_SCALAR_RETURN_RANK_AT_Q1: ONE
EARLIEST_FALSIFIABLE_NEW_WINDOW: q=1
EARLIEST_NEW_CANDIDATE: PRIMITIVE_GAMMA_PLUS_SEPARATE_THETA_PLUS_RANK_TWO_RETURN
GATE_I: OPEN
SCHANUEL_PROVED: FALSE
```

## 2. Accounting rule

Let a proposed packet factor, on the selected based lattices, as

```text
C --A--> V --Theta--> V' --R--> W.                    (2.1)
```

First replace `im A` and the relevant image of `R` by their saturations.  At
a prime `p`, write

```text
S_A(p) = v_p([sat(im A):im A]),
S_R(p) = v_p([sat(im R):im R]),
D(p)   = the valuation of every genuine clearing denominator,
G(p)   = v_p(det of the returned square packet).       (2.2)
```

The candidate's new valuation is bounded by

```text
G_new(p) = G(p)-S_A(p)-S_R(p)-D(p).                    (2.3)
```

This is only meaningful when the returned square packet has full rank and
when `Theta` is a separately typed map.  If the matrix called `Theta` is just
`A` or `R` renamed, its nonunit Smith factors occur on both sides of (2.3)
and cancel.  If the return has rank smaller than the prefix rank, the prefix
determinant is zero and no cumulative valuation exists.

This rule does not say that every nonunit theta endomorphism is automatically
a cost.  It says that a nonunit diagonal is new only after the *surrounding*
carrier and return comparisons have been saturated.  That separation is
exactly what is absent in all currently emitted candidates.

## 3. Candidate ledger

### 3.1 Fixed-window Spencer escape `(1,2,2,2)`

At `q=2`, the naked product endpoint has

```text
SNF_nonzero(Phi_2 D_S K)=(1,2,2,2).                   (3.1)
```

This matrix measures failure of `ker Phi_2` to be invariant.  It proves that
`T Phi_2=Phi_2 D_S` is impossible; it is not a returned theta operator.  Its
raw 2-adic determinant valuation is three, exactly the valuation of its
three nonunit Smith factors.

The minimal repaired boundary has all Smith factors one.  Its induced target
connection kills the two retained top rows, so the top theta return is zero.
Thus the obstruction has raw value three and own Smith cost three, while the
primitive repair has no nonunit theta diagonal at all.

### 3.2 Canonical tail and all-window `2^(q+1)`

The closest old labelled tail satisfies, on the checked range,

```text
SNF_nonzero([Phi_q;C_tail,q])
  =1^(5q+5) direct-sum 2^(q+1).                        (3.2)
```

Here `2^(q+1)` denotes `q+1` Smith factors equal to two.  It is precisely the
failure of the stacked tail graph to be primitive.  Saturating that graph
charges the same `q+1` units of 2-adic index.  Moreover no current actual T4
cell owns the Smith-coordinate repair.  Hence this is a carrier defect, not
a post-saturation theta diagonal.

The label-local Gamma cone replaces this graph by a width-zero coordinate
coupling with a maximal minor `(-1)^q`.  Its augmented boundary has only unit
nonzero Smith factors and cokernel `Z^2`.  This replacement removes (3.2);
it does not convert it into gain.

### 3.3 Actual growing packet `3 I_(q+1)`

The actual restriction

```text
M_q z_s=3E_s                                             (3.3)
```

has raw prefix determinant valuation `r` at `p=3`, but its own Smith list is
also `(3,...,3)` of length `r`.  After saturation the carrier is the identity,
so the corrected contribution of (3.3) alone is zero.

The declared evaluation sends it to

```text
[3,3^2,...,3^r].                                        (3.4)
```

This row has Smith content three and rank one.  For `r>=2` its top exterior
power is zero.  Therefore (3.4) cannot add the missing cumulative valuation.
Calling (3.3) itself `Theta` would count the same Smith factor once as the
operator and again as the returned gain.

### 3.4 Weyl--Spencer and weighted role comparisons

The primitive Leibniz cell has incidence `(1,-1,-1)`.  A unimodular role
change turns every filtered prefix into a coordinate inclusion.  Hence all
its diagonal Smith factors are one.  Under the evaluation-compatible map,
the complete boundary is zero by Leibniz, so the active endpoint rank is
zero.

The old weighted roles compare to the primitive roles by diagonal entries
`1,2,...,K+1`.  Those integers are the Smith data of the comparison itself;
saturating it charges their determinant valuation (or the stated cokernel
exponent `lcm(1,...,K+1)`).  They do not leave a nonunit diagonal on the
primitive quotient.

### 3.5 Moment/Vandermonde and extraction blocks

For

```text
M_H[h,j]=3^j j^h,
```

the Smith list is

```text
1, 3*1!, 3^2*2!, ..., 3^(H-1)*(H-1)!.                 (3.5)
```

The complete determinant valuation is therefore exactly the image-saturation
cost of the moment block.  The selected constant extraction returns only
`c_H=(H-1)!`; after charging that return factor it gives no new guaranteed
valuation.  The current scalar evaluation also kills every exterior return
of degree at least two.  Thus the large factorial determinant is real but is
owned by the operator lattice, not by a new theta return.

### 3.6 Post-frame `Gamma^2` Pluecker lines

The unsaturated divided-square fibres have visible image

```text
g_B Z p_B^prim.
```

Dividing by `g_B` is integral and makes the visible line primitive.  Hence
every prime divisor of `g_B` is a comparison-map saturation cost.  After
saturation the line map has unit Smith data.  The remaining factor three in
the T4-to-fibre square comes from (3.3), whose own Smith cost was already
identified.  Folding all grades into the actual T2 defect sees rank at most
two, so no rank-growing return has been constructed.

### 3.7 Hasse/theta-jet endpoint proposals

The current theta-jet report proves only a conditional rank budget.  It does
not emit an integral theta endomorphism, its primitive prefix minors, or a
same-object return.  Principal thickening adds formal layers, but the extra
layers lie in the relative conormal kernel and their higher return remains
open.  These are research directions, not existing nonunit diagonals.

## 4. Earliest falsifiable candidate

Window `q=0` has only one grade and cannot distinguish simulated
multiplicity from one scalar divisibility.  Window `q=1` is the first with
two distinct associated-graded packets.  The primitive Gamma cone already
provides the correct denominator-free carrier there.

The first useful test is therefore:

```text
CandidateThetaGamma1
  carrier:       C^Gamma(1), with unit Smith boundary;
  quotients:     Q_0 direct-sum Q_1, each primitive and rank one;
  new map:       a separately constructed chain endomorphism Theta_1;
  return:        an actual rank-two alternating/same-object map R_1;
  requirement:   R_1 Theta_1 has full rank on Q_0 direct-sum Q_1;
  arithmetic:    some p divides both diagonal Smith factors of Theta_1;
  accounting:    carrier and return Smith indices, denominators and the
                 terminal endpoint cost are charged exactly once.
```

The decisive finite calculation is the relative Smith form of `Theta_1`
between the saturated quotient bases.  A result such as

```text
SNF(Theta_1|Q_0 direct-sum Q_1)=(p,p),
SNF(carrier)=SNF(return)=(1,1),                         (4.1)
```

together with the literal rank-two common return, would be the first genuine
post-Smith candidate.  Any of the following refutes it immediately:

```text
Theta_1 has only unit Smith factors;
Theta_1 is merely the existing production map 3 I_2;
the return has rank one;
the two grades collapse to the same endpoint line;
the p factors reappear as a clearing or saturation index.
```

No current document supplies `Theta_1` or `R_1`.  Therefore (4.1) is a
precise next experiment, not a theorem and not a Schanuel proof.

## 5. Reproduction

Run:

```powershell
python computations/check_t4_post_smith_nonunit_theta_diagonal.py
```

The checker uses constant-size integer lists and valuation formulas.  It
does not construct the large totalized matrices.  It verifies the exact
cancellations above, the rank-one evaluated obstruction, the two-grade
minimality of `q=1`, and the report contract.

The excluded Masullo manuscript is not used, cited, or mined.
