# Short Bezout and prescribed affine-coset literature audit

Date: 2026-11-28

```text
SHORT_BEZOUT_GENERIC_O_S2_HEIGHT:                    NOT_FOUND
BANASZCZYK_REDUCES_TO_DUAL_MINIMUM:                  EXACT_INTERFACE
BOMBIERI_VAALER_PRESCRIBED_ENDPOINT:                 NOT_PROVIDED
ARITHMETIC_NULLSTELLENSATZ_UNIT_ENDPOINT:             NO_DIRECT_GAIN
VESELOV_AFFINE_BOUND:                                VALID_BUT_SUPERCRITICAL
SMITH_MULTIPLIER_DESIGNATED_COLUMN:                  UNCONTROLLED
NEW_STRUCTURED_MARKED_COSET_THEOREM:                 REQUIRED
```

## 1. Exact target and audit criterion

Write the endpoint equations as

```text
A_s c=-b_s,       n=s^2,       m=N=floor(s^2/2),
Lambda_s=ker_Z(A_s),       C_s=c_0+Lambda_s.
```

The already proved grade-one statement says only that `C_s` is nonempty.
The required metric statement is

```text
min_(c in C_s) log ||c||_infinity=o(s^2).             (1.1)
```

A result was counted as directly applicable only if it controls a prescribed
integral translate, not merely a nonzero vector in `Lambda_s`, a rational
solution, or a relation whose endpoint is an unspecified nonzero integer.
Six primary sources were retained.

## 2. Results that genuinely see an affine translate

### 2.1 Banaszczyk: covering radius versus the dual minimum

W. Banaszczyk, *New bounds in some transference theorems in the geometry of
numbers*, Math. Ann. 296 (1993), 625--635,
https://doi.org/10.1007/BF01445125.

Theorem 2.2 gives, for a rank-`r` Euclidean lattice,

```text
mu(Lambda) lambda_1(Lambda^*) <= r/2.                 (2.1)
```

Let `c_R` be the minimum-norm real solution of `A_s c=-b_s`.  It is
orthogonal to `span_R Lambda_s`; the remaining component is a translate in
that span.  Hence (2.1) applies literally to the rounding component and gives

```text
min_(c in C_s)||c||_2
 <= ||c_R||_2+r/(2 lambda_1(Lambda_s^*)).             (2.2)
```

This is the cleanest surviving interface.  It would prove (1.1) if the real
term were subcritical and one could show

```text
-log lambda_1(Lambda_s^*)=o(s^2).                    (2.3)
```

But primitivity/grade one gives no such lower bound.  In the active problem
the short dual directions are precisely the normalized jet/projector and
Christoffel-phase objects already identified by the endpoint dual scans.
Thus (2.1) relocates the bottleneck to a structured dual-minimum theorem; it
does not remove it.  Replacing `1/2` by a better constant cannot affect the
quadratic logarithmic scale.

### 2.2 Veselov: a maximum-minor bound for a feasible affine system

S. I. Veselov, *Bounds for solution of linear diophantine equations*,
arXiv:0806.4966, https://arxiv.org/abs/0806.4966.

For full-row-rank `A`, if `Ax=b` has a nonnegative integral solution and `d`
is the largest absolute maximal minor of `(A|b)`, Veselov proves that it has
one with every coordinate at most `d`.  A signed feasible system can be
written

```text
[A_s|-A_s](x^+,x^-)=-b_s,       x^+,x^- >=0,         (2.4)
```

so the theorem gives a genuine endpoint-one affine representative with
`||x^+-x^-||_infinity<=d`.

The bound is nevertheless supercritical.  Hadamard gives

```text
log d <= m(log ||A_s||_infinity + (1/2)log m)+O(1).  (2.5)
```

Even an optimistically normalized matrix with polynomial-size entries gives
`O(s^2 log s)`, not `o(s^2)`; raw exponential-jet coordinates are much worse.
The theorem uses the largest minor and cannot see the marked-minor content
cancellation or the Newton-log recurrence.

### 2.3 Fukshansky: translated-cube lattice counting

L. Fukshansky, *Siegel's lemma with additional conditions*,
arXiv:math/0409375, https://arxiv.org/abs/math/0409375.

Lemma 2.1 counts points in every translated cube `Lambda cap (C_R+z)`.  For an
integral full-rank lattice with triangular diagonal entries at least one, its
lower bound becomes positive only at the generic scale

```text
R > max(det(Lambda)/2,1/2).                           (2.6)
```

For the lower-rank kernel one may first take an injective coordinate
projection of `span_R Lambda_s` to `r` coordinates and apply the lemma to the
projected integral lattice.  This is an honest prescribed-translate argument,
but it pays the projected determinant and then the norm of the inverse lift;
it is no better than total-covolume/basis control.  No available estimate
makes that combined cost `exp(o(s^2))`.  The paper's main Theorem 1.2, which
finds a small point outside a union of proper subspaces, can ensure an endpoint
is nonzero; it cannot prescribe endpoint `1`.  Hence neither form closes
(1.1).

