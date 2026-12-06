# 768. Positive-real cusp control is much wider than the complex disk in small degree

Note 766 shows that the `D^(-8)` complex zero-free chamber is globally too
narrow.  A complex disk is stronger than ECT needs: rational interpolation
uses positive real times.  Exact complete-triangle polynomials show that this
distinction is already substantial in the first nontrivial degrees.

## 1. Certified finite data at `kappa=1`

After removing the exact cusp power, let `Q_d(s)` be the complete degree-`d`
triangle determinant polynomial in the dimensionless variable used in Notes
753--760.  Flint complex-ball root isolation gives the smallest positive real
root

```text
d=2: 1
d=3: 1
d=4: 0.2547591612315766...
d=5: 0.2853190801656303...                                    (1.1)
```

For comparison, Note 753 found the nearest roots in the full complex plane at
approximately

```text
d=2: 0.3167, d=3: 0.2024, d=4: 0.1420, d=5: 0.1074.          (1.2)
```

Thus the absolute-coefficient/complex-disk method is already limited by roots
far closer to the cusp than the first positive real sign change.  The positive
roots in (1.1) do not display `D^(-1)` shrinkage at these degrees.

## 2. What this does and does not prove

The calculation is exact for the polynomial with rational parameter
`kappa=1`, apart from decimal display of certified isolating balls.  It is a
finite diagnostic, not an all-degree lower bound and not a proof for the
actual value `kappa=log(2)log(3)`.

It nevertheless invalidates one methodological assumption: the nearest
complex root need not determine the usable real ECT chamber.  Improving the
factorial absolute coefficient envelope cannot by itself reach the natural
positive-real scale if complex conjugate roots remain at order `D^(-2)`.

## 3. Revised analytic target

For global packet feasibility, Note 766 asks for at least

```text
Q_Lambda(s) has the cusp sign for 0<s<c D^(-1+delta)           (3.1)
```

uniformly over the required ordered Ferrers prefixes, with fixed positive
`c,delta` (or a logarithmically equivalent bound).  This should be attacked
by a one-sided real argument: variation diminution, a real Schur/Pieri
inequality, a comparison equation for the Crum pivots, or a positive-real
factorization of the regularized jet matrix of Note 759.  An absolute complex
coefficient majorant is intrinsically aimed at the wrong domain.

Even (3.1) only restores packet feasibility.  The separate `eta D^2`
relative determinant surplus in Note 766 remains necessary.

## Machine check

`tools/check_triangle_cusp_positive_roots.py` reconstructs the exact integer
polynomials and isolates their roots with Flint complex balls through degree
five.

## Status

- `FINITE EXACT DIAGNOSTIC`: (1.1) through degree five at `kappa=1`.
- `REDIRECTION`: replace the complex zero-free-disk target by the positive-real
  sign target (3.1).
- `TARGET`: prove (3.1) uniformly and then obtain an independent
  branch-selective `eta D^2` determinant surplus.

