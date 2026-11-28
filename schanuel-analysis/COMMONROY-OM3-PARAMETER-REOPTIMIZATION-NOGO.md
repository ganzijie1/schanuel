# Common--Roy / OM3 parameter reoptimization: exact no-go certificate

Date: 2026-11-26

## 0. Verdict

Reoptimizing all five Roy exponents does not put the actual growing
coefficient box inside the proved origin-Hermite `MatrixHermiteMZ` region.
The obstruction is uniform over the complete open Roy-admissible region; it
is not a defect of the previously selected tuple

```text
(t0,t1,s0,s1,u)=(6/5,3/5,32/25,33/50,27/20).
```

Indeed, define the four strict slacks

```text
r = s0-1,
h = u-s0,
w = 1+t0+t1-2u,
d = s0-t0-t1.                                         (0.1)
```

Roy admissibility makes `r,h,w>0`.  The proved origin-Hermite theorem at the
production degrees `a=t0,b=t1` would require `d>0`.  But identically

```text
r+2h+w+d=0.                                           (0.2)
```

Thus the combined system is strictly infeasible.  Equation (0.2) is an exact
Farkas-type positive linear combination, not a floating-point search result.
It also shows that selector, halo, or endpoint tuning cannot repair the
origin-sampling theorem: infeasibility occurs before those extra costs enter.

This note does not claim `MatrixHermiteMZ` on the oversampled matrix and does
not claim Schanuel's conjecture.

## 1. Complete exponent system used by the current route

All exponents below are positive.  Roy's criterion uses

```text
max(1,t0,2t1) < min(s0,2s1),
max(s0,s1+t1) < u < (1+t0+t1)/2.                       (1.1)
```

Writing out the maxima and minima gives the linear strict system

```text
1<s0,       t0<s0,       2t1<s0,
1<2s1,      t0<2s1,      t1<s1,
s0<u,       s1+t1<u,
2u<1+t0+t1.                                           (1.2)
```

The auxiliary-function input has the finite-parameter form

```text
log((T0+1)(T1+1))+Delta+T0 log(e r_node)+e r_node T1 <= U,
(8U)^2 <= Delta T0 T1.                                (1.3)
```

With

```text
Delta=N, r_node=1+O(N^s1), T0=N^t0, T1=N^t1, U=N^u,
```

its strict power conditions are

```text
max(1,t0,s1+t1)<u,        2u<1+t0+t1.                 (1.4)
```

They are already contained in (1.2).  Thus no omitted nonlinear
finite-parameter term opens another exponent chamber; logarithms and fixed
constants are absorbed by the strict margins.

The current proved cost ledger adds no independent restriction except the
freely chosen auxiliary cutoff `e_aux<u`:

```text
raw evaluation: max(1,e_aux,t0,2t1)<u;
Roy halo:       s0<u;
column height:  max(s0,s1+t1,t0)<u;
A=1 selector target O(B^2 log B): 2t1<u.               (1.5)
```

Every displayed inequality in (1.5), apart from `e_aux<u`, follows from
(1.2).  The current unconditional coarse `A=1` denominator estimate would
instead ask for `4t1<u`; this is not a Roy requirement, and even satisfying
it does not provide the still-open growing-`A` distributed selector.

For completeness, the full endpoint reduction introduces supplier-loss
exponents rather than further fixed linear combinations of the five Roy
parameters.  If their bounds have power form, the acceptance conditions are

```text
kappa_H<u       (translated MatrixHermiteMZ loss),
rho_Q<u         (relation-basis lower singular loss),
sigma_sel<u     (growing-A selector height),
chi_change<u    (augmented endpoint change),
tau_T2<u        (weighted terminal/transversality loss).                 (1.6)
```

More invariantly, the last three are required to be `o(N^u)`.  None is
currently a proved all-window supplier on the actual common object.  They
are theorem outputs, not free parameters, so assigning them favorable
numbers would be circular.  The proved origin theorem supplies
`kappa_H=max(t0+t1,2t1)` only under the incompatible capacity condition
analyzed below.

The row and column counts satisfy

```text
columns: N^(t0+t1+o(1)),
rows:    N^(s0+s1+o(1)),
s0+s1>t0+t1,                                          (1.7)
```

where the last inequality follows from `s0>t0` and `s1>t1`.  Hence total
row count is not the obstruction.

## 2. The proved OM3 region and its collision with Roy

`OM3-MATRIX-HERMITE-MZ-SUBRAYLEIGH-REGION.md` proves

```text
sigma_min(H) >= exp(-N^(max(a+b,2b)+o(1)))             (2.1)
```

provided

```text
a+b<s0,       2b<u.                                   (2.2)
```

At production scale `a=t0,b=t1`, the second condition is automatic from
Roy.  The first becomes `d=s0-t0-t1>0`, which contradicts (0.2).

Equivalently, Roy alone forces

```text
s0<u<(1+t0+t1)/2<t0+t1.                               (2.3)
```

The final comparison follows because `1<s0<u` and the upper entropy bound
imply `t0+t1>1`.  Therefore every Roy tuple has a positive one-node capacity
defect

