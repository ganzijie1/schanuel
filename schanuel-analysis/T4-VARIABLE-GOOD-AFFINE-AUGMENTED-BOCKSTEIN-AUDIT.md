# Variable good affine families and the augmented Bockstein

Date: 2026-11-28

## 0. Verdict

The fixed Hurwitz residue is not the correct final finite-place search
space.  There is a large explicit affine family of distinct good marked
residues satisfying every longitudinal and transverse equation modulo 16.

Let

```text
H_s(W)=(W^(8s)-1)^2,
G_s=P_dag H_s,
K_(q,s)=Z^q(G_s-G_1),   s>=2, q>=0.                 (0.1)
```

Inside the bidegree box `(A,B)`, take

```text
0<=q<=A-3,
2<=s<=floor((B-2)/16).                              (0.2)
```

Then

```text
mathcal G_(A,B)=G_1+
 span_(Z/16){K_(q,s)}                               (0.3)
```

is contained in `G_16^mark` and in the modular kernel of the complete
augmented observation matrix

```text
C_(T,R)=[J_<T;ell_<R]                               (0.4)
```

for every `T,R`.  The parameter rank is `Theta(AB)=N^(9/5+o(1))`, so it is
large enough to address the `R=N^(6/5+o(1))/log N` HN core.  The earlier
one-mask parameter count `Theta(B)` was not the full family.

Exact incidence is now one finite algebra problem.  On the modular kernel
define

```text
beta_C(g)=[C g/16] in coker(C)[16].                 (0.5)
```

Then (0.3) contains the reduction of an exact element of `L_R=ker_Z C` if
and only if

```text
-beta_C(G_1) belongs to
 span{beta_C(K_(q,s))}.                             (0.6)
```

Small fixed certificates show that the variable family can repair a failed
fixed cylinder.  No uniform active proof of (0.6) is currently known.
This finite-place problem remains strictly separate from Roy-small hitting.

```text
VARIABLE_GOOD_AFFINE_FAMILY:                     PROVED
ALL_LONGITUDINAL_AND_TRANSVERSE_ROWS_MOD16:      PROVED
FIXED_LOW_MARK_CERTIFICATE_PRESERVED:            PROVED
AFFINE_BOCKSTEIN_NECESSARY_SUFFICIENT_CRITERION: PROVED
FULL_FRONTIER_PARAMETER_RANK_COVERS_HN_CORE:     TRUE
VARIABLE_FAMILY_REPAIRS_FIXED_FINITE_FAILURE:    PROVED_IN_FIXED_MODELS
AFFINE_BOCKSTEIN_CANCELLATION_UNIFORM_ACTIVE:    OPEN
BOUNDED_MASK_FAMILY_UNIFORM_SUFFICIENCY:         FALSE
ROY_SMALL_HITTING_SOLVED:                        FALSE
SCHANUEL_PROVED:                                 FALSE
```

## 1. Why every direction is modularly null

For `h>=1`, the exponential moment of `H_s` is

```text
(16s)^h-2(8s)^h,                                  (1.1)
```

which is divisible by 16; the zeroth moment is `1-2+1=0`.  Hence every jet
of `H_s(e^z)` is zero modulo 16.  Multiplication by any polynomial in `z`
preserves this statement by Leibniz.

The transverse functional is

```text
ell_a(P)=(D^a E P)(0,1),  E=W partial_W.
```

Applying `E` only shifts the moment index: the moments of `EH_s` are those
of `H_s` with one additional factor of the frequency.  Thus all transverse
jets of `P_dag H_s`, their differences, and their `Z^q` multiples also
vanish modulo 16.  Therefore

```text
C_(T,R)G_1=0 mod 16,
C_(T,R)K_(q,s)=0 mod 16                            (1.2)
```

for arbitrary `T,R`, including the full active transverse frontier.

## 2. Why the whole affine family remains good

At the shifted node,

```text
H_s(2W)=1 mod 16                                   (2.1)
```

because every nonconstant exponent is at least eight.  Thus every `G_s`
has the same shifted orbit as `P_dag` modulo 16.

More strongly, `G_s-G_1` is supported in `W`-degree at least eight.  Hence
the old-node coefficient rows with `W`-degree at most two vanish on every
`K_(q,s)`.  After the shift, those high modes acquire factors `2^j` with
`j>=8`, and vanish coefficientwise modulo 16.  Consequently the fixed low
six-row orbit certificate of `G_1` is unchanged throughout (0.3):

```text
Smith low full packet=(1,1,1,1,1,2),
Smith low old packet=(1,1,1).                       (2.2)
```

