# T4 boundary Christoffel/covariance-kernel audit

Date: 2026-11-27

## 0. Verdict

Christoffel functions, random Roy-short frames, Cauchy--Binet and the top
operator ideal give one and the same exact quantity on the **actual**
boundary owner.  They do not provide four independent sources of smallness.

Fix one labelled minor `I` and retain the objects of the adelic quotient
bundle:

```text
C_I=im L_I,                 ker Z_I=C_I,
G_I=(Z_I Z_I^T)^(-1),       theta_I=Z_I R_I=Z_I Beta_I,
d_I=rank Z_I.
```

For a positive semidefinite source second-moment matrix `C`, define

```text
kappa_I(C)=det(G_I) det(theta_I C theta_I^T).       (0.1)
```

This definition uses the predeclared Euclidean quotient metric and the same
`theta_I` which owns the finite local lattices.  If `X_1,...,X_m` are
independent source vectors with `E(X_j X_j^T)=C`, then

```text
E det((theta_I X)(theta_I X)^T in G_I)
  =m!/(m-d_I)! kappa_I(C),                          (0.2)
```

where `X=[X_1 ... X_m]` and the left side is zero when `m<d_I`.
No Gaussian or centring hypothesis is used.  Only independence and the raw
second moment enter.

For a fixed full-rank Roy-short frame `S=[s_1 ... s_m]`, symmetrise the
uniform distribution on its columns.  Its covariance is `SS^T/m`, and (0.2)
becomes

```text
E Q_I(X)=m!/(m-d_I)! m^(-d_I) Q_I(S).               (0.3)
```

Thus random resampling from a fixed short frame is exactly the already
audited fixed-frame exterior functional, up to the displayed combinatorial
constant.  It cannot improve its exponent.

If a positive Roy Hilbert metric `H` is declared and `C=H^(-1)`, (0.1) is
the determinant of the matrix Christoffel kernel

```text
K_(I,H)=G_I^(1/2) theta_I H^(-1) theta_I^T G_I^(1/2).
```

It is also the squared Hilbert--Schmidt norm of the top exterior operator
`wedge^d(G_I^(1/2) theta_I H^(-1/2))`.  Cauchy--Binet is precisely the
coordinate expansion of this norm.  Consequently a Christoffel route closes
the boundary gate only by proving a new upper bound for (0.1); the kernel
identity itself creates no gain.

There is a useful sharpened provider interface.  For a measure `nu_N` on
labelled minors, it is enough to construct one source second moment `C_N` owned
by the actual Roy-short family and prove

```text
sum_I nu_N(I) d_I! kappa_I(C_N) <= K_N,             (0.4)
```

together with a quantitatively non-negligible **joint** probability that the
minor is finite-good and the sampled boundary exterior is nonzero.  This
condition is indispensable:
putting most mass at zero makes (0.4) arbitrarily small without producing a
certificate.  A joint survival lower bound lets Markov selection retain the
same `I`, its local lattices and its boundary exterior.

The current Roy theorem supplies neither (0.4) nor the survival probability.
An observation seminorm alone cannot do so.  If `A` is an analytic
observation map and

```text
H_epsilon=A^T A+epsilon I,
```

then, if `theta_I|_(ker A)` is onto the `d`-dimensional boundary quotient,
the Christoffel determinant is `Theta(epsilon^(-d))`.  An exact example
in the checker has `d=2` and `kappa(H_epsilon^(-1))=epsilon^(-2)` while
`A` and `theta` stay fixed.  Hence a Roy observation theorem needs a
quantitative restricted-frame/coercivity estimate on the actual boundary
quotient; injectivity or an upper small-value estimate is not enough.