```text
g=t0+t1-s0>0.                                         (2.4)
```

The same argument also gives `t0+t1>u`.  Consequently every construction
which pays one independent factor per coefficient cell, with logarithmic
cost exponent `t0+t1` (or larger), is uniformly supercritical.  This recovers
the stable-frame/iterated-selector no-bypass result without imposing the old
numerical tuple.

For the old tuple, `g=13/25`.  No choice of its five exponents can change
the sign of `g`.

## 3. Exact optimization result

Although `g` is always positive, it has no positive uniform lower bound.
For any rational

```text
0<epsilon<8/29,
```

take

```text
t0=1,
t1=epsilon,
s0=1+epsilon/4,
s1=1/2+epsilon/8,
u =1+3epsilon/8,
e_aux=1+epsilon/8.                                    (3.1)
```

Then

```text
max(1,t0,2t1)=1 < 1+epsilon/4=min(s0,2s1),
max(s0,s1+t1)=s0 < u < (1+t0+t1)/2,
e_aux<u,
4t1<u,                                                (3.2)
```

and all raw evaluation, halo, endpoint-column, desired selector, and even
the coarse `A=1` selector exponent comparisons are subcritical.  However

```text
g=t0+t1-s0=3epsilon/4>0.                              (3.3)
```

Thus

```text
inf_(Roy-admissible tuples) (t0+t1-s0)=0,              (3.4)
```

but the infimum is not attained.  There is no best reoptimized tuple in the
open region.

A concrete non-old tuple is obtained from `epsilon=1/10`:

```text
(t0,t1,s0,s1,u,e_aux)
  =(1,1/10,41/40,41/80,83/80,81/80).                  (3.5)
```

Its three Roy margins are `1/40,1/80,1/80`, its total row surplus is
`7/16`, and its origin capacity defect is only `3/40`.  It still does not
satisfy the proved OM3 origin condition.

## 4. Minimum improvement required

Suppose an improved one-packet theorem replaces `t0+t1<s0` by

```text
t0+t1<s0+delta.                                       (4.1)
```

Putting `d_delta=s0+delta-t0-t1`, the exact identity becomes

```text
r+2h+w+d_delta=delta.                                 (4.2)
```

For a fixed Roy tuple, (4.1) therefore requires exactly

```text
delta>t0+t1-s0.                                       (4.3)
```

The old tuple needs `delta>13/25`; the concrete tuple (3.5) needs only
`delta>3/40`.  Globally the required gain has infimum zero, but it can never
be zero while all inequalities remain strict.  Parameter tuning can make the
missing exponent arbitrarily small only by simultaneously shrinking the Roy
margins.

The structurally natural target is not an additive `delta` at one node.  It
is a lower frame bound for the full translated rectangle under the already
proved dimensional condition

```text
t0+t1<s0+s1.                                          (4.4)
```

That condition holds for every Roy tuple.  What is missing is quantitative
conditioning of the oversampled or relation-quotient matrix with singular
loss exponent `<u`.  In particular, any successful replacement must exploit
the translated-node axis; improving the coefficient estimate of the same
origin Hermite square cannot change (0.2).

Alternatively, keeping the origin theorem would require changing at least
one of the three load-bearing Roy inequalities

```text
1<s0,       s0<u,       2u<1+t0+t1,                   (4.5)
```

which respectively own jet capacity, analytic halo/column smallness, and
auxiliary-polynomial entropy.  No current theorem permits such a change.

## 5. Rejected theorem substitutions

The one-point Roy 2013 and Ghidelli small-value theorems do not create a
hidden feasible chamber.  After normalizing degree by
`D=N^max(t0,t1)`, both require a height exponent larger than the normalized
jet exponent.  In the present notation this includes `s0<1`, whereas Roy
admissibility gives `s0>1`.  They also output algebraicity or eventual exact
vanishing, not the common based endpoint, Gram, and evaluation bridge needed
by `CommonRoyCertificate`.

Consequently the parameter conclusion is:

```text
ROY_EXPONENT_REGION                         = NONEMPTY
RAW_SELECTOR_HALO_ENDPOINT_COSTS           = COMPATIBLE
PROVED_ORIGIN_HERMITE_OM3_AT_PRODUCTION    = INFEASIBLE FOR EVERY ROY TUPLE
FARKAS_CERTIFICATE                         = (0.2)
MINIMUM_UNIFORM_CAPACITY_GAIN              = 0 INFIMUM, NOT ATTAINED
FULL_TRANSLATED_OR_QUOTIENT_FRAME          = OPEN
GROWING_A_DISTRIBUTED_SELECTOR             = OPEN
COMMONROY_GATE_I                           = OPEN
SCHANUEL                                   = NOT CLAIMED
```

## 6. Reproduction

Run

```powershell
python computations/check_commonroy_om3_parameter_reoptimization.py
```

The checker uses only Python's exact `Fraction` arithmetic.  It verifies the
affine Farkas identity coefficient by coefficient, the old and new rational
tuples, the complete decomposed Roy inequalities, all displayed cost
implications, the near-boundary family, and the report status anchors.  It
does not allocate growing matrices or run a numerical optimizer.
