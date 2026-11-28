# T4 Roy-selected same-plane relative Smith and metric audit

Date: 2026-11-28

## 0. Verdict

There is an exact same-plane theorem which combines the paired
clean/boundary condition with the finite Smith obstruction.  Let

```text
R,L:S_Z -> Z^r,
K_Z=ker_Z R,
rank R=r,                 rank [R;L]=2r.              (0.1)
```

Then `L(K_Z)` has finite index in `Z^r` and

```text
[Z^r:L(K_Z)]
 = Delta_(2r)([R;L]) / Delta_r(R).                    (0.2)
```

Here `Delta_j` is the gcd of the `j` by `j` minors.  Thus paired rank is
only the characteristic-zero part of the required theorem.  The exact
finite transversality cost on the *same clean-kernel plane* is the relative
determinantal divisor in (0.2).  At a prime `p`, clean-kernel
transversality is primitive precisely when

```text
v_p Delta_(2r)([R;L])=v_p Delta_r(R).                 (0.3)
```

This improves the current interface: it replaces an unspecified Smith
condition on a subsequently chosen plane by one invariant of the paired
map before a basis of that plane is selected.

There is also an exact Archimedean companion.  For source Gram `G`, let
`C_(R,L;G)` be the conditional Schur matrix in (1.7) below.  The covolume of
the minimum-norm lift of the integral clean-kernel image is

```text
[Delta_(2r)([R;L])/Delta_r(R)] / sqrt(det C_(R,L;G)). (0.4)
```

Thus the intrinsic same-plane object is the *combination* of the relative
Smith divisor and Schur leverage.  A large finite index can cancel exactly
against the Archimedean quotient on the same determinant line.  It is
incorrect both to discard the finite index and to charge it without its
same-plane Schur factor.

It does not close the Roy route.  Formula (0.2) controls the image ideal,
not the height of integral lifts in `K_Z`, and it says nothing about the
comparison between the Roy coefficient metric and the literal T4/T2 Schur
metric.  Restricted invertibility and exterior Cauchy--Binet averaging
control real singular values or raw minors; neither bounds (0.2).  Adaptive
prime labels also do not do so without a local rank theorem for the
normalized paired map.

```text
SAME_PLANE_RELATIVE_SMITH_FORMULA:                    PROVED
SAME_PLANE_RELATIVE_SMITH_SCHUR_COVOLUME:             PROVED
PAIRED_RANK_IMPLIES_NONZERO_RELATIVE_DIVISOR:         PROVED
MOD_P_PAIRED_FULL_RANK_IMPLIES_LOCAL_UNIT:            PROVED
ADAPTIVE_GAMMA_MINOR_ON_ROY_SHORT_SPACE:              ALREADY_PROVED
ADAPTIVE_GAMMA_MINOR_IMPLIES_PAIRED_RANK:             FALSE
RESTRICTED_INVERTIBILITY_BOUNDS_RELATIVE_SMITH:       FALSE
CAUCHY_BINET_AVERAGING_BOUNDS_RELATIVE_SMITH:         FALSE
ADAPTIVE_LABEL_CHOICE_ALONE_REMOVES_HIDDEN_DEPTH:     FALSE
SHORT_INTEGRAL_CLEAN_KERNEL_FRAME:                    OPEN
ROY_T2_METRIC_ON_THAT_SAME_FRAME:                     OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Relative determinantal-divisor theorem

Choose unimodular source and target changes putting `R` in Smith form:

```text
R ~ [D 0],       D=diag(d_1,...,d_r),
L ~ [A B].                                             (1.1)
```

The kernel of `R` is the final coordinate block, so

```text
L(K_Z)=B Z^(n-r),
[Z^r:L(K_Z)]=Delta_r(B).                              (1.2)
```

Every nonzero `2r`-minor of

```text
[D 0]
[A B]                                                  (1.3)
```

must use all `r` pivot columns of `D` and `r` columns of `B`.  Therefore

```text
Delta_(2r)([R;L])=|det D| Delta_r(B),
Delta_r(R)=|det D|,                                   (1.4)
```

which proves (0.2).  Unimodular changes do not alter any determinantal
divisor or the kernel-image index.

Two useful consequences are immediate.

1. If `R mod p` has rank `r` and `[R;L] mod p` has rank `2r`, then both
   divisors in (0.3) are `p`-units and `L(K_Z) tensor Z_p=Z_p^r`.
2. More generally, forced content in `R` is harmless exactly to the extent
   that it also occurs, with the same valuation, in the stacked divisor.
   Dividing a boundary row by an evident label-prime power is legal only
   when the divided row is integral in the already declared lattice; any
   denominator clearing must remain in (1.4).

For the literal multinode packet, take `R=R_I|S_short` and
`L=L_I|S_short`.  The open `RoyShortMultinodeTailTransversality` condition
is exactly the nonvanishing of the numerator in (0.2).  Its finite
strengthening is now the explicit bound

```text
log(Delta_(2r)([R_I;L_I])/Delta_r(R_I))
       =o(N^u)                                         (1.5)