```text
ACTUAL_THETA_FIXED_QUOTIENT_KERNEL:                 CONSTRUCTED
IID_EXTERIOR_SECOND_MOMENT:                         EXACT_COVARIANCE_FORMULA
GAUSSIANITY_REQUIRED:                               FALSE
FIXED_FRAME_RANDOMIZATION_GAIN:                     NONE_BEYOND_COMBINATORIAL_FACTOR
CHRISTOFFEL_CAUCHY_BINET_OPERATOR_IDEAL:             SAME_FUNCTIONAL
AMBIENT_BOUNDARY_ENERGY_UPPER_BOUND:                 PROVED_BY_COMPRESSION
FINITE_OWNER_CHANGED:                               FALSE
ZERO_MASS_REQUIRES_SURVIVAL_PROBABILITY:             TRUE
ANALYTIC_OBSERVATION_SEMINORM_CONTROLS_KERNEL:       FALSE_IN_GENERAL
BOUNDARY_CHRISTOFFEL_JOINT_KERNEL_PROVIDER:          OPEN
BOUNDARY_ROY_ANALYTIC_ESTIMATE:                      OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Exact covariance identity

Let `Y_j=theta_I X_j` and let

```text
Sigma=E(Y_j Y_j^T)=theta_I C theta_I^T.
```

For an ordered `d=d_I` tuple of distinct column indices, expand the square
of its determinant:

```text
det(Y)^2
 =sum_(sigma,tau in S_d) sgn(sigma tau)
    product_(j=1)^d Y_(sigma(j),j)Y_(tau(j),j).
```

Independence separates the expectation column by column.  The result is

```text
E det(Y)^2=d! det(Sigma).                            (1.1)
```

Cauchy--Binet expands `det(YY^T)` as the sum over the `binom(m,d)`
unordered column subsets.  Multiplying (1.1) by this number and by
`det(G_I)` proves (0.2).

This proof explains both the strength and the limit of randomization.  All
higher moments and all distributional cancellation disappear; the result is
completely determined by the covariance kernel.  Negative dependence may
help construct a covariance with other constraints, but after `C` is fixed
it does not reduce (0.1).

No centring is needed because every independent column occurs exactly twice
in the determinant-square expansion.  Symmetrising `X` by an independent
sign is nevertheless harmless: it preserves the raw second moment,
membership in every centrally symmetric Roy body, and integrality.

## 2. Equivalence with the fixed-frame functional

Let `S` have `m` columns and sample each `X_j` uniformly from
`{+-s_1,...,+-s_m}`.  Then

```text
C=SS^T/m.
```

Substitution in (0.1) gives

```text
kappa_I(C)=m^(-d) det(G_I)
 det((theta_I S)(theta_I S)^T)=m^(-d)Q_I(S),
```

which proves (0.3).  Equivalently, direct enumeration says that tuples with
repeated or boundary-dependent columns contribute zero, while each
independent unordered minor occurs exactly `d!` times.

Conditioning on nonzero exterior introduces the factor

```text
1/Pr(rank(theta_I X)=d).                             (2.1)
```

This is not cosmetic.  If a distribution is replaced by
`(1-epsilon)delta_0+epsilon mu`, its covariance determinant and the
unconditioned moment acquire `epsilon^d`, but the probability of drawing a
nonzero `d`-exterior acquires the same factor.  The conditional scale does
not improve.  Any discrete random-frame theorem must therefore record (2.1)
or an equivalent anti-concentration/minor-survival bound.

## 3. Christoffel and operator-ideal forms

For `H>0`, choose square roots and put

```text
A_(I,H)=G_I^(1/2) theta_I H^(-1/2).
```

The target has dimension `d`, so Cauchy--Binet gives

```text
||wedge^d A_(I,H)||_HS^2
 =sum_(|J|=d) det(A_(I,H)[:,J])^2
 =det(A_(I,H)A_(I,H)^T)
 =kappa_I(H^(-1)).                                  (3.1)
