# Half-quadratic height window: tool classification and missing inequalities

Date: 2026-11-28

## 0. Verdict

Put

```text
N=floor(s^2/2),
```

and let `H_min(s)` be the least infinity norm of an integral ordinary-jet
certificate with endpoint coefficient one.  The presently proved window is

```text
exp(Omega(s^(3/2))) <= H_min(s) <= exp(O(s^2)).      (0.1)
```

The tools considered here split into three classes.

```text
DIRECTLY_VALID:
  continuous Chebyshev + Markov lower test;
  prime-adapted residue interpolation + CRT/Bezout upper construction.

PROMISING_BUT_MISSING_ONE_NEW_INTERFACE:
  confluent discrete Chebyshev/Remez extremals;
  Sobolev-Christoffel kernels for the full jet functional;
  anchored adelic covering/slope inequalities for an affine primitive fiber.

NORM_OR_OWNERSHIP_MISMATCH:
  ordinary Christoffel functions using values only;
  Coppersmith--Rivlin used without a confluent extension;
  homogeneous Siegel/Bost bounds used without endpoint-coordinate control;
  integer-valued polynomial capacity used only prime by prime.
```

No new subquadratic certificate and no quadratic universal lower bound is
claimed.  The advance is a precise separation of the missing inequalities.

```text
CORRECT_LINF_CERTIFICATE_DUAL:                       PROVED
PREVIOUS_POINTWISE_LP_MEASURED_THE_WRONG_NORM:       PROVED
ORDINARY_COPPERSMITH_RIVLIN_DIRECTLY_APPLICABLE:     FALSE
ORDINARY_CHRISTOFFEL_DIRECTLY_CONTROLS_H_MIN:         FALSE
HOMOGENEOUS_BOST_SLOPE_FIXES_ENDPOINT_ONE:           FALSE
CONFLUENT_DISCRETE_REMEZ_IS_A_VALID_TARGET:           TRUE
ANCHORED_ADELIC_COVERING_IS_A_VALID_TARGET:           TRUE
LOG_H_MIN_OMEGA_S2:                                  OPEN
LOG_H_MIN_O_S2:                                      OPEN
SCHANUEL_PROVED:                                      FALSE
```

## 1. Exact norm duality

Let `A_s` be the `N` by `s^2` ordinary-jet matrix whose `(j,r)` column is

```text
((h)_r j^(h-r))_(0<=h<N),                            (1.1)
```

and let `b_s=(s^h)_(0<=h<N)`.  Over the reals define

```text
H_R(s)=min { ||c||_infinity : A_s c=-b_s }.          (1.2)
```

Finite-dimensional linear-programming duality gives

```text
H_R(s)=sup_(deg f<N)
       |f(s)| / sum_(0<=j,r<s)|f^(r)(j)|.            (1.3)
```

Indeed, the dual of the infinity norm is the one norm.  If the coefficient
vector of `f` in the divided monomial pairing is `y`, then

```text
<b_s,y>=f(s),       (A_s^T y)_(j,r)=f^(r)(j).        (1.4)
```

Because integral certificates form a subset of real certificates,

```text
H_min(s)>=H_R(s).                                   (1.5)
```

This corrects an important possible mismeasurement.  The program

```text
maximize f(s) subject to max_(j,r)|f^(r)(j)|<=1      (1.6)
```

computes the dual of the **minimum one norm** of a certificate, not the
minimum infinity norm in (1.2).  Numerical values from (1.6) therefore say
nothing decisive about (0.1) and are discarded.

A two-column toy case makes the distinction exact.  For `A=[1,1]` and
`b=1`,

```text
min_(c1+c2=1) max(|c1|,|c2|)=1/2,
max_(2|y|<=1)y=1/2,                                 (1.7)
```

whereas imposing `|y|<=1` gives one, the minimum one norm of `(c1,c2)`.

The first actual endpoint system also shows the separate integrality issue.
For `s=2`, `N=2`, the equations are

```text
c_(0,0)+c_(1,0)=-1,
c_(0,1)+c_(1,0)+c_(1,1)=-2.                        (1.8)
```

The second equation gives `H_R(2)>=2/3`, and equality is attained by

```text
(c_(0,0),c_(0,1),c_(1,0),c_(1,1))
 =(-1/3,-2/3,-2/3,-2/3).                           (1.9)
```

But the exact integral minimum is `H_min(2)=1`.  Thus even perfect knowledge
of the real extremal (2.6) does not remove the anchored affine-lattice step.

## 2. Lower-bound tools

### 2.1 Continuous Chebyshev: valid baseline

The polynomial

```text
T_(N-1)((2x-(s-1))/(s-1))                           (2.1)
```

combined with the higher Markov inequality gives

```text
log H_R(s)>=(1-o(1))s^(3/2).                        (2.2)
```

This is already recorded in the endpoint-height barrier audit.  Its scale
comes from extrapolating one unit beyond an interval of length `s`:

```text
N arcosh(1+2/(s-1)) ~ s^(3/2).                      (2.3)
```

### 2.2 Coppersmith--Rivlin: useful model, not a theorem for this matrix

Coppersmith and Rivlin prove that a degree-`d` polynomial bounded at `m+1`
equally spaced points can grow between the points on the scale

```text
exp(Theta(d^2/m))                                   (2.4)
```

in their range `d<=m`.  The present system has only `s` distinct nodes,
degree about `s^2/2`, and gains dimension through derivatives.  Thus neither
the hypothesis `d<=m` nor the value-only sampling norm matches (1.3).

What is needed is a **confluent Coppersmith--Rivlin theorem** for the sampling
operator

```text
S_s f=(f^(r)(j))_(0<=j,r<s).                        (2.5)
```

The exact extremal quantity is

