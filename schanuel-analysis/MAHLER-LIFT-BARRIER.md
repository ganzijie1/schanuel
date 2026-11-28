# Mahler specialization and the logarithm barrier

## 1. Why Mahler's method is relevant

Modern Mahler-method theorems can lift algebraic relations among values at
regular algebraic points to algebraic relations among the corresponding
functions. This is the same logical direction missing from the G-function
specialization bridge.

The target logarithms already have suitable algebraic arguments inside the
unit disc:

```text
Li_1(z) = -log(1-z),
Li_1(1/2)=log 2,       Li_1(2/3)=log 3.
```

If `Li_1` belonged to a finite-dimensional Mahler system over `Qbar(z)`, a
multivariate specialization theorem would therefore be a natural candidate
for the all-degree relation-lifting step.

## 2. Rigorous obstruction

The function `Li_1(z)` is D-finite:

```text
(1-z) Li_1'(z) = 1.
(1-z) Li_1''(z) - Li_1'(z) = 0.
```

It is not rational, since it has logarithmic monodromy at `z=1`. A theorem of
Bezivin states that a power series over characteristic zero which is both
D-finite and `k`-Mahler, for an integer `k>=2`, must be rational. Hence

```text
Li_1(z) is not a k-Mahler function for any k>=2.
```

Nor can it occur as a component of a finite-dimensional linear Mahler system:
eliminating the other components of such a system gives a scalar Mahler
equation for each component. Thus adding finitely many cyclotomic twists or
auxiliary functions does not evade the obstruction.

This closes the direct plan

```text
logarithms -> finite Mahler system -> value-relation lifting.
```

Generalized nonlinear, infinite-rank, or non-monomial dynamical systems are
not covered by this no-go statement, but they also lie outside the standard
Mahler specialization theorems that supplied the desired lifting mechanism.

## 3. Consequence

Mahler theory demonstrates that relation lifting is possible in principle,
and recent multivariate results make that lifting algorithmic for genuine
Mahler systems. The logarithm is excluded precisely because differential
finiteness and Mahler self-similarity are incompatible except in the rational
case. Therefore a characteristic-zero ABP analogue for the current problem
must use differential/G-function geometry together with additional arithmetic
specialization data; it cannot be obtained by placing `Li_1` into a standard
finite Mahler module.

## 4. Primary references

- Bell--Coons--Rowland, *The rational-transcendental dichotomy of Mahler
  functions* (new proof of Bezivin's theorem):
  <https://arxiv.org/abs/1210.2070>
- Adamczewski et al., *Transcendence of multivariate Mahler functions and
  algebraic relations between their values*:
  <https://arxiv.org/abs/2607.24877>