```

This is simultaneously:

1. the determinant of the matrix Christoffel/leverage kernel;
2. the top exterior Hilbert--Schmidt operator ideal;
3. the Cauchy--Binet sum of squared boundary minors;
4. the iid random-frame exterior second moment divided by `m!/(m-d)!`.

The trace shortcut

```text
kappa_I(H^(-1)) <= [trace K_(I,H)/d]^d              (3.2)
```

is valid, but requires an upper bound for the sum of the actual boundary
leverages.  Such a bound is already a `BoundaryRoyAnalyticEstimate` in
rank-one averaged form; it is not supplied by finite tropical data.

## 4. Ambient compression bound

Before the obstruction, there is one useful positive estimate.  Put

```text
P_I=Z_I^T G_I Z_I,
A_I=R_I C R_I^T.
```

Then `P_I` is the orthogonal projection onto `C_I^perp`, and `kappa_I(C)`
is the product of the `d` eigenvalues of the compression
`P_I A_I P_I|_(C_I^perp)`.  Exterior contraction and arithmetic--geometric
mean give

```text
kappa_I(C) <= min{e_d(A_I),[trace(A_I)/d]^d}.        (4.1)
```

The same formula holds with `Beta_I` in place of `R_I` after compression,
because `P_I L_I=0`.  Thus an ambient second-moment estimate for the
**actual normalized boundary rows** would rigorously supply the desired
kernel estimate.  Present Roy smallness controls the analytic function,
not `trace(R_I C R_I^T)` after the truncation-boundary terms `E_h` are
included, so (4.1) localizes rather than solves the analytic gap.

Quantitatively, if an actual same-owner theorem proved

```text
trace(R_I C R_I^T)<=d exp(-2a_I),                   (4.2)
```

then `d` independent samples would satisfy the strict moment estimate

```text
(1/2)log E ||wedge^d theta_I(X_1,...,X_d)||_quot^2
 <=-d a_I+(1/2)log(d!).                             (4.3)
```

The factorial in (4.3) is real and must be charged; it is the number of
ordered determinant contractions in (1.1).  Formula (4.3) is a usable
analytic exit criterion, but (4.2) is not currently known for the boundary
polynomials.

## 5. Observation-kernel obstruction

Let `A:V->W` be any fixed analytic observation operator.  Decompose the
source orthogonally as `ker A direct_sum (ker A)^perp`.  On `ker A`,

```text
H_epsilon=A^T A+epsilon I=epsilon I.
```

If `theta|_(ker A)` is onto the `d`-dimensional target, then
`theta H_epsilon^(-1)theta^T` has the positive-definite leading term
`epsilon^(-1)theta P_(ker A)theta^T`.  Therefore

```text
kappa_I(H_epsilon^(-1))=Theta(epsilon^(-d)).         (5.1)
```

The checker realizes equality in (5.1) with

```text
A=(1,0,0),       theta=[0 1 0; 0 0 1],       d=2.
```

This no-go is deliberately limited.  It does not say that the concrete Roy
observation operator has a two-dimensional exact kernel.  It proves that an
argument using only an upper analytic seminorm, with no restricted lower
frame bound against `theta_I`, cannot imply the desired Christoffel bound.
The needed extra statement is precisely quantitative transversality between
the actual Roy metric and the actual boundary quotient.

## 6. Revised provider

The random and kernel routes can now be represented by one record:

```text
BoundaryChristoffelJointKernelProvider(N):
  actual_owner:
    theta_I=Z_I R_I for every labelled minor I;
    G_I=(Z_I Z_I^T)^(-1) and the existing local lattices;
  short_measure:
    one symmetric measure mu_N on actual Roy-short integral vectors,
    or a declared rational approximation with its clearing charged;
    C_N=E_(mu_N)(XX^T);
  finite_tail:
    nu_N(E_I>=G_N)>=1-delta_N;
  joint_kernel:
    sum_I nu_N(I) d_I!
      det(G_I)det(theta_I C_N theta_I^T)<=K_N;
  joint_survival:
    sum_(I:E_I>=G_N) nu_N(I)
      Pr(rank(theta_I[X_1 ... X_(d_I)])=d_I)>=eta_N>0;
  strict_budget:
    (1/2)log(K_N/eta_N), clearing and once-paid losses < G_N.
```

This is sharper than `AdaptiveBoundaryJointMomentProvider`: the formerly
unspecified random boundary moment is now the explicit determinant in
(0.4).  Indeed, restrict the total moment to the finite-good, nonzero event:
averaging selects the same `(I,X)` with exterior square at most
`K_N/eta_N`.  Separate marginal lower bounds do not suffice, since survival
could be concentrated on finite-bad minors.  The provider remains open
because neither the second-moment determinant nor this joint survival mass
is controlled for the actual Roy-short integral family.

## 7. Reproduction

Run:

```powershell
python computations/check_t4_boundary_christoffel_covariance_kernel.py
```

The checker verifies basis invariance, Cauchy--Binet, the exact iid moment by
finite enumeration, fixed-frame equivalence, source-coordinate invariance,
Christoffel/operator-ideal equality, scaling, the observation-kernel
divergence, the ambient compression bound, and the identity
`theta_I=Z_I R_I` on an actual derivative-
conormal packet.
