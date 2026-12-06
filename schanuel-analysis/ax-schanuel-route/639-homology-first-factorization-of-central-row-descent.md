# Homology-first factorization of central-row descent

## 1. The issue with the raw source map

The leading matrix `A0` in Note 634 acts on the unreduced source rectangle. Its
kernel is not preserved by the diagonal Casimir, so the equation

```text
R0 A0 = A0 Lambda
```

cannot hold on the unreduced source.

The cone chart calculation gives a different order of operations:

```text
unreduced source  ->  cone/Koszul homology  ->  central rows.  (1.1)
```

## 2. Factorization through chart homology

Let `delta=zJ(s)` be the chart differential and let `rho` be the coefficient-row
map. Boundary rows are exact relations, so on the relation complex

```text
rho delta = 0.
```

Hence `rho` factors through

```text
H(delta)=K[s](1,-s)^T tensor (E/zE).          (2.1)
```

Write the induced map as `rho_bar`. The coefficientwise Casimir of Note 638
commutes with `delta`, so it induces an operator `C_bar` on (2.1), acting on the
constant frequency section by the eigenvalues `k(k+1)` or `l(l+1)`.

Therefore the correct descent equation is

```text
R_bar rho_bar = rho_bar C_bar,                 (2.2)
```

not the unreduced equation involving `A0`.

## 3. Conditional filtered descent lemma

Suppose the associated-graded restriction of `rho_bar` to one collision Ferrers
block is a square map and its Casimir evaluation matrix is the nonzero
Ferrers--Newton matrix of Note 630. Then:

1. `rho_bar` is an isomorphism on that block;
2. define `R_bar=rho_bar C_bar rho_bar^(-1)`;
3. the Newton triangularity makes `R_bar` preserve the block filtration;
4. the central determinant is nonzero.

Thus the Casimir determinant is to be applied only after quotienting by the chart
boundary complex. The raw rank-three defect of Note 634 is not a contradiction to
this lemma: it lies in the unreduced kernel that (2.1) removes.

## 4. What remains globally

The factorization (2.1) is exact on each angular chart. To turn it into the
global central-row argument, one still needs:

- the lower and upper chart quotient maps to agree on the punctured-cone overlap;
- the vertex Koszul quotient to be included without adding a new kernel;
- the associated-graded map on each collision block to be identified with the
  Casimir Ferrers matrix.

Notes 637--638 settle the operator reflection and the local Casimir action. The
remaining statement is now a finite symbol-comparison theorem, not a strict
intertwining statement on the unreduced source rectangle.

## 5. Status

`PROVED`: the correct descent order and the conditional factorization lemma.

`OPEN`: global symbol comparison and the arithmetic pointed anchor needed to feed
this local normality result into the Ax--Schanuel exceptional-intersection proof.