## 3. Results that control the wrong object

### 3.1 Bombieri--Vaaler in computable form: homogeneous kernel only

J. Zhang and Q. Cheng, *An Efficient Version of the Bombieri-Vaaler Lemma*,
arXiv:1707.05941, https://arxiv.org/abs/1707.05941.

Theorems 1.3--1.4 restate the Bombieri--Vaaler bound: for a full-row-rank
integer matrix, the homogeneous kernel contains one, and indeed a full set,
of small independent integer vectors; the product bound divides the Gram
determinant by the gcd of maximal minors.  Their reformulation makes this
bound computable without enumerating all minors.

Applied to `[A_s|b_s]`, it produces short relations, but their last coordinate
may be `0` or an integer `d!=+/-1`.  Grade one says the set of last coordinates
has gcd one; it does not say that one of the individually short basis vectors
has last coordinate one, nor bound the Bezout coefficients combining their
last coordinates.  This is exactly the distinction between homogeneous
Siegel and the prescribed affine fiber.  The paper therefore supplies useful
kernel bases but no implication toward (1.1) without a new marked Bezout
lemma.

### 3.2 Krick--Pardo--Sombra: arithmetic Nullstellensatz

T. Krick, L. M. Pardo and M. Sombra, *Sharp estimates for the arithmetic
Nullstellensatz*, arXiv:math/9911094,
https://arxiv.org/abs/math/9911094.

For integer polynomials of degree at most `d`, height at most `h`, and no
common affine zero, their main theorem constructs

```text
a=g_1 f_1+...+g_t f_t,       a in Z\{0},              (3.1)
```

with degree `O(n d^n)` and logarithmic height
`O(n(n+1)d^n(h+n log(n+1)d))`; Corollary 3.4 displays the constants in the
complete-intersection reduction.

This does not directly construct the prescribed integer `a=1`.  If the
marked cofactor ideal is first reduced to a unit ideal of integer constants,
(3.1) degenerates to an extended-gcd problem and its height is still charged
to the cofactor/minor height.  In the endpoint matrix that generic height is
already at least critical after Hadamard.  The sparse/intrinsic variants can
reduce degree dependence, but they contain no theorem exploiting the
prime-adaptive Newton-log transition or bounding a designated unit-ideal
Bezout vector by `exp(o(s^2))`.

### 3.3 Birmpilis--Labahn--Storjohann: Smith multipliers

G. Birmpilis, G. Labahn and A. Storjohann, *A fast algorithm for computing the
Smith normal form with multipliers for a nonsingular integer matrix*,
arXiv:2111.09949, https://arxiv.org/abs/2111.09949.

Lemma 50 constructs unimodular Smith multipliers with explicit column bounds.
Most columns are controlled by the corresponding invariant factors, while
one exceptional column carries a factor `|det A|+n`; Corollary 51 obtains a
small **average** column bitlength.  This is excellent for computing
saturation, but the endpoint-one lift is a designated column/functional.
Nothing in the theorem prevents that marked lift from being the exceptional
determinant-size column.  Rectangular reduction or partial linearization does
not change that logical issue.  Therefore fast effective saturation is not a
short marked saturation theorem.

## 4. Verdict and the exact missing theorem

No retained paper implies (1.1) from grade one plus the known size/rank data.
The two generic bounds that actually respect the affine label are:

```text
covering radius:  ||c_R||+r/(2 lambda_1(Lambda_s^*)),
maximum minors:   max |Delta_m([A_s|-A_s|-b_s])|.
```

Neither is `exp(o(s^2))` without a new structured estimate.  The literature
therefore identifies, rather than solves, the required theorem:

**Marked Newton-log affine Siegel lemma.**  For the prime-adaptive Kawashima
staircase, construct an endpoint-one vector whose size is controlled by the
*excess* local saturation/angle cost, not by the total determinant, largest
minor, or an unmarked homogeneous basis.  Equivalently, prove either a
phase-sensitive lower bound (2.3) in the relevant quotient metric or a short
local Bezout lift whose summed `p`-adic and Archimedean gluing cost is
`o(s^2)`.

This is genuinely stronger than all six results above.  Banaszczyk is the
best analytic interface; the Smith-multiplier paper is the best algorithmic
interface; neither supplies the missing marked estimate.

## 5. Reproduction

```powershell
python computations/check_t4_h3_short_bezout_affine_coset_literature.py
```

The checker is deliberately low-memory.  It verifies the source count,
primary-source URLs, verdict markers, and the elementary asymptotic
classification of the maximum-minor bound.  It performs no web scraping or
large matrix computation.
