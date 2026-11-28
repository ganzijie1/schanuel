# CDT arithmetic-holonomy adaptation audit for `log(2)log(3)`

## 0. Scope and result

This note tests the 2024 Calegari--Dimitrov--Tang (CDT) Section 14
Apery-limit/arithmetic-holonomy construction, including the non-univalent
ramified-map improvement used in the 21 November 2026 paper *Products of two
logarithms and arithmetic holonomy bounds*.

It does not prove the irrationality of `log(2)log(3)`.  It establishes two
more limited conclusions.

1. The direct `(a,b)=(3,2)` CDT auxiliary has an exact arithmetic/analytic
   mismatch.  Its sharp product-series denominator exponent is `4`, the full
   17-function threshold is

   ```text
   tau = 1032659/242760 = 4.2538268248...,
   ```

   while two unavoidable non-overconvergent punctures give the certified
   elementary upper bound

   ```text
   log conformal_radius <= 1.4598839219... .
   ```

2. The 2026 even-ramification technique does not remove those punctures.  Its
   source system has reflection exponent `1/2`; the CDT `R4` points instead
   have exponents `0,0,1,2` and nontrivial logarithmic, infinite-order
   unipotent monodromy.

A high-root construction does put the principal embedding inside the new
`3e-6` near-diagonal window, but ordinary rational trace descent introduces
non-principal logarithmic punctures at bounded distance.  Thus it is a real
candidate construction, but not a successful use of the existing CDT
single-disc template.

## 1. Exact direct specialization

CDT define

```text
eta(c) = (1/2) log((c+1)/(c-1)).
```

Consequently

```text
eta(3) = (1/2)log(2),
eta(2) = (1/2)log(3),
eta(3)eta(2) = (1/4)log(2)log(3).
```

So a hypothetical rationality relation for the target produces exactly the
unlikely Hadamard-product function required by Section 14.  The target is not
lost at the period-encoding step.

The published theorem, however, uses odd parameters `a=2m+1`, `b=2n+1` with
`m,n` integral and very near each other.  Here `m=1`, `n=1/2`, and

```text
|a/b-1| = 1/2.
```

Thus the near-diagonal geometry and the odd-integral coefficient lattice both
fail at the direct pair.

## 2. Exact denominator and conformal bottleneck

For `(3,2)`, symmetrization by `x -> x/(x-1)` and the coordinate
`y=x^2/(x-1)` produce the four genuine values

```text
-1.1399202785..., -0.0022153452..., 4.3419613074..., 22.8001743164....
```

Only the second value is filled by the hypothetical period relation.  Scaling
`y` by `4` clears the even-parameter exponential coefficient factor.  Two
remaining punctures are then

```text
alpha = -0.2849800696..., beta = 1.0854903268....
```

Agard's elliptic-integral formula for the conformal radius of
`C\{alpha,beta}` at zero gives

```text
t = -alpha/(beta-alpha),
R = (beta-alpha)(8/pi)K(t)K(1-t)t(1-t),
log R = 0.7615330030... .
```

The elementary estimate `K(t)K(1-t)` used in the earlier audit gives the
weaker but convenient certified inequality

```text
R <= pi(beta-alpha) = 4.3054597296...,
log R <= 1.4598839219....
```

Both bounds apply to every disc map avoiding the two points, not only to
CDT's original modular leaf.

The denominator loss is also sharp.  If `g_n` is the symmetrized product-only
coefficient, then for every odd prime `p>3`, at `n=(p+1)/2`,

```text
p^2 4^n g_n = 48(-1)^n (mod p).
```

Hence the common denominator through order `N` contains the square of every
prime up to `2N-1` and has exponential rate exactly `4`.  The complete
17-function cap is larger:

```text
tau = 1136/289 + 78419/242760
    = 1032659/242760
    = 4.2538268248....
```

Therefore neither a finer denominator estimate nor a better disc map within
the same punctured domain can close the inequality.

## 3. Why the 2026 ramified-map improvement does not transfer

The November 2026 paper crosses singularities of its order-34 Lysov operator
because every local solution has the form

```text
h0(t) + c t^(1/2) h1(t).
```

After an even pullback `t=z^2 g(z)`, this is single-valued.  The local
monodromy is a reflection and has order two.

For the CDT operator

```text
L = c4 D^4 + c3 D^3 + ...,
c4 = (y-4)^2 y^3 R4 R10,
c3/c4 = d/dy log((y-4)^3 y^5 R4^3/R10).
```

At a simple root `alpha` of `R4`, the residue of `c3/c4` is `3`.  The
indicial roots are therefore

```text
0, 1, 2, 3-3 = 0.
```

The repeated zero is genuinely logarithmic.  This can also be seen before
writing the differential equation: a Hadamard product of the two square-root
branches has coefficients asymptotic to `C alpha^(-n)/n`, hence a nonzero
`-C log(1-y/alpha)` local term.  At an adjacent cusp the coefficient cannot
vanish together with the primary one; the finite-difference/monodromy
calculation in `MONODROMY-ISOLATION.md` proves this inside the entire existing
Hadamard tensor space.

On the logarithmic two-dimensional block,

```text
T = I+N,  N^2=0, N != 0,
T^e = I+eN != I
```

for every positive ramification index `e`.  In particular, an even pullback
does not make the branch meromorphic.  This closes the apparent escape opened
by the 2026 non-univalent-map construction.

## 4. A genuine high-root candidate and its trace obstruction

For positive integers `r,s`, put

```text
a_r = coth(log(2)/(2r)),
b_s = coth(log(3)/(2s)).
```

Then

