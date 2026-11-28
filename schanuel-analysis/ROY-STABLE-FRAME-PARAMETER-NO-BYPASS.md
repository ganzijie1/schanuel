# Roy stable-frame parameter no-bypass lemma

Date: 2026-11-25

## 1. Question

The global second-order killer in `T1-CONSTANT-FACTOR-STABLE-FRAME.md`
removes two additive jet layers per unit of multiplier degree, but its direct
iteration spends `O(B)` invariant-jet degree per step.  At scale

```text
A=N^(t0+o(1)),  B=N^(t1+o(1)),
```

this produces an `AB=N^(t0+t1+o(1))` box.  Could a different admissible Roy
tuple make that direct iteration subcritical?

## 2. Uniform obstruction (proved)

Roy admissibility includes

```text
h=max(1,t0,2t1) < min(s0,2s1),
max(s0,s1+t1) < u < (1+t0+t1)/2.               (1)
```

Since `h>=1` and `h<s0<u`, (1) gives

```text
1 < u < (1+t0+t1)/2.
```

Therefore

```text
t0+t1>1.                                             (2)
```

For every real `x>1`, `(1+x)/2<x`.  Applying this to
`x=t0+t1` and using (1)--(2) gives

```text
u < (1+t0+t1)/2 < t0+t1.                            (3)
```

Also `s0<u`, so

```text
s0 < u < t0+t1.                                     (4)
```

Equations (3)--(4) prove both failures needed here:

1. an `AB` archimedean or denominator cost has exponent `t0+t1>u` and is
   larger than the available smallness exponent;
2. an `AB` invariant-jet box needs exponent `t0+t1>s0` and does not fit the
   available jet range.

This is uniform over the entire open Roy-admissible region.  It is not a
numerical feature of `(1.2,0.6,1.28,0.66,1.35)`.

## 3. Consequence for T1--T3

The direct iteration of the second-order killer cannot be rescued by tuning
the Roy exponents.  A valid proof must prevent the `B` cost from accumulating
over the `A` layers.  Equivalently, it needs at least one of:

- a structured syzygy which reduces after every step inside the original
  `K=O(A+B)` jet box;
- a trimmed-Sylvester/Popov argument which shares the spectral interpolation
  across all additive layers;
- a simultaneous color-node mapping cone whose local and archimedean costs
  are maximum-like (`A log A+B^2 log B`) rather than product-like (`AB`).

Thus the present structural T1, T2, and T3 lemmas are genuine proof
obligations.  No admissible parameter choice bypasses them.

## 4. Reproducibility

`computations/roy_stable_frame_budget_no_bypass.py` checks the symbolic
implications and performs a deterministic random pressure test.  The random
test is only a regression check; the proof is the three-line implication
(1)--(4).
