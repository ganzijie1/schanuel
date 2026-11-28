# T4 six-term `A=8` Levi/curvature separation audit

## 0. Verdict

The optimized nonpyramidal family removes the old Jensen weight drop, but it
does not turn its positive real Mahler Hessian into a positive complex
curvature.  In the chamber

```text
|A| > |b|+4,
```

the Mahler measure is the real part of a holomorphic constant-term function
of `u=log A` and `v=log b`.  Therefore

```text
partial dbar-partial m = 0.
```

At the real point `(A,b)=(8,3)`, the exactly certified real two-variable
Hessian `H` occurs inside the four-real-variable Hessian as

```text
diag(H,-H).
```

It cannot itself be the curvature matrix of a positive Hermitian
biextension metric.  A separate higher height may still have an
archimedean form bounded below by `H`, but that requires a new comparison
theorem and cannot be inferred from the Mahler calculation.

```text
A8_REAL_SLICE_HESSIAN: SPD
A8_COMPLEX_LEVI_FORM: ZERO
A8_FULL_REAL_SIGNATURE: (2,2)
MAHLER_HESSIAN_EQUALS_POSITIVE_BIEXTENSION_CURVATURE: FALSE
INDEPENDENT_HIGHER_HEIGHT_COMPARISON: NOT_SUPPLIED
SCHANUEL_PROVED: FALSE
```

## 1. Holomorphic constant-term branch

Write

```text
P = A Z + R_b(X,Y,Z),
R_b = bYZ^2 - 1 - XY^4Z^7 + X^-1 - Y^-1.
```

On the unit three-torus,

```text
|R_b| <= |b|+4.
```

Hence in the displayed chamber `P/(AZ)=1+R_b/(AZ)` stays in the open unit
disc around one.  The logarithmic series converges normally and its torus
constant term defines a holomorphic function

```text
F(u,v)=u + CT log(1+R_(exp v)/(exp u Z)).
```

The harmless `log Z` term has zero real torus average.  Thus

```text
m(P)=Re F(u,v).
```

At `(8,3)`, the strict chamber margin is `8-7=1`; normal convergence also
holds on a smaller complex neighborhood, so differentiating the series is
legitimate.

## 2. Exact Hessian type

For a holomorphic function with real Taylor coefficients at a real point,
write `u=x+iy`, `v=s+it`.  If its Hessian in `(x,s)` is `H`, the
Cauchy--Riemann equations give

```text
Hess_(x,s,y,t) Re F = diag(H,-H)
```

after ordering the real and imaginary blocks.  Mixed block entries vanish
at the real point.  Since the `A=8` audit proves `H` positive definite, the
full real Hessian has two positive and two negative eigenvalues.  Meanwhile
every entry `partial_i partial_bar_j Re F` is zero.

This conclusion is independent of the old pyramid/Jensen issue.  It applies
to the genuinely three-dimensional support because it uses only the
zero-free dominant-monomial chamber.

## 3. Consequence for the terminal height

The curvature of a Hermitian line metric is a `(1,1)` form.  Identifying it
with the nonzero real-slice Hessian would force the same matrix to have both
zero and nonzero Levi form, which is impossible.  The ordinary
weight-minus-one biextension curvature theorem is already mistyped for the
weight-minus-four coordinate-symbol extension; the Levi calculation gives
an additional analytic obstruction even before that weight issue.

The remaining viable claim is weaker and genuinely new:

```text
there exists an independently normalized all-place higher height h,
whose real-label Hessian q_h satisfies q_h >= c H for an explicit c>0.
```

Such an inequality must be proved from the four-step self-dual arithmetic
object and must pay every finite-place and index cost.  The identity
`h=m(P)` and any direct curvature interpretation of `H` are unavailable.

Run:

```text
python computations/check_t4_sixterm_a8_levi_curvature_separation.py
```

