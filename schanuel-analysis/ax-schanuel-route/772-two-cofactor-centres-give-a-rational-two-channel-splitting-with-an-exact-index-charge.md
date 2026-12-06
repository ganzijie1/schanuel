# 772. Two cofactor centres give a rational two-channel splitting with an exact index charge

Note 765 showed that a product of two separated resultants can enter a scalar
Hermite minor only through a full-rank two-channel coefficient map.  Note 771
supplies the geometric carrier: the cofactor line moves globally, either on a
direction fibre or on the direction base.  This note computes exactly what
two cofactor centres contribute to the integral lattice.

## 1. The two-centre contraction

Work on an algebraic curve `C subset W` on which the cofactor map is
nonconstant, as in Note 433.  Choose a projective chart and two cofactor
components whose ratio is nonconstant.  After clearing fixed denominators,
write the corresponding two-component carrier as

```text
alpha(z)=(alpha_1(z),alpha_2(z)).                       (1.1)
```

Let `U` be a free coefficient module of rank `s`.  Two independent channel
vectors `u,v in U` are contracted at two algebraic centres `z_1,z_2` by

```text
b_1=alpha_1(z_1)u+alpha_2(z_1)v,
b_2=alpha_1(z_2)u+alpha_2(z_2)v.                        (1.2)
```

Put

```text
A = [ alpha_1(z_1)  alpha_2(z_1) ],
    [ alpha_1(z_2)  alpha_2(z_2) ]

Delta=det A.                                            (1.3)
```

In bases of `U`, the coefficient map in (1.2) is `A tensor I_s`.

### THEOREM 1.1 -- EXACT SPLITTING DETERMINANT

```text
det(A tensor I_s)=Delta^s.                              (1.4)
```

Consequently:

1. the two scalar centre packets recover the two channel coefficient
   vectors over the fraction field exactly when `Delta != 0`;
2. over a DVR, the cokernel length is

   ```text
   length coker(A tensor I_s)=s v(Delta);               (1.5)
   ```

3. over an integral coefficient ring, this square splitting is saturated
   exactly when `Delta` is a unit.

### Proof

After permuting the tensor-product basis, `A tensor I_s` is the direct sum
of `s` copies of `A`, proving (1.4).  Smith normal form over a DVR gives
(1.5).  A square full-rank sublattice is saturated precisely when its index,
the absolute determinant, is a unit.  QED.

The elementary elimination identities are

```text
alpha_2(z_2)b_1-alpha_2(z_1)b_2 = Delta u,
-alpha_1(z_2)b_1+alpha_1(z_1)b_2 = Delta v.             (1.6)
```

They are checked in `lean_checks/TwoCentreCofactorSplitCheck.lean`.

## 2. Nonzero determinants exist algebraically

Because the selected cofactor ratio is nonconstant on `C`, there are
algebraic points `z_1,z_2` in any prescribed nonempty algebraic open of `C`
with distinct cofactor values.  For such a pair,

```text
Delta != 0.                                             (2.1)
```

Thus the cofactor geometry does solve the **rational rank** part of the
saturated-splitting target in Note 765.  This applies in both branches of
Note 771:

- if the cofactor moves on a direction fibre, choose the centres in that
  fibre after a suitable algebraic base change;
- if it is constant on direction fibres, its global nonconstancy forces it
  to move on the finite direction base cover, so choose two base centres and
  lift them.

This is only a qualitative algebraic choice.  Density of algebraic points in
the complex topology also permits two centres near the selected point, but
does not control their heights or the arithmetic size of `Delta`.

## 3. The candidate extended determinant

Let `S_A,S_B` be the two rank-`s` channel maps of Note 765, for simplicity
with equal source ranks.  Feeding (1.2) into their direct sum gives, up to
the order of the two scalar centre packets,

```text
(S_A direct-sum S_B)(A tensor I_s).                     (3.1)
```

For square channel blocks,

```text
det(3.1)
 =det(S_A)det(S_B)Delta^s.                              (3.2)
```

Hence the separated resultant product is present in this **extended
two-channel comparison determinant** over the fraction field.  The exact new
arithmetic charge is `Delta^s`; it cannot be dropped during primitive
saturation.

This does not yet prove that the product survives on the determinant line of
the actual selected residual.  Over the fraction field `A tensor I_s` is an
invertible source change, and the two Sylvester blocks still form a direct
sum.  Notes 428, 568, and 765 show that such comparison factors are globally
neutral unless elimination maps them nonseparably to the primitive scalar
Hermite minor.  Thus (3.2) closes the rational-rank clause of Note 765 but
not its elimination clause.

At a place `v`, (3.2) contributes

```text
v(det S_A)+v(det S_B)+s v(Delta).                       (3.3)
```

The last term can help or hurt locally, but the product formula makes it
globally neutral after all embeddings are counted.  Even the two resultant
terms are only comparison content until same-line elimination is proved.
Conditional on such an elimination, they yield a net gain only if their
finite-place divisibility exceeds:

1. the global height of the two centre packets;
2. the denominator and index cost of `Delta^s`;
3. the archimedean growth at the other lifts; and
4. the certificate-variable rank charged in Note 765.

## 4. The exact remaining approximation target

For each interpolation scale `D`, one now needs two algebraic centres
`z_(D,1),z_(D,2)` on the same cofactor-adapted finite cover such that:

```text
Delta_D != 0,                                           (4.1)
```

both selected lifts retain the required exponential collision, and

```text
s_D h(Delta_D)
 + total centre/lift height
 + other-sheet archimedean growth
 = o(selected analytic saving + separated Kummer gain). (4.2)
```

If one can arrange `Delta_D` to be a unit in the chosen localized integral
model, the index term vanishes outside the fixed localization.  Merely
choosing distinct cofactor values proves (4.1), not this unit property.

The problem has therefore been narrowed from an unspecified request for
"two independent channels" to a two-point arithmetic approximation problem
for one explicit moving projective coordinate.

## Status

- `THEOREM`: two cofactor centres induce `A tensor I_s` with determinant
  `Delta^s` and exact DVR index `s v(Delta)`.
- `THEOREM`: nonconstancy of the cofactor map supplies algebraic pairs with
  `Delta != 0`, closing rational full rank.
- `THEOREM`: the separated resultant product occurs in the extended
  two-channel comparison determinant, with the unavoidable factor
  `Delta^s`.
- `BARRIER`: it is not yet proved to survive elimination to the primitive
  selected-residual Hermite line; without that, Notes 428 and 568 make it a
  neutral comparison factor.
- `OPEN`: choose the two centres with simultaneous selected-sheet collision
  and with the height/index bound (4.2).
