# T4 interior six-term theta/CommonRoy budget audit

Date: 2026-11-27

## 0. Verdict

Consider the boundary-tempered interior family

```text
P_(a,b)=16a X^p+bX^q-X^v0-X^v1+X^v2-X^v3
```

from `T4-SIXTERM-INTERIOR-TEMPERED-GAUSS-MANIN-AUDIT.md`.  Its two
strict-interior coefficient directions have circuit comparison

```text
M=[-2  1]
  [ 1  3],                 det M=-7,  SNF(M)=(1,7).       (0.1)
```

At `(a,b)=(2,3)` the exact constant-term certificate proves that the
coefficient-log Mahler Hessian is SPD.  In the label coordinates
`(s,t)`, where `(a,b)=(2^s,3^t)`, its eigenvalues are

```text
lambda_min = 7.6747237698212e-9,
lambda_max = 9.007505981083e-3.                          (0.2)
```

This is a genuine rank-two positive form, but it is a severe contraction,
not a strict terminal gain.

There are two different conclusions.

1. **Conditional theta survival is exponent-compatible.**  With the current
   Roy tuple and depth `r=N^(33/50+o(1))`, the candidate's fixed index,
   fixed coefficient height and a linear-in-order Gauss--Manin denominator
   are subcritical.  Even a cumulative `O(r^2)` determinant charge is below
   `N^(27/20)` by the narrow exponent margin `3/100`.  Thus the candidate
   does not destroy the existing conditional endpoint-rank window.
2. **No strict CommonRoy surplus follows.**  The positive form is not
   identified with a height on the actual rank-one certificate.  Direct
   Mahler height has exactly the coefficient-height slope.  Integral
   coordinate scaling pays its determinant in the comparison lattice;
   repeated copies either keep the least eigenvalue unchanged or scale the
   support cost by the same factor.  Formal Euler jets are therefore not a
   simulated-multiplicity theorem.

The strongest honest status is

```text
INTERIOR_SIXTERM_THETA_EXPONENT_WINDOW: CONDITIONALLY_COMPATIBLE
INTERIOR_SIXTERM_STRICT_COMMONROY_GAIN: NOT_PROVED
COORDINATE_SCALING_FREE_GAIN: FALSE
REPEATED_JET_FREE_GAIN: FALSE
ACTUAL_INDEPENDENT_THETA_SYMBOLS: OPEN
SAME_CERTIFICATE_HEIGHT_EVALUATION_BRIDGE: OPEN
GATE_I / SCHANUEL: OPEN
```

## 1. Exact positive-form input

Let `H_30=(h_ij)` be the rational partial sum through constant-term order
30 in the variables `(log a,log b)`.  At `(2,3)` it is

```text
h11 = 4108965343415775182232405526474697903397207
      /356811923176489970264571492362373784095686656,
h12 = -2054475352572658425992730315690844734991911
      /356811923176489970264571492362373784095686656,
h22 = 2054475421069397429089471356546967927936221
      /713623846352979940529142984724747568191373312.
```

Every entry of the infinite Hessian differs from the corresponding entry by
at most

```text
E_30 = 61690174375624710386481712513
       /446014903970612462830714365452967230119608320000.
```

Exact rational arithmetic gives

```text
min(h11,h22)-E_30 > 0,
(h11-E_30)(h22-E_30)-(|h12|+E_30)^2
  = 1.1921406176180647e-10... > 0.                    (1.1)
```

The decimal in (1.1) only displays an exact positive rational number.  Thus
the interval Sylvester test, not floating-point diagonalization, proves SPD.
Conjugating by `diag(log 2,log 3)` gives (0.2).  Numerically,

```text
det H_label = 6.91301202598e-11,
sqrt(det H_label) = 8.31445249309e-6.                  (1.2)
```

The second direction first appears at constant-term order seven.  This
matches the normalized tetrahedron volume and circuit index.  It explains
the very small eigenvalue, but does not turn order seven into seven units of
arithmetic multiplicity.

## 2. Fixed arithmetic costs

At the target the coefficient vector is

```text
(-1,-1,1,-1,32,3),
```

so its projective coefficient height is

```text
h_coeff=log 32=5 log 2=3.4657359027997....             (2.1)
```

The primitive toric discriminant is

```text
Delta=9025567713591
     =3*11*13*1249*16844371,
log Delta=29.8310825227221....                          (2.2)
```

