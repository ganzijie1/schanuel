# 776. The unimodular Hasse splitter is a gauge unless a normal-function cross-class enters

Note 775 solves the coefficient-rank and saturation problem.  It is tempting
to regard the resulting upper-triangular operator as the missing same-line
coupling.  This note computes the operator and shows that, by itself, it is
integrally split.

## 1. Exact conjugated block

Write

```text
P_t=[t 1; 1 0],       P_t^(-1)=[0 1; 1 -t].            (1.1)
```

Let `S_A,S_B` be two `R`-linear square channel maps, with coefficients
commuting with `t`.  Transport their direct sum to the scalar value/first-jet
flag:

```text
S_tilde
 =P_t [S_A 0;0 S_B] P_t^(-1)
 =[S_B  t(S_A-S_B); 0 S_A].                            (1.2)
```

Consequently

```text
det S_tilde=det(S_A)det(S_B).                           (1.3)
```

The block identities in (1.2) are checked in
`lean_checks/CofactorHasseGaugeCheck.lean`.

## 2. The off-diagonal block is not an extension class

Equation (1.2) is an equality under the unimodular gauge `P_t`.  Therefore
the two-term complex defined by `S_tilde` is integrally isomorphic to the
direct sum of the `S_A` and `S_B` complexes.  Its upper-right entry

```text
t(S_A-S_B)                                               (2.1)
```

represents the zero class in every derived or Smith obstruction group that
is invariant under integral change of basis.  It can move the product of
the two determinants into a scalar first-jet matrix, but it cannot make an
external resultant divisor act on the selected exponential residual.

Thus Note 775 closes the primitive full-rank-minor requirement of Note 765,
while Notes 428, 501, and 568 still apply to the transported direct sum.

## 3. Where a genuine nonsplit term could occur

There are two ways in which the actual geometric operator can differ from
the split model.

### 3.1 Connection variation

If a channel operator `S(t)` varies with the cofactor coordinate, its first
jet prolongation contains

```text
Jet^1(S)=[S 0; D_tS S].                                 (3.1)
```

The lower-left term is not present in a constant direct sum.  However Note
501 proves that the ordinary second-fundamental-form term obtained from
`D_tS`, after projection from a kernel to a cokernel, is the conormal
derivative of the determinantal divisor.  After primitive saturation it
measures the already charged horizontal intersection and supplies no new
vertical theta slope.

### 3.2 Exponential normal-function column

The genuinely different datum is a column `alpha_exp` whose selected
complex realization is the exponential residual, together with the circuit
cofactor cosection `beta`.  For a primitive theta/Kummer map `T`, the
fraction-field scalar

```text
beta T^(-1) alpha_exp                                   (3.2)
```

defines the linking class of Note 501.  Its first nonzero divided
Bockstein/Toda numerator can survive integral saturation even though the
rational complex splits.  No unimodular conjugation of a direct sum can
manufacture (3.2).

Notes 440 and 560 already identify the complex germ carried by this column:
for the logarithmic residual vector `ell=log y-x`, the support function
`mu=C dot ell` has a nonzero quadratic initial form, and its Hessian rank is
the dimension of the cofactor image.  They also prove the relevant boundary:
`mu` remains a branch-dependent logarithmic period at the transcendental
generic centre.  Note 775 supplies a primitive Hasse coordinate frame around
that germ; it does not make `mu` an integral arithmetic section.

## 4. Revised role of the cofactor Hasse splitter

The splitter remains useful, but only as an interface around a separately
constructed cross-class.

1. It places two independent arithmetic channel modules in the complete
   value/first-jet flag of one scalar carrier without distance loss.
2. It gives an integral basis in which the local Smith test for (3.2) can be
   performed channel by channel.
3. It proves that any claimed gain surviving with `alpha_exp=0` is a gauge
   artefact or external comparison factor.

The next construction must therefore extend, not merely conjugate, the
Hasse-split channel complex by the exponential normal-function column.

## 5. Exact target

On the cofactor-adapted circuit chart, construct an integral filtered
complex with graded channel map `S_tilde` and an additional column/cosection

```text
L_0 --alpha_exp--> channel complex --beta--> L_2,       (5.1)
```

such that:

1. the complex realization of its first nonzero higher differential is a
   controlled unit times the selected exponential residual;
2. the local Smith numerator is not a unit pivot and not in the old image;
3. its finite Fitting divisor retains the separated Kummer resultant after
   primitive saturation; and
4. its small selected jet packet satisfies the transfer slope of Note 774.

This is the cofactor-Hasse form of the same-line cross-class target in Note
501.  The advantage over its earlier formulation is that the two-channel
coefficient lattice is now explicitly primitive; the unresolved content is
entirely the nonsplit normal-function class.

## Status

- `THEOREM`: formula (1.2) and determinant product (1.3).
- `NO-GO`: the off-diagonal term produced solely by the unimodular Hasse
  change of basis is derived-split and carries no new arithmetic slope.
- `REDUCTION`: after Note 775, the sole same-line obstruction is the
  exponential normal-function/linking class, not channel rank or saturation.
