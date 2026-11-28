# Schanuel same-line closure ledger

Date: 2026-11-28

## 0. Purpose

This ledger separates four terms that had previously been discussed under
the single name "contact cost".  They belong to different objects and only
cancel when the determinant line, lattice, row labels and metric are fixed
before localization.

| term | owner | status |
|---|---|---|
| selected derivative factors `p^(T-h)` | adaptive row-labelled evaluation minor | proved and retained |
| multinode same-level clean Vandermonde | literal origin-kernel next-jet flag | locally unit; Roy restriction open |
| fixed conormal content `g_x^r` | literal T4 saturated determinant line | cancels exactly adelically |
| flag-preserving block shear | transported Schur quotient | zero determinant-line cost |
| square quotient Smith index versus pulled-back Gram | one normalized determinant section | cancels exactly; charge once |
| residual Smith/Fitting depth of `Phi_q X_N` | projection of the actual Roy lattice to `source/ker Phi_q` | open |
| Archimedean comparison determinant | Roy/T2 norm versus transported literal Schur metric | open |

Schanuel's conjecture is not proved.

## 1. The term that is closed

For one fixed auxiliary packet `X`, integral four-face and conormal
elimination give

```text
D_T4,X ~_Z I_(8m) direct_sum [g_x Phi_q X | 0].
```

Put `P=Phi_q X` and saturate its rational image in the literal target.
The maps `P` and `g_x P` have the same rational image and saturation.  At
every finite place their colengths differ by `r v_p(g_x)`; on the same
Archimedean determinant line their exterior norms differ by `|g_x|^r`.
The product formula cancels these changes exactly.

After integral unit elimination the metric on the residual line is the
Schur quotient of the transported literal Gram.  Replacing it by a visible
coordinate block or a newly declared identity metric changes the object and
introduces an unbooked determinant.

For a flag-preserving based change `U=[[A,B],[0,D]]`, this quotient obeys

```text
S_(U^t G U)=D^t S_G D.
```

Thus the off-diagonal shear `B` contributes no quotient determinant loss.
For square integral `D`,

```text
sqrt(det(D^t S_G D))/Delta(D)=sqrt(det S_G),
```

so its finite Smith index and pulled-back Gram determinant are one charge.
In the actual unlabelled two-node `B=5` square this removes a duplicate
`log 24`: the bottom determinant is `24`, its Gram factor is `24^2`, and
the top shear determinant is one.  The statement becomes a global Roy/T2
bridge only after the labels, growing based map and weighted Gram are
emitted on that same object.

## 2. The two terms that remain open

First, the actual growing Roy/weighted-T2 source, its based comparison maps,
and its global Gram have not been emitted as one object.  The required
identities are

```text
T P_I = D_T2 S_I,
G_Roy,I = S_I^T G_T2 S_I,
```

or an exact adelic booking of their determinant and denominator corrections.
Smith data and common saturation alone do not determine this metric.

Second, after `g_x` is removed the local defect is the Smith depth of
`Phi_q X_N`.  The full production window is shallow, but primitive source
planes can approach `ker Phi_q` to arbitrary p-adic order.  Thus the needed
theorem is not ambient primitivity; it is

```text
RoyKernelTransversality:
  X_N -> source/ker(Phi_q)
  has subcritical Smith exponents at every charged prime.
```

A bounded Bockstein contracting homotopy is equivalent to this bound and
does not bypass it.

For a selected paired frame this local and real obstruction has an exact
combined expression.  If `A=R_I X`, `B=L_I X` and
`H=X^t G_Roy X`, then

```text
|det[A;B]|/Delta_r(A)
 =covol_H(ker_Z A) sqrt(det C_H),
```

with `C_H` the conditional Schur Gram of `B` after removing `A`.  Existing
separate height and marginal-Gram estimates do not bound this product:
the same marginals admit normalized determinants `1` and `H_0^r`.  The open
inequality is therefore a same-object projected-slope/conditional-angle
bound, not another independent estimate for the two factors.

## 3. Optimized arithmetic-geometric routing

The revised arithmetic-algebraic-geometry catalogue gives two plausible
construction languages.

1. A derived/prismatic realization may place the literal Roy-selected cone
   in a bounded Nygaard filtration whose graded initial minor proves
   `RoyKernelTransversality`.  No such realization currently exists.
2. An Arakelov determinant comparison may identify the Roy norm with the
   transported Schur metric.  The literal same-object identity is proved,
   but the Roy/T2 based map and global Gram are not constructed.

Taylor--Wiles patching would require a deformation problem and a control
tower; Langlands/Shtuka or motives would require a geometric realization of
the exponential packet; condensed mathematics preserves the Smith depth;
Ax--Schanuel controls characteristic-zero structure rather than integral
unit minors.  These are not current closure mechanisms.

The literal multilevel calculation nevertheless improves the analytic
design: use distinct prime nodes and one common theta level.  It removes the
label-prime valuation forced by consecutive levels at one node and reduces
the missing analytic theorem to `RoyShortMultinodeTailTransversality`.

## 4. Next theorem interface

The next usable theorem must emit, on the same selected labels:

```text
ActualRoySameLinePackage(N,I):
  the based integral Roy source X_N and literal production P_I;
  a paired next-jet/boundary initial minor on the Roy-short space;
  a Smith-depth bound for X_N -> source/ker(Phi_q);
  based Roy/T2 comparison maps and the transported Schur Gram;
  one adelic determinant record containing all finite indices and
    Archimedean determinant ratios.
```

Only after this package exists can the already proved Roy gain and selected
finite factors be entered in one product-formula inequality without changing
objects between places.