The auxiliary-prime part alone has logarithm
`28.732470234054...`.  No class-specific cancellation of these primes is
known.  The rational facet residues vanish by Steinberg, but the integral
boundary statement leaves possible root-of-unity, hence 2-primary, torsion.
Its exact order under iterated Gauss--Manin transport is not supplied.

Accordingly the following are costs, not gains:

```text
circuit comparison:          log 7 per independent integral comparison;
coefficient height:          log 32 at the fixed target;
Gauss--Manin bad locus:       primes dividing Delta;
integral boundary repair:    an unquantified 2-primary factor.
```

## 3. Roy exponent budget

Use the current tuple

```text
(t0,t1,s0,s1,u)=(6/5,3/5,32/25,33/50,27/20),
rho=33/50,
c_short=2u-1=17/10.                                    (3.1)
```

If `ActualThetaJetEndpointRank` supplies genuinely independent completed
symbols through depth `r=N^(rho+o(1))`, the lifted rank exponent is

```text
min(t0+t1,t0+rho)=min(9/5,93/50)=9/5
                  >17/10                               (3.2)
```

with margin `1/10`.  Hence the elementary survival lemma can force small
endpoint images conditionally, exactly as in the general theta survival
audit.

For this candidate the fixed per-level charges have exponent `rho`:

```text
r(log 7+log 32+O(log Delta))=N^(33/50+o(1))=o(N^u).
```

A regular-singular Gauss--Manin connection normally gives a denominator of
the form `Delta^(O(k))` at derivative order `k`.  If this specific family
is proved to satisfy that bound, then

```text
maximum order-r row cost:       O(r log Delta),
cumulative wedge cost:          O(r^2 log Delta),
2rho=33/25 < u=27/20,           margin 3/100.           (3.3)
```

Equation (3.3) is conditional: the present discriminant computation locates
the possible denominators but does not prove the required integral
Gauss--Manin lattice estimate.  It is also narrow.  Paying the cumulative
`r^2` cost independently on all `N^t0` curve sections would have exponent

```text
t0+2rho=63/25 > 27/20,                                  (3.4)
```

and is impossible.  A valid construction must use a based cancellation,
a maximum-column estimate, or a sparse returned packet; it cannot charge a
full jet determinant once per Roy source block.

## 4. Why coordinate scaling is not gain

Let `S` be any nonsingular integral `2 x 2` change of label coordinates.
Then

```text
H_S=S^T H_label S,
det H_S=(det S)^2 det H_label,
lambda_min(H_S)<=|det S| sqrt(det H_label).             (4.1)
```

If the primitive circuit comparison (0.1) is retained, its index after this
change is `7|det S|`.  Under the ordinary integral return contract

```text
C_return^2 >= 7|det S|,                                 (4.2)
```

(1.2) and (4.1) give

```text
lambda_min(H_S)/C_return^2
 <=sqrt(det H_label)/7
 =1.18777892758e-6... <1.                               (4.3)
```

Thus an integral dilation can make the displayed entries large, but only by
making the comparison lattice at least proportionally nonprimitive.  A real
whitening matrix has the same issue in denominator/covolume form.  This is a
conditional no-go for the standard index-charged return, not a no-go for an
as-yet-unknown independently normalized arithmetic height.

## 5. Why repetition is not multiplicity

There are three distinct operations.

1. Repeating the same endpoint as a direct sum gives `H_label direct-sum
   ... direct-sum H_label`.  Its least eigenvalue remains (0.2), while its
   determinant volume is multiplied by `sqrt(det H_label)<1` per copy.
2. Adding `k` identical observations on the same rank-two space gives
   `kH_label`.  The least eigenvalue is multiplied by `k`, but the additive
   support/height and comparison return are also multiplied by `k`; the
   normalized ratio is unchanged.
3. Distinct divided-Hasse levels can be genuine only if their completed
   associated-graded symbols are independent after saturation.  This is the
   open prefix-minor theorem `ActualThetaJetEndpointRank`.  Formal existence
   of the Euler operators does not prove it.

The current CommonRoy evaluation is rank one.  Its second exterior power is
zero.  Therefore even a genuine rank-two Mahler form cannot be returned by
silently replacing the actual scalar certificate with its exterior square.
One needs a based rank-two intermediate consumer together with an exact
descent to the same nonzero scalar certificate.