```

on the same based integral short lattice.  Merely proving rank over `Q`
does not imply (1.5).

### 1.1 Canonical same-plane Schur metric

Equip `S_R` with a positive Gram matrix `G`.  Put

```text
Sigma_R=R G^(-1) R^T,
C_(R,L;G)=L G^(-1)L^T
 -L G^(-1)R^T Sigma_R^(-1) R G^(-1)L^T.             (1.6)
```

This is positive definite exactly when the paired map has rank `2r`.
Lagrange multipliers, first imposing `Rx=0` and then `Lx=y`, give

```text
min {x^T G x: Rx=0, Lx=y}
      =y^T C_(R,L;G)^(-1)y.                          (1.7)
```

Let `A_Lambda` be a basis matrix for
`Lambda=L(ker_Z R) subset Z^r`.  By (0.2),

```text
|det A_Lambda|=[Z^r:Lambda]
 =Delta_(2r)([R;L])/Delta_r(R).                       (1.8)
```

The Gram of the minimum-norm lifts of this integral basis is
`A_Lambda^T C^(-1) A_Lambda`.  Its covolume is therefore exactly (0.4).
This is the determinant version of the T2 minimum-norm leverage identity,
now on the actual clean-kernel quotient rather than an ambient replacement.
These minimizers are real orthogonal representatives in the quotient; they
need not be integral vectors of `K_Z`.  Producing short integral
representatives can add a covering-radius/affine-coset cost, which is why
the short-frame clause below remains open.

Formula (0.4) changes the optimal target.  It is sufficient to prove the
combined bound

```text
log(Delta_(2r)([R_I;L_I])/Delta_r(R_I))
 -1/2 log det C_(R_I,L_I;G_Roy) = subcritical,        (1.9)
```

provided the literal T4/T2 quotient metric is proved to be this same
conditional metric.  Separate subcritical bounds for both summands are
stronger than necessary and can miss an exact cancellation.

## 2. Same-plane determinant ledger

Let `I` be one globally retained row-labelled set and write the exact
derivative-conormal factorization

```text
Gamma_I=M_I(L_I+R_I),
M_I=diag(p_i^(T-h_i)).                                (2.1)
```

Suppose a primitive rank-`r` lattice `U_Z` is chosen inside
`K_Z=ker(R_I|S_short)`, with based column matrix `X_U`.  Then on this very
plane

```text
Gamma_I X_U=M_I L_I X_U.                              (2.2)
```

Thus the declared selected-prime factor, the hidden finite index, and the
Archimedean section can be booked without changing planes.  If the T4
residual endpoint is identified by a based map `J_I` satisfying

```text
Phi_T4 X_U=J_I L_I X_U,                               (2.3)
```

then the finite cost of selecting a saturated target basis is the sum of
the index of `J_I` and the relative divisor (0.2).  No separate ambient
determinant may be substituted for it.

Let `G_Roy` be the actual coefficient/Roy Gram on the source and `G_T4` the
transported literal Schur Gram on the selected target.  The exact
Archimedean comparison on this same frame is

```text
epsilon_infty(U)
 =1/2 log det((L_I X_U)^T G_T4(L_I X_U))
  -1/2 log det(X_U^T G_Roy X_U).                      (2.4)