```text
R_s=sup_(deg f<N) |f(s)|/||S_s f||_1=H_R(s).        (2.6)
```

A sharp asymptotic theorem for `R_s` would settle the real part of the
height window.  In particular:

```text
log R_s>=c s^2               would prove Omega(s^2);
log R_s=O(s^(3/2) polylog s) would rule out that route. (2.7)
```

No source located in this audit proves (2.7) for ordinary derivatives of all
orders below `s` on an equispaced confluent grid.

### 2.3 Christoffel functions: only after Sobolev confluent conversion

Equip `P_<N` with the discrete Sobolev seminorm

```text
||f||_(S,2)^2=sum_(j,r)|f^(r)(j)|^2.                (2.8)
```

It is a norm because the total jet multiplicity is `s^2>N`.  Its
Christoffel kernel gives exactly

```text
K_s(s,s)^(1/2)=sup |f(s)|/||S_s f||_2.              (2.9)
```

Since `||v||_1<=s||v||_2` for `v` in `R^(s^2)`, an explicit extremizer in
(2.9) yields only

```text
R_s>=K_s(s,s)^(1/2)/s.                              (2.10)
```

Therefore a Sobolev-Christoffel estimate can improve (2.2), but an ordinary
Christoffel function based only on values has the wrong sampling operator.
The useful missing statement is a uniform asymptotic lower estimate for the
endpoint kernel of the full confluent Gram matrix, together with control of
the extremizer's one/two norm ratio.

### 2.4 Integer-valued polynomial capacity

Bhargava-style orderings and integer-valued polynomial capacities naturally
measure finite-place denominators.  They already explain why a different
residue ordering works at every prime.  They do not by themselves construct
a polynomial with a large archimedean quotient (2.6).  Their correct role is
in the upper construction, where a simultaneous ordering would have to avoid
paying all prime transition denominators at once.

## 3. Upper-bound tools

### 3.1 Why homogeneous Siegel and Bost slope estimates stop short

Homogeneous Siegel lemmas and Bost's slope method produce a small nonzero
vector in a kernel or a subspace.  Our target is the affine primitive fiber

```text
A_s c=-b_s,                                         (3.1)
```

equivalently a kernel vector of `[A_s b_s]` whose last coordinate is exactly
one.  Avoiding the hyperplane `x_last=0` proves only `x_last!=0`; dividing by
that coordinate usually destroys integrality.  Thus a slope estimate without
primitive-coordinate ownership does not improve the CRT height.

The appropriate new statement is an anchored adelic covering inequality.
Writing

```text
Lambda_s=ker_Z(A_s),
C_s={c in Z^(s^2): A_s c=-b_s},                     (3.2)
```

one needs a direct bound for the infinity covering radius of the particular
coset `C_s`, after imposing all local primitive conditions:

```text
min_(c in C_s)||c||_infinity
 <=exp(O(s^(3/2) polylog s)).                       (3.3)
```

This is inhomogeneous and adelic.  It is stronger than a small-vector theorem
for `Lambda_s` and more specific than a determinant bound.

### 3.2 Two viable invention targets

The remaining work can now be stated as two independent inequalities.

**CDR (confluent discrete Remez).** Determine, up to `exp(o(s^2))`,

```text
sup_(deg f<floor(s^2/2))
 |f(s)| / sum_(j,r<s)|f^(r)(j)|.                    (3.4)
```

This decides the universal real obstruction.

**AAC (anchored adelic covering).** Use the prime-local endpoint-one
solutions and the archimedean quotient geometry to bound the least integral
point in their common affine fiber by (3.3).  A valid proof must keep the
endpoint coordinate one throughout; a final division is not allowed.

The two targets interact through transference, but neither follows formally
from the other: CDR is a real dual norm, whereas AAC must also pay the finite
places and primitive affine anchoring.

## 4. Research routing

The tools are prioritized as follows.

```text
Priority A: derive the recurrence/Gram factorization of the full Sobolev
            confluent kernel and estimate its endpoint Christoffel value.

Priority B: formulate a confluent discrete Remez theorem using divided
            derivatives or Taylor blocks, then convert carefully back to
            ordinary derivatives (the factorial conversion is not free).

Priority C: seek an inhomogeneous adelic transference theorem for a fixed
            primitive coordinate, or prove one for this Pascal-Hermite matrix.

Deprioritize: ordinary value-only Christoffel kernels, unanchored homogeneous
              Siegel lemmas, and independent primewise bases followed by a
              generic denominator clearing.
```

## 5. Sources and reproduction

Primary and near-primary references used for routing:

- D. Coppersmith and T. J. Rivlin, *The Growth of Polynomials Bounded at
  Equally Spaced Points*, SIAM J. Math. Anal. 23 (1992), 970--983,
  https://doi.org/10.1137/0523054.
- Y. Yomdin, *Remez-Type Inequality for Discrete Sets*,
  https://arxiv.org/abs/0911.1937.
- Q. Niu, H. Zhang, and Y. Zhou, *Confluent Vandermonde with Arnoldi*,
  https://arxiv.org/abs/2207.01852.  This supplies a computational confluent
  orthogonalization framework, not the asymptotic inequality (3.4).
- E. Gaudron, *Pentes des fibres vectoriels adeliques sur un corps global*,
  https://arxiv.org/abs/math/0605408.
- E. Gaudron and G. Remond, *Minima, pentes et algebre tensorielle*,
  https://arxiv.org/abs/1109.2812.

Run

```powershell
python computations/check_t4_h3_height_window_tool_classification.py
```

The checker uses exact rational arithmetic only.  It verifies the norm-dual
toy model, the exact real `s=2` example, jet-pairing identities in small
cases, and the elementary
one/two-norm conversion.  It performs no optimization, HNF, Smith form,
lattice enumeration, or large matrix allocation.
