# Six-term Mahler height-slope gate

## 1. Purpose

The six-term family has a rigorously positive coefficient-log Mahler
Hessian.  This note tests whether that local curvature can itself be used as
an asymptotic height rebate in a theta/Roy construction.

The answer is no for the direct Mahler height.  With the number of monomials
fixed, Mahler measure and coefficient height have the same asymptotic slope.
The Hessian may still be the archimedean realization of a new higher height;
that requires the separate motivic bridge and is not ruled out here.

## 2. Uniform comparison for six monomials

Let `F` be a nonzero Laurent polynomial in any number of variables, with at
most `k` monomials.  Write

```
H(F) = maximum absolute coefficient,
M(F) = exp(m(F))
```

for coefficient height and multiplicative Mahler measure.  The
Dobrowolski--Smyth bounded-monomial theorem and the elementary upper bound
give

```
H(F)/2^(k-2) <= M(F) <= k H(F).
```

For six terms this becomes

```
log H(F) - 4 log 2 <= m(F) <= log H(F) + log 6.       (2.1)
```

The constants depend only on the number of monomials, not their exponents,
coefficients or number of variables.

Primary reference: E. Dobrowolski and C. Smyth, *Mahler measures of
polynomials that are sums of a bounded number of monomials*, Corollary 2,
https://arxiv.org/abs/1606.04376 .

## 3. Consequence on the arithmetic label rays

For fixed nonnegative `s,t`, consider

```
P_N = 16 + X - 2^(Ns) X^-1 + Y - 3^(Nt) Y^-1 + Z.
```

Its coefficient height is

```
log H(P_N) = max(log 16, Ns log 2, Nt log 3).
```

Dividing (2.1) by `N` and letting `N` tend to infinity gives the exact slope

```
lim m(P_N)/N = max(s log 2, t log 3).                 (3.1)
```

Thus replacing ordinary coefficient height by direct Mahler height changes
the budget by `O(1)`, not by a positive multiple of the theta order.  The
same conclusion holds for any fixed-six-term integer Laurent family whose
coefficient logarithms grow linearly.

## 4. Why this does not contradict the SPD Hessian

The Hessian is a local second derivative at a fixed coefficient point.  The
asymptotic function in (3.1) is a piecewise-linear support function.  A
smooth bounded-scale transition can have positive local curvature while
differing from that support function by a bounded amount.  Hence both facts
are compatible:

```
local circuit Mahler Hessian: SPD;
global arithmetic-ray slope rebate: zero.
```

Integral reparametrization or repeated circuit copies cannot change (3.1):
they scale the coefficient height at the same time.

## 5. Assembly boundary

The direct Mahler measure cannot by itself discharge the strict normalized
theta/Roy terminal.  A surviving route must prove that the same SPD matrix is
the curvature of a different arithmetic object, such as a four-step higher
height, whose determinant-line return is not already the coefficient-height
slope in (3.1).  That statement needs the self-dual motivic completion,
boundary extension and all-place comparison.

```
SIXTERM_LOCAL_MAHLER_HESSIAN: SPD
DIRECT_MAHLER_HEIGHT_MINUS_COEFFICIENT_HEIGHT: O(1)
DIRECT_MAHLER_ASYMPTOTIC_SLOPE_REBATE: 0
HIGHER_HEIGHT_IDENTIFICATION: OPEN
THETA_ROY_STRICT_TERMINAL: OPEN
SCHANUEL_PROVED: FALSE
```