```text
eta(a_r)eta(b_s) = log(2)log(3)/(4rs),
(a_r+1)^r = 2(a_r-1)^r,
(b_s+1)^s = 3(b_s-1)^s.
```

Thus these are algebraic Apery parameters that still encode the target.
Continued-fraction approximants to `log(2)/log(3)` make `a_r/b_s` arbitrarily
close to one.  For example

```text
(r,s) = (2660,4216),
|a_r/b_s-1| = 5.97529089...e-8 < 3e-6.
```

This repairs the principal-embedding geometry.  It does not repair rational
descent.  Since both degrees are divisible by four, the full rational
conjugate symmetrization over the finite algebra generated by the two radical
equations contains the component

```text
2^(1/r) -> i 2^(1/r),
3^(1/s) -> -3^(1/s).
```

At those embeddings two `R4` values are numerically

```text
-0.1213203298... + 0.0000651454... i,
 4.1213203213... + 0.0000651454... i.
```

The conjugate connection product is

```text
-1.2337005331... + 0.0003069905... i,
```

whereas the principal product is the positive real number
`1.6975699680...e-8`.  Thus the assumed principal rational relation does not
fill these conjugate cusps.

Their two-puncture conformal radius has

```text
log R = 0.411846...,
```

before the factor-`4` coefficient-clearing scale.  The points converge to
fixed finite limits as `r,s` grow.  They are logarithmic rather than reflection
points.

There is also an earlier algebraic gate: CDT prove the order-four operator and
the 17-function independence for rational odd-integral `a,b`.  An algebraic
parameter version over the radical compositum, including its determinant and
denominator lattice, is not supplied by the published theorem.  The trace
test here is therefore an obstruction even after optimistically granting that
extension, not an invocation of an already available theorem.

Taking the full trace (equivalently, summing over both radical conjugate sets)
is the most direct way to recover a rational-coefficient unlikely function.
A singularity belonging to one conjugate summand cannot
cancel unless another summand has the same singular point and opposite local
log coefficient.  For the displayed embeddings the points are isolated
generically, and the principal rational product relation does not cancel their
conjugate connection constants.  Hence trace descent restores these punctures
and destroys the near-diagonal conformal gain.

This is a template-level obstruction, not a theorem excluding every
number-field holonomy argument.  A successful high-root proof would need a
new place-asymmetric slope theorem or a local system whose conjugate logarithmic
charges cancel while the principal target charge survives.

The calculation does not claim that every possible subfield descent must
contain precisely the displayed pair.  Proving that stronger assertion would
require an exact Kummer-field intersection and trace-multiplicity audit.  The
conclusion here is only that the canonical full conjugate trace, which is the
available unconditional rational descent, fails.

## 5. Hermite--Pade alternatives

The 2026 Lysov family at parameter `q` controls

```text
theta_q = log(1+1/q) log(1-1/q).
```

At `q=2`,

```text
theta_2 = log(2)^2 - log(2)log(3),
```

not `log(2)log(3)` alone.  At `q=3`,

```text
theta_3 = 2log(2)^2 - 3log(2)log(3) + log(3)^2.
```

Even hypothetical irrationality of both values would not isolate the mixed
product.  A useful Hermite--Pade replacement must therefore produce either a
three-quadratic-form independence theorem for
`log(2)^2,log(2)log(3),log(3)^2`, or a functional relation cancelling both
square terms.  The current one-parameter Lysov system supplies neither.

## 6. Machine-readable status

```text
DIRECT_APERY_PARAMETERS: (3,2)
DIRECT_PERIOD_ENCODING: EXACT
DIRECT_NEAR_DIAGONAL_CONDITION: FALSE
DIRECT_DENOMINATOR_EXPONENT: 4
CDT_17_FUNCTION_TAU: 1032659/242760
DIRECT_TWO_PUNCTURE_LOG_RADIUS: 0.7615330030...
DIRECT_ELEMENTARY_LOG_RADIUS_UPPER: 1.4598839219...
R4_LOCAL_EXPONENTS: (0,0,1,2)
R4_MONODROMY_TYPE: NONTRIVIAL_UNIPOTENT_LOGARITHMIC
FINITE_EVEN_RAMIFICATION_KILLS_R4_MONODROMY: FALSE
HIGH_ROOT_PRINCIPAL_NEAR_DIAGONAL_CONDITION: TRUE
HIGH_ROOT_STANDARD_RATIONAL_TRACE_TEMPLATE: FAILED
NEW_PLACE_ASYMMETRIC_OR_CHARGE_CANCELLING_LOCAL_SYSTEM: OPEN
LOG2_LOG3_IRRATIONALITY_PROVED: FALSE
SCHANUEL_PROVED: FALSE
```

## 7. Reproduction and sources

Run

```text
python computations/check_t4_cdt_log2_log3_adaptation.py
```

Primary sources:

- F. Calegari, V. Dimitrov, Y. Tang, *The linear independence of `1`,
  `zeta(2)`, and `L(2,chi_-3)`*, Section 14,
  https://arxiv.org/abs/2408.15403
- F. Calegari, V. Dimitrov, Y. Tang, *Arithmetic holonomy bounds and
  effective Diophantine approximation*,
  https://arxiv.org/abs/2510.04156
- S. Krisman, *Products of two logarithms and arithmetic holonomy bounds*,
  repository version 2 dated 21 November 2026,
  https://github.com/telaviv/log-products-irrationality

Companion local audits:

- `T4-LOG2-LOG3-PRODUCT-STATUS-AUDIT.md`
- `CDT-LOG2-LOG3.md`
- `CDT-APERY-HADAMARD-TARGET-NOGO.md`
- `DENOMINATOR-LOWER-BOUND.md`
- `MONODROMY-ISOLATION.md`
