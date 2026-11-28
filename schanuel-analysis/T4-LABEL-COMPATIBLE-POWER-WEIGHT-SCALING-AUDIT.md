# T4 label-compatible power-weight scaling audit

Date: 2026-11-27

## 0. Verdict

The positive weights in the finite period-return example are not an isolated
numerical accident.  There is a simple rule, fixed before any Roy vector is
selected,

```text
c_n=3^n,
alpha_n=c_n^(-(B-1)),
lambda_n=alpha_n^2=c_n^(-2(B-1)).                 (0.1)
```

It preserves every coefficient label: it only rescales a whole return level.
For `(A,T)=(2,5)`, the three-level Gram matrices at `B=2,3,4` satisfy the
exact rational inequalities

```text
(1/100) I < sum_(n=1)^3 lambda_n F_(3^n) < 10 I.  (0.2)
```

Thus the same degree rule gives condition number below `1000` in three
adjacent windows.  The projective height of all weights through level `L` is

```text
h_proj(lambda)=2(B-1)(L-1) log 3.                  (0.3)
```

At the active scales `B=N^(3/5+o(1))` and
`L<=N^(33/50+o(1))`, (0.3) has exponent `63/50<27/20`.
This is a genuine candidate for the analytic part of
`LabelCompatiblePeriodScaling`.

It does **not** yet give an integral theta tower.  If (0.1) is implemented
literally by the labelled block scaling

```text
D=diag(alpha_1 I_q,...,alpha_L I_q),  q=A+1,       (0.4)
```

then, after the best common rational power-of-three rescaling, the sum of
the numerator and denominator determinant charges is

```text
q(B-1) log 3 min_(k in Z) sum_(n=1)^L |n-k|
 =q(B-1) log 3 floor(L^2/4).                       (0.5)
```

Already for two levels this has active exponent
`6/5+3/5=9/5>27/20`.  Consequently the power weights can be used only if a
new projective weighted-frame theorem keeps them as scalar analytic
coefficients and proves that no block determinant is charged, or if a
once-paid integral cancellation on the same determinant line is supplied.
Neither statement currently exists.

There is a second open point.  The ambient specialization has degree `B`,
so (0.1) is the expected leading-degree compensation, but Smith/HNF
normalization is residue-dependent.  Existing determinant-divisor formulas
control `det H_c`, not the singular directions of
`H_c^(-1)R_c`.  Therefore the three exact certificates do not imply the
uniform Loewner inequality for growing `(A,B,T,L)`.

There is nevertheless an exact reduction which removes the generic
`rank K` inverse from this question.  If `E_c` is the ambient specialization
matrix, `O` the origin-jet matrix, and `P_K` the Euclidean projector onto
`ker O`, then

```text
F_c=H_c^(-1) E_c P_K E_c^t H_c^(-t),
P_K=I-O^t(OO^t)^(-1)O.                              (0.6)
```

Thus a future proof can work with the structured confluent-jet projector,
not a generic operator-scaling estimate in the full kernel rank.  The HNF
singular-direction problem remains.

```text
PREDECLARED DEGREE POWER WEIGHTS:                    CONSTRUCTED
THREE ADJACENT EXACT GRAM CERTIFICATES:              PASS
PROJECTIVE WEIGHT HEIGHT:                            SUBCRITICAL
LITERAL INTEGRAL BLOCK-SCALING COST:                 SUPERCRITICAL
ORIGIN-JET PROJECTOR REDUCTION:                      EXACT
UNIFORM LABELLED LOEWNER BOUND:                      NOT_PROVED
LABEL_COMPATIBLE_PERIOD_SCALING:                     NOT_CONSTRUCTED
COMMONROY_THETA_TOWER_FRAME:                         NOT_CONSTRUCTED
SCHANUEL_PROVED:                                     FALSE
```

## 1. Why the exponent is `2(B-1)`

The raw specialization `P(Z,W) -> P(Z,c)` contains powers through `c^B`.
The return lattice has the exact index factor `(c-1)^T`, and its HNF
normalization removes at least one common return direction.  In all audited
small windows the remaining normalized map has leading size `c^(B-1)`.
Since a Gram matrix is quadratic in the map, its leading scalar growth is
`c^(2(B-1))`.  Formula (0.1) cancels precisely that degree and uses no
selected-vector data, optimization output, or post-hoc target metric.

This paragraph is motivation, not a uniform asymptotic theorem.  HNF bases
can change when the residues of `c` change, and a determinant formula alone
cannot control their shears.  The theorem still needed is a bound of the
form