The coefficient-of-`W` terminal character annihilates every added high-mode
direction.  The specified shifted half-column changes only by a multiple of
eight after division by two, so the same character still detects it modulo
two.  Thus extra high rows cannot destroy the labelled order-two class even
if they alter irrelevant odd-primary Smith factors.  This proves

```text
mathcal G_(A,B) subset G_16^mark.                   (2.3)
```

This is the same filtered seed and the same six-column H12 mark, not an
abstract replacement marker.

## 3. Parameter rank at the active frontier

The number of displayed directions is

```text
(A-2)(floor((B-2)/16)-1)=Theta(AB).                 (3.1)
```

They are linearly independent already modulo two.  For fixed `s`, a
relation among the `Z^q(G_s-G_1)` factors by the nonzero polynomial
`G_s-G_1` in `F_2[Z,W]`, so all coefficients vanish.  Distinct `s` are then
separated by their largest `W` exponent.  Hence (3.1) is a genuine parameter
rank, not a count with repeated directions.

At the active tuple,

```text
A=N^(6/5+o(1)), B=N^(3/5+o(1)),
rank parameters=N^(9/5+o(1)),
R=N^(6/5+o(1))/log N.                              (3.2)
```

Thus there is no dimension obstruction to canceling all `R` transverse
Bockstein coordinates.  Dimension alone does not prove that their actual
images have the needed rank.

## 4. Exact affine Bockstein criterion

For every modular-null coefficient vector `g`, equation (0.5) is well
defined and killed by 16.  It vanishes exactly when `g` is the reduction of
an exact vector in `ker_Z C`.

For

```text
g=G_1+sum t_(q,s)K_(q,s),
```

linearity gives

```text
beta_C(g)=beta_C(G_1)+sum t_(q,s)beta_C(K_(q,s)).   (4.1)
```

Therefore (0.6) is necessary and sufficient.  In matrix terms, put

```text
y_0=C G_1/16,
y_(q,s)=C K_(q,s)/16.                              (4.2)
```

Then (0.6) says

```text
y_0 in im_Z C + sum Z y_(q,s).                     (4.3)
```

The checker tests (4.3) by comparing the row-Hermite lattices of the
transpose before and after adjoining `y_0`.  This avoids enumerating
`16^k` parameters and uses memory proportional to one fixed matrix.

Equation (4.3) is also the concrete version of the earlier split criterion
`-pi(g_0) in pi(H)`.  It includes both the longitudinal Bockstein and every
transverse constraint in one matrix.

## 5. Fixed certificates and a restricted counterexample

The following computations are exact, bounded certificates:

```text
(A,B,T,R)=(3,18,19,2):
  no variable s>=2 fits;
  beta_C(G_1)!=0;
  the bounded one-mask family fails.

(A,B,T,R)=(3,34,35,2):
  the full-frontier affine family satisfies (4.3).

(A,B,T,R)=(4,34,35,3):
  the full-frontier affine family satisfies (4.3).                  (5.1)
```

Additional two-mask certificates through `T=36` are positive.  These show
that varying the good class is materially stronger than testing one fixed
Hurwitz residue.  The first line is a counterexample only to bounded-mask
sufficiency; it does not contradict the active family, where `B` grows.
The positive lines are not extrapolated to all active parameters.

## 6. Remaining active theorem

The exact finite-place target is now:

```text
FullFrontierAffineBocksteinSurjectivity(N):
  for C_(T_N,R_N) on the active coefficient box,
  beta_C(G_1) lies in the span of
  {beta_C(Z^q(G_s-G_1))} over the allowed (q,s).     (6.1)
```

A proof may use structured elimination in the `Z` and frequency directions,
but it must retain the literal ordinary derivative matrix and the labelled
low orbit certificate.  Ordinary rank over `Q`, modular nullity, or parameter
count does not prove (6.1).

Even (6.1) would not produce a Roy-small polynomial.  It would produce an
exact good residue class in `L_R/16L_R`.  The later condition remains

```text
image(Roy-small packet mod 16)
 intersects mathcal G_(A,B) intersect image(L_R/16L_R).              (6.2)
```

No Archimedean smallness is assigned to the explicit affine directions in
this report.  Thus (6.1) and (6.2) remain strictly separated.

## 7. Reproduction

Run

```powershell
python computations/check_t4_variable_good_affine_augmented_bockstein.py
```

The checker verifies the mask moments, fixed low marked packet, modular
full-frontier equations, independent parameter count, the bounded-family
counterexample, the fixed variable-family repairs, and all status markers.