```

Equations (0.2), (2.2), and (2.4) give a rigorous conditional same-plane
closure theorem: the selected-prime product-formula route closes if one
constructs `I,U_Z,J_I` for which

```text
relative Smith cost
+ integral clean-kernel lift/basis cost
+ based J_I comparison costs
+ |epsilon_infty(U)|
+ the already listed Taylor and clearing costs
```

is strictly below the declared selected-prime gain.  This theorem does not
declare those bounds proved.

When `G_T4` is exactly the quotient metric induced from `G_Roy` by the
constraints `(R_I,L_I)`, the relative Smith term and the determinant part
of (2.4) must instead be simplified first using (0.4).  Charging both the
relative divisor and an unsimplified inverse-Gram determinant would double
count the same quotient geometry.

## 3. Why adaptive Cauchy--Binet is insufficient

The existing selected-level theorem proves that the large packet
`Gamma_N|S_short` has rank `N^(9/5+o(1))`, so actual Roy-small columns and a
nonzero row-labelled `r`-minor can be chosen.  This removes the prescribed
row rank gate.  It does not imply paired clean/boundary rank: taking

```text
R=L=[I_r 0]
```

gives `rank(L+R)=r` while `rank [R;L]=r`, not `2r`.

Even after paired rank is supplied, real minor selection does not control
the relative Smith divisor.  For

```text
R=[0 I_r],       L=[K I_r 0],                         (3.1)
```

the stacked map has full rank, all nonzero singular values of the clean
kernel restriction equal `K`, and its real condition number is one.  But

```text
Delta_(2r)([R;L])/Delta_r(R)=K^r.                    (3.2)
```

Hence restricted invertibility can be optimal while the hidden Smith depth
is arbitrarily large.  Cauchy--Binet sees the large raw square
`K^(2r)`; it does not distinguish it from a primitive minor.

## 4. Adaptive prime labels do not by themselves repair the issue

Let the allowed labels be distinct primes `p_1,...,p_m`.  On
`S_Z=Z^(m+1)` define, for a fixed `e>=1`,

```text
R_i=e_i^*,
L_i=p_i^e e_0^*,
Beta_i=R_i+L_i.                                      (4.1)
```

The complete `Beta` packet has row rank `m` and a unit `m`-minor on the
columns `e_1,...,e_m`; its row lattice is primitive.  Every individual
paired map `[R_i;L_i]` has rank two.  Nevertheless the primitive clean
kernel line `U_i=Z e_0 subset ker R_i` satisfies

```text
[Z:L_i(U_i)]=p_i^e.                                  (4.2)
```

Whichever label is selected, the normalized same-plane determinant has
hidden depth `e` at its own label prime.  Multiplying `Beta_i` by the
declared factor `p_i^a` merely changes the total valuation from `a` to
`a+e`; it does not make `e` part of the intended gain.  This family proves
that post-selecting a label from a primitive full packet cannot replace a
local paired-unit theorem.

The example does not refute a Roy-specific prime-adaptive theorem.  Such a
theorem could use the polynomial dependence of the literal rows on their
labels.  It shows exactly what that theorem must prove: after all forced
row contents are divided in the declared integral lattice, the relative
divisor (0.2) must be subcritical uniformly for the selected labels.

Nor does the example prove that its hidden depth is a final obstruction.
With the same source metric, (0.4) may cancel it.  What it refutes is the
claim that adaptive labels alone prove local primitivity or allow the
finite factor to be omitted before the same-plane Schur metric is known.

## 5. The metric obstruction is independent

Keep the maps in the rank-one example fixed and give `e_0` Roy norm `H`
while the target clean coordinate has norm one.  The finite relative index
is `K=p_i^e`, while

```text
C_(R,L;G)=K^2/H^2,
K/sqrt(C_(R,L;G))=H.                                 (5.1)
```

Thus the hidden `K` cancels exactly in the canonical minimum-lift
covolume, whereas varying `H` changes that covolume without changing any
rank, minor gcd, Smith factor, row label, or saturation.  If a separately
declared target metric is used, its comparison with (5.1) is an additional
independent determinant correction.

Therefore finite data do not determine the Roy/T2 metric, although finite
and Archimedean terms can cancel after they have been put on the same line.
Declaring the Smith-adapted basis orthonormal would manufacture such a
cancellation by changing the analytic object.  A valid bridge must
transport the metric used for Roy smallness to the literal Schur quotient,
or book the determinant correction explicitly.

## 6. Smallest useful next theorem

The direct route no longer needs an unspecified same-plane assertion.  Its
minimal input is:

```text
RoySelectedRelativeSmithMetric(N):
  choose one globally retained labelled I, |I|=r;
  on the based integral S_short prove rank [R_I;L_I]=2r;
  prove either the relative divisor in (1.5), or preferably the combined
    relative Smith--Schur quantity (1.9), is subcritical;
  emit a primitive rank-r U_Z in ker R_I with subcritical lift/basis height;
  identify Phi_T4|U by (2.3) with all finite indices charged once;
  transport the Roy Gram to the literal T4/T2 Schur Gram and prove (2.4)
    is subcritical;
  retain the same I, U_Z, determinant section, and metric at every place.
```

The first two clauses may plausibly be attacked by a prime-adaptive
relative-minor theorem, rather than by bounding every Smith invariant of
the full packet.  If (1.9) is used, the minimum-lift determinant is already
included, but the identification with the actual Roy-small frame and the
literal T4/T2 metric still cannot be inferred from the finite theorem.

## 7. Reproduction

Run

```powershell
python computations/check_t4_roy_selected_same_plane_relative_smith_metric.py
```

The checker verifies (0.2) on exact bounded matrices, the mod-`p` unit
criterion, the condition-number-one Smith family, the adaptive labelled
family (4.1), the rank-one Smith--Schur cancellation (5.1), and the
independence of the residual metric correction.
