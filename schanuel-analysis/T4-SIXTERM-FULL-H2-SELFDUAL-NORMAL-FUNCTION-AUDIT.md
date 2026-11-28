# T4 six-term full-H2 self-dual normal-function audit

## 0. Verdict

The rank-two coordinate normal function has a correctly typed self-dual
realization without selecting a rank-two flat sublocal system.  Let `S` be
the smooth projective resolution of the optimized six-term surface and put

```text
L_B = H^2(S(C),Z)/torsion.
```

The geometry audit gives `rank L_B=b2(S)=34`.  Poincare duality makes its
cup-product lattice unimodular.  Away from the unresolved boundary prime two,
the coordinate-symbol extension and its `Z(3)`-dual have graded pieces

```text
Z(0), L_B(3), L_B(2), Z(3),
```

with ranks `(1,34,34,1)`.  The middle pairing

```text
L_B(3) tensor L_B(2) -> Z(3)
```

is perfect.  This supplies the integral self-dual *type* that the former
rank-`(1,2,2,1)` ansatz was trying to manufacture.

The proved derivative

```text
nabla AJ({X,Y,Z})=A du tensor omega_p+b dv tensor omega_q
```

has rank two inside `F^2 L_B,C`.  Hodge--Riemann therefore gives a canonical
positive Hermitian Gram form on its two-dimensional image.  This is not yet
the required arithmetic terminal: the Hodge Gram form is a fiber metric, not
by itself an all-place higher height or a product-formula comparison.

## 1. Full cohomology is the correct owner

The minimal resolution has

```text
pg=2, q=0, h11=30, b2=34.
```

Its Neron--Severi rank lies in `[28,30]`, so the transcendental rank lies in
`[4,6]`.  In particular the two independent holomorphic residues fit inside
the transcendental Hodge structure.  There is no need, and currently no
justification, to project them onto a monodromy-stable rank-two rational
subsystem.

For every closed oriented four-manifold, Poincare duality gives a perfect
pairing on `H^2/torsion`.  Thus

```text
L_B is isomorphic to Hom(L_B,Z)
```

through the intersection form.  Twisting the two copies by `(3)` and `(2)`
gives a perfect `Z(3)`-valued pairing.  The extension

```text
0 -> L_B(3) -> E_xi -> Z(0) -> 0
```

and its `Z(3)`-dual therefore form a self-dual four-step realization with
full middle ranks 34.  Enlarging the middle owner is harmless at the type
level; the theta construction uses only the certified rank-two tangent
image.

## 2. Integral scope

The coordinate symbol has zero non-torsion facet residue and at most
2-primary root-of-unity residue.  Hence its completed class is available
over `Z[1/2]`; a literal primitive model at two is still not proved.  At the
two arithmetic nodes all three coordinates are units, so exceptional tame
residues are zero.

At `p=3` the situation is stronger:

1. the 27-dimensional resolution lattice has discriminant `7^6` and is
   unimodular over `Z_3`;
2. the quotient projector `(1/49) sum_G g` is integral;
3. the coordinate class is the product of three integral weight-one Kummer
   classes and lies in `N^{>=3}`; and
4. its displayed naive-PD `F_3` coordinate and Bockstein are zero.

Thus neither the quotient resolution nor the coordinate class creates the
old 3-primary saturation defect.  The derivative comparison still contains
the honest coefficient factor three, already recorded in the Smith factor
`168`.

The remaining local ledger is now sharply separated:

```text
p=2:          boundary torsion and primitive integral completion open;
p=3:          base coordinate class saturated; tensor/full-cone factors open;
p=7:          circuit and quotient-cover index explicit;
p=97180927:   transverse node, zero symbol tame, full semistable height open;
other p:      generic etale Poincare lattice self-dual; local height comparison open.
```

## 3. Positive Hodge metric and its limit

Let `Q` be the cup-product polarization and `C_H` the Weil operator.  The
Hodge metric

```text
h_H(alpha,beta)=Q(C_H alpha,conjugate(beta))
```

is positive definite on the primitive complex cohomology with the standard
degree-two sign convention.  Since `omega_p,omega_q` are linearly
independent, their Gram matrix is positive definite.  Pullback by
`diag(8,3)` remains positive definite.

This positivity is intrinsic and avoids the false identification of the
real Mahler Hessian with a Levi curvature.  It nevertheless does not yet
give the needed inequality.  To become an arithmetic terminal it needs:

1. an adelic metric on the determinant of the tangent image compatible with
   the integral realizations;
2. exact local degrees at `2,3,7,97180927`;
3. a lower bound for the archimedean Gram determinant in the fixed
   normalization;
4. a proof that its global Arakelov degree gives an independent gain rather
   than the Gram square of the same comparison map; and
5. the top symmetric theta layer and CommonRoy evaluation on this owner.

Without those steps, Hodge positivity alone cannot prove Schanuel.

## 4. Updated gate

```text
FULL_H2_BETTI_RANK:                         34
FULL_H2_INTERSECTION_LATTICE_SELFDUAL:      YES modulo torsion
EXTENSION_PLUS_Z3_DUAL_CORRECTLY_TYPED:     YES over Z[1/2]
COORDINATE_TANGENT_IMAGE_RANK:              2
PULLED_BACK_HODGE_GRAM:                     POSITIVE_DEFINITE
P2_PRIMITIVE_COMPLETION:                    OPEN
ADELIC_HEIGHT_ON_TANGENT_DETERMINANT:       OPEN
ARCHIMEDEAN_NORMALIZED_LOWER_BOUND:         OPEN
SAME_OWNER_COMMONROY_EVALUATION:            OPEN
SCHANUEL_PROVED:                            FALSE
```

## 5. Reproducibility

Run

```text
python computations/check_t4_sixterm_full_h2_selfdual_normal_function.py
```

The checker reconstructs the Hodge ranks, the full self-dual rank profile,
the rank-two tangent matrix, and its symmetric-power Smith data.