The universal extraction audit gives a parallel warning.  A complete
moment block has quadratic determinant valuation, but its Smith index owns
the same valuation.  At the present depth even that raw one-block scale has
power `2rho=33/25<u`; adding enough blocks to reach `N^u` requires block
exponent at least `3/100`, after which the exact Smith correction still
leaves zero guaranteed gain.

## 6. Direct Mahler height supplies no rebate

For every six-term Laurent polynomial,

```text
log H(P)-4log2 <= m(P) <= log H(P)+log6.                (6.1)
```

Consequently arithmetic rays obtained by replacing the two coefficients by
large powers have

```text
m(P_N)=log H(P_N)+O(1).                                 (6.2)
```

The local SPD Hessian is compatible with (6.2): a bounded smooth transition
can have positive curvature while the global recession function is
piecewise linear.  Hence coefficient scaling, repeated circuit copies and
direct Mahler measure provide zero asymptotic height rebate.  A viable use
of (1.1) must identify it with a different, canonically normalized higher
height.

## 7. Minimum missing interface

The smallest interface that could turn this candidate into a CommonRoy
supplier is the following single-object record.

```text
InteriorSixTermThetaCommonRoyBridge

ITR1  one integral self-dual realization of the coordinate-symbol family,
      with its proved rank-two Gauss--Manin derivative;
ITR2  an integral comparison from the label lattice, with exact index 7
      (or a proved replacement index), boundary torsion and GM denominators;
ITR3  a canonical all-place height q_L whose archimedean restriction is
      bounded below by the exact Hessian interval (1.1);
ITR4  an order-k integral GM/Hasse lattice with denominator and numerator
      height O(k log Delta+k log(k+2));
ITR5  primitive prefix minors for the completed theta symbols, with rank
      c min(L,(h+1)R_curve) and all Smith/angle costs declared;
ITR6  preservation of the same Roy-small analytic family at every level;
ITR7  a based map to the actual CommonRoy certificate C_N^cert and an exact
      evaluation identity on its distinguished primitive class q_N;
ITR8  a normalized separation inequality after index 7, boundary, GM,
      coefficient-height, Smith and extraction costs are each paid once;
ITR9  the remaining exponent in ITR8 is strictly positive at scale N^u.
```

The rank-two derivative audit now supplies the rational/complex part of ITR1.
The symmetric-power audit also supplies the all-order top-layer principal
symbol and its Smith factors `(168^j)_(j=0..h)`, with quadratic index inside
the exponent window.  The present candidate supplies the geometric input to ITR2, the
archimedean SPD interval that ITR3 would have to dominate, and integral
formal coefficient Euler jets.  It does not yet supply the integral
self-dual realization in ITR1 or ITR3--ITR9.  In particular, positivity alone does not imply the normalized
period/evaluation angle required by the CommonRoy consumer.

## 8. Status and reproduction

```text
CIRCUIT_MATRIX_SNF: (1,7)
TARGET_LABEL_HESSIAN: EXACTLY_CERTIFIED_SPD
TARGET_LABEL_LAMBDA_MIN: 7.6747237698212e-9
TARGET_PROJECTIVE_COEFFICIENT_HEIGHT: log(32)
TARGET_GM_DISCRIMINANT: 9025567713591
FIXED_PER_LEVEL_COST_EXPONENT: 33/50 < 27/20
CONDITIONAL_CUMULATIVE_GM_EXPONENT: 33/25 < 27/20
ALL_CURVE_BLOCK_CUMULATIVE_GM_EXPONENT: 63/25 > 27/20
CONDITIONAL_THETA_SURVIVAL_RANK_MARGIN: 1/10
DIRECT_MAHLER_SLOPE_REBATE: 0
INDEX_CHARGED_COORDINATE_SCALING_STRICT_GAIN: IMPOSSIBLE
REPEATED_IDENTICAL_JET_MULTIPLICITY: FALSE
ACTUAL_THETA_JET_ENDPOINT_RANK: OPEN
INTERIOR_SIXTERM_THETA_COMMONROY_BRIDGE: OPEN
SCHANUEL_PROVED: FALSE
```

Run

```powershell
python computations/check_t4_sixterm_interior_theta_commonroy_budget.py
```

The checker reuses the exact constant-term recurrence, verifies the rational
SPD interval, circuit Smith data, target arithmetic costs, all exponent
comparisons, the determinant law under coordinate changes, repetition
diagnostics and the report's theorem/open boundaries.
