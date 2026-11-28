# T4 projective power-weighted frame growing-window audit

Date: 2026-11-27

## 0. Verdict

The projective analytic frame problem admits an exact two-part reduction.
The uniform upper half is now proved by the reduced lower-triangular HNF
path bound; the growing-window lower theorem is not yet proved.  Put

```text
q=A+1,
P_K=I-O^t(OO^t)^(-1)O,
V_c=c^(-(B-1)) H_c^(-1)E_c                    (B>=2),
G_L=sum_(n=1)^L V_(3^n) P_K V_(3^n)^t.        (0.1)
```

It is enough to prove the following two structured estimates:

```text
TwoLevelHNFProjectorCoercivity:
  G_2 >= exp(-o(N^u)) I_q;

UniformPowerWeightedUpper:
  V_(3^n) P_K V_(3^n)^t <= exp(o(N^u)) I_q
  uniformly for n<=L.                              (0.2)
```

Indeed, positivity gives `G_L>=G_2`, while the upper estimates give
`G_L<=L exp(o(N^u))I_q`; `log L=o(N^u)`.  This reduction uses the weights
only as analytic scalars.  It does not form the supercritical rational block
map from the preceding audit.

There is substantial exact evidence for the first estimate.  With only the
two levels `c=3,9`, exact rational Sylvester certificates give

```text
(A,B,T)=(4,2,5):    (1/100)I < G_2 < 25I,
(A,B,T)=(9,3,12):   (1/100)I < G_2 < 13I,
(A,B,T)=(16,4,23):  (1/10000)I < G_2 < 15I.          (0.3)
```

The parameter sequence follows the active shape `A=m^2`, `B=m`,
`T` near `m^(9/4)` for `m=2,3,4`.  These are finite certificates, not an
asymptotic proof.

The exponent in (0.1) also needs a boundary correction.  At
`(A,B,T)=(2,1,2)` one has, for every odd `c>1`,

```text
F_c=
  [[ 2/5,-3/5,    0],
   [-3/5, 7/5,    0],
   [   0,   0,1+c^2]].                              (0.4)
```

The proposed exponent `B-1=0` therefore leaves an unnormalized `c^2`
direction.  Through levels `3,...,3^L`, its condition number grows
exponentially in `L`.  A statement intended to include all `B` must use at
least

```text
beta_B=max(1,B-1),  lambda_c=c^(-2 beta_B),          (0.5)
```

or explicitly exclude the bounded-`B` boundary.  This correction does not
change the active regime, where `B` grows and `beta_B=B-1`.

The remaining obstruction is precise: determinant-divisor control of
`H_c` does not imply either estimate in (0.2), because it does not control
the singular directions of `H_c^(-1)E_c` relative to `ker O`.  No exact
counterexample to (0.2) was found in the audited growing windows, but the
available identities do not prove it.

```text
PROJECTIVE ANALYTIC TWO-PART REDUCTION:              EXACT
THREE GROWING-SHAPE TWO-LEVEL CERTIFICATES:          PASS
ORIGINAL B=1 POWER EXPONENT:                         FALSE
ALL-B EXPONENT CORRECTION:                           beta=max(1,B-1)
TWO-LEVEL HNF-PROJECTOR COERCIVITY:                  OPEN_EXPLICIT_RATIO
UNIFORM POWER-WEIGHTED UPPER BOUND:                  PROVED_HNF_PATH_BOUND
PROJECTIVE_POWER_WEIGHTED_FRAME:                     NOT_CONSTRUCTED
SCHANUEL_PROVED:                                     FALSE
```

## 1. Exact projected-frame and Schur-complement forms

For the saturated origin kernel, the normalized return Gram is

```text
F_c=H_c^(-1)E_c P_K E_c^t H_c^(-t).                 (1.1)
```

Hence, for every `y in R^q`,

```text
y^t G_L y
 =sum_(n<=L) ||P_K E_(3^n)^t H_(3^n)^(-t)y||^2
                   /3^(2n(B-1)).                    (1.2)
```

This is the exact HNF-projector angle which must be bounded.  It contains no
post-hoc whitening and no selected Roy vector.

There is also one literal Schur complement.  Let

```text
O_L=diag(O,...,O),
W_L=[V_3,V_9,...,V_(3^L)]
```

with `W_L` concatenated horizontally.  Then

```text
G_L=W_L W_L^t
 -W_L O_L^t(O_L O_L^t)^(-1)O_L W_L^t.              (1.3)
```

Thus `G_L` is the Schur complement of `O_LO_L^t` in the Gram matrix of the
stacked origin rows and the weighted common return rows.  A proof of the
lower bound is equivalently a quantitative non-small Schur complement for
this explicit confluent matrix.

