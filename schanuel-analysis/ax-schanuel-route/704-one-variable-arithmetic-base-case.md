# 704. Arithmetic base case and its exact limitation

## 1. One logarithm

Let `alpha` be a nonzero algebraic number and choose a logarithm `t` with
`exp(t)=alpha`.

If `t=0`, the one-variable Schanuel assertion is immediate. If `t!=0` and `t`
were algebraic, Lindemann--Weierstrass would imply that `exp(t)` is
transcendental, contradicting `alpha` algebraic. Hence

```text
t != 0 and exp(t) algebraic  =>  t transcendental.
```

This proves the one-variable Schanuel statement and supplies the genuine
arithmetic base case for relative Ax--Schanuel induction.

## 2. What Baker gives for several logarithms

If algebraic numbers `alpha_1,...,alpha_n` are multiplicatively independent,
Baker's theorem gives linear independence of any selected logarithms over
the algebraic numbers (subject to the usual nonzero/branch hypotheses). In
particular, `log 2` and `log 3` are linearly independent over `Qbar`.

This is only a linear statement. It does **not** imply

```text
trdeg_Q Q(log 2, log 3) = 2,
```

nor does it supply the arithmetic functional required by AFT(q0) for a
nonlinear terminal relation. The latter is exactly the unresolved arithmetic
gap in the current Ax--Schanuel route.

## 3. Torsor interpretation

For `n=1`, the branch-framed torsor of Note 703 has one additive coordinate
`u`. The arithmetic endpoint is nonzero because the only algebraic relation
`exp(t)=alpha` with `t!=0` would contradict Lindemann--Weierstrass if `t` were
algebraic. Thus the one-dimensional endpoint can be closed by the classical
theorem, without claiming a general fixed-fibre period inequality.

For `n>=2`, the same argument only removes algebraic linear defects. The
minimal-defect reduction in Notes 685--688 leaves nonlinear algebraic
logarithm extensions, where neither Baker nor the one-variable base case
provides the required `nu` or return square.

## 4. Consequence for the main proof

The current conditional theorem can therefore be strengthened honestly to:

```text
Ax--Schanuel + AFT(q0) for nonlinear terminal extensions
=> Schanuel,
```

with all one-variable and algebraically-linear terminal cases discharged by
Lindemann--Weierstrass/Baker. The unresolved target is strictly the nonlinear
fixed-fibre arithmetic functional, not the elementary base case.