```text
exp(-o(N^u)) I
  <= sum_(n<=L) 3^(-2n(B-1)) F_(3^n)
  <= exp(o(N^u)) I,                                 (1.1)
```

uniformly in the actual parameter window.  It must be proved from the
structured origin-jet projector and not from generic rational-matrix height
bounds in the full source rank.

## 2. Exact finite certificates

Let `K_0` be the saturated origin-kernel basis, `M=K_0 K_0^t`, and

```text
F_c=(H_c^(-1)R_c) M^(-1) (H_c^(-1)R_c)^t.
```

For each `B=2,3,4`, with `A=2`, `T=5` and levels `3,9,81`, define

```text
G_B=sum_(c in {3,9,81}) c^(-2(B-1)) F_c.            (2.1)
```

The checker proves (0.2) by Sylvester's criterion over `Q`: every leading
principal minor of `G_B-(1/100)I` and `10I-G_B` is strictly positive.  No
floating-point eigenvalue or fitted exponent is used in the certificate.

For comparison, the `B=2` eigenvalues are approximately
`0.0605,0.3182,2.0701`; these decimals are explanatory only.  The exact
inequality (0.2), not the decimal spectrum, is the audited result.

The checker also verifies (0.6) directly.  Indeed, for a saturated row basis
`K_0` of `ker O`,

```text
P_K=K_0^t(K_0K_0^t)^(-1)K_0,
R_c=E_cK_0^t.
```

Substitution gives (0.6).  Since the origin rows are independent in the
audited capacity range, the second formula for `P_K` follows from the
standard orthogonal projection identity.  This reduction avoids charging a
generic algorithm polynomially in `rank K`; it does not itself bound the
condition number after the arithmetic `H_c^(-1)` normalization.

## 3. Weight height and dual distortion

All denominators in (0.1) are nested powers of three.  Dividing all weights
by a common scalar does not change a frame condition, so the projective
ratio between the first and last weights is

```text
lambda_1/lambda_L=3^(2(B-1)(L-1)).                  (3.1)
```

This proves (0.3).  For the square-root level metric the primal/dual
operator distortion is half of (0.3), namely
`(B-1)(L-1)log 3`.  Both are `N^(63/50+o(1))`, below the active negative
height exponent `u=27/20` by `9/100`.

This favorable count is only the scalar analytic count.  It must not be
silently substituted for the determinant cost of a rational map on `qL`
labelled coordinates.

## 4. Exact integral-realization obstruction

Multiplying the `n`th `q`-dimensional level by `alpha_n` gives exponent
`-(B-1)n` on each of its `q` labelled rows.  A common rational rescaling by
`3^((B-1)k)` changes these exponents to `(B-1)(k-n)`.  Clearing the
contracting blocks and recording the expanding blocks therefore costs

```text
q(B-1)log 3 sum_(n=1)^L |n-k|.                      (4.1)
```

The integer median minimizes the sum, and the exact identity

```text
min_(k in Z) sum_(n=1)^L |n-k|=floor(L^2/4)         (4.2)
```

proves (0.5).  This is not merely a bad choice of common denominator.  It is
the total positive-plus-negative volume change of the labelled blocks.  A
formal cancellation of the signed determinant when the exponents are
centered does not identify the expanding and contracting integral lattices;
that identification would itself be the missing once-paid determinant-line
theorem.

At `q=A+1=N^(6/5+o(1))` and `B=N^(3/5+o(1))`, even
`floor(L^2/4)=1` gives exponent `9/5`, exceeding `u` by `9/20`.  With all
real Roy levels it is larger still.  Replicating rows according to integer
weights has the same ownership problem and additionally explodes the target
rank.

## 5. Correct next interface

The finite evidence narrows the live target to the following disjunction.

```text
ProjectivePowerWeightedFrame:
  prove (1.1) with weights (0.1), and prove that the weighted slope/Gram
  argument uses only their projective height O(BL), without realizing D as
  a rational block map;

or

OncePaidPowerWeightDeterminantLine:
  realize the expanding and contracting level blocks on one common
  determinant line so that (4.1) is cancelled by an actual integral
  isomorphism, with all finite indices and dual norms retained.
```

Until one branch is proved, the power rule is a useful analytic candidate,
not a completed `LabelCompatiblePeriodScaling` provider.

## 6. Reproduction

Run:

```powershell
python computations/check_t4_label_compatible_power_weight_scaling.py
```

The checker reconstructs the normalized return maps, proves all six strict
Loewner inequalities by exact rational principal minors, and verifies the
projective-height and median determinant formulas.