This reformulation shows why the determinant of `H_c` is insufficient.
That determinant fixes the product of singular values, while (1.2) asks for
the smallest angle after projection.  An HNF shear can preserve determinant
and still make one projected direction very small.

## 2. Why two levels are the minimal useful lower-frame target

Since every summand in (0.1) is positive semidefinite,

```text
G_L>=G_2.                                            (2.1)
```

Consequently a uniform lower bound needs no averaging or residue mixing
beyond the first two levels.  This matters arithmetically: the analytic
relative height of the two weights is only `2(B-1)log 3`, whereas a proof
based on equidistribution through a long HNF period would introduce an
uncontrolled mixing time.

The exact certificates (0.3) show the mechanism.  In these windows the
single `c=3` Gram can have a much smaller least eigenvalue, while `c=9`
supplies a complementary projected direction.  The checker proves (0.3) by
all leading principal minors over `Q`; it does not infer positivity from
decimal eigenvalues.

What is missing is a structural minor or recurrence proving the same
complementarity for general `(A,B,T)`.  The strict next interface is

```text
TwoLevelHNFProjectorCoercivity(A,B,T):
  for every y in R^(A+1),
  3^(-2(B-1)) ||P_K E_3^t H_3^(-t)y||^2
 +9^(-2(B-1)) ||P_K E_9^t H_9^(-t)y||^2
    >= exp(-o(N^u)) ||y||^2.                        (2.2)
```

This is stronger and more concrete than generic operator scaling.  It keeps
the monomial/HNF labels and asks only about two explicit integer levels.

## 3. The upper bound is separately necessary and now proved

Adding positive levels preserves (2.1) but can destroy an upper frame bound.
The second part of (0.2) is therefore not cosmetic.  In the actual lower
column-HNF convention, write `H_c=D_cU_c`, where `D_c` is the positive
diagonal and `U_c` is unit lower triangular with all strict-lower entries in
`[0,1)`.  The path expansion of `U_c^(-1)` gives

```text
||H_c^(-1)||_2<=2^(A),
V_cP_KV_c^t <= 4^A(B+1)c^2 I.                      (3.1)
```

Indeed `||E_c||_2^2<= (B+1)c^(2B)` and the weight is
`c^(-2(B-1))`.  Uniformly for `c=3^n`, `n<=L`, the logarithm of (3.1) is
`O(A+log B+L)=o(N^(27/20))`.  This proves
`UniformPowerWeightedUpper` without charging `det H_c`.  The exact proof and
its checker are in `T4-TWOLEVEL-HNF-CHRISTOFFEL-RATIO-AUDIT.md`.

## 4. Exact bounded-`B` counterexample

For `(A,B,T)=(2,1,2)`, a saturated kernel basis and HNF basis are

```text
K_0=[[0,0,1,0,0,0],[-1,-1,0,1,0,0],
     [0,-1,0,0,1,0],[0,0,0,0,0,1]],
H_c=[[c-1,0,0],[c-2,c-1,0],[0,0,1]].                (4.1)
```

Direct multiplication gives

```text
H_c^(-1)E_cK_0^t
 =[[0,1,0,0],[0,-1,1,0],[1,0,0,c]],                (4.2)
```

and (0.4) follows exactly.  With the original weight `lambda_c=1`,

```text
G_L=
 L [[2/5,-3/5,0],[-3/5,7/5,0],[0,0,0]]
 +diag(0,0,L+9(9^L-1)/8).                           (4.3)
```

The small eigenvalue of the upper block is
`L(9-sqrt(61))/10`, while the last eigenvalue is
`L+9(9^L-1)/8`.  Thus `log kappa(G_L)=2L log 3-O(log L)`.

This does not refute the active asymptotic budget: if
`L<=N^(33/50+o(1))`, that logarithm is still `o(N^(27/20))`.  It does refute
any all-`B`, level-uniform constant formulation of the original exponent and
identifies the necessary boundary normalization (0.5).

## 5. Status of the projective route

The finite data support, but do not prove, the following path:

1. prove (2.2), equivalently the explicit adjacent-exterior Christoffel
   ratio in `T4-TWOLEVEL-HNF-CHRISTOFFEL-RATIO-AUDIT.md`;
2. sum the positive operators, paying only `log L` and the projective scalar
   height, never the determinant of a block scaling;
3. attach the resulting analytic frame to the separately owned finite
   diagonal-image index and Roy exterior class.

Step 1 is still open.  Therefore this audit neither constructs
`ProjectivePowerWeightedFrame` nor advances `SCHANUEL_PROVED`.

## 6. Reproduction

Run:

```powershell
python computations/check_t4_projective_power_weighted_frame_growing.py
```

The checker proves the three growing-shape certificates, the exact
projector/Schur identities, and the symbolic bounded-`B` counterexample.
