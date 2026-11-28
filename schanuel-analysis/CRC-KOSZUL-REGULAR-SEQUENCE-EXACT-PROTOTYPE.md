# CommonRoyCertificate: two-generator Koszul prototype

Date: 2026-11-25

## 1. Result

This note extends the principal-relation prototype to the regular sequence

```text
(V,W) subset Z[U,V,W].                                (1.1)
```

Both generators are preserved by `E_U=U partial_U`.  The exact checker
`computations/crc_koszul_regular_sequence_prototype.py` constructs one finite
Koszul rectangle and verifies:

```text
rank C_2 -> rank C_1 -> rank C_0 -> rank H_0
       9          30          24           3,

all nonzero Smith factors of d_1 = 1,
all nonzero Smith factors of d_2 = 1,
H_1=0 integrally,
H_0 is saturated,
the Koszul corner sign is necessary,
no new finite index from the Koszul/four-face corner,
E_U is a chain map,
the constant class is primitive,
Phi_rel=rho Phi_free,
rank ker(Phi_rel)=13,
rank Phi_rel^(-1)(Z*1)=14,
rank Q=1,
a=1,
covol(Q)^2=1/74.                                     (1.2)
```

Evaluation at `(U,V,W)=(2,0,0)` is a chain augmentation and annihilates every
source syzygy.  Finite, infinite, constant, and evaluation data are computed
on the same relation-decorated matrix.

## 2. Finite Koszul rectangle

Use exponents

```text
0<=u<=2,       0<=v<=3,       0<=w<=1.               (2.1)
```

The degree-zero target is

```text
C_0=<U^u V^v W^w>_Z,        rank C_0=3*4*2=24.       (2.2)
```

The two degree-one summands are truncated exactly so multiplication stays in
`C_0`:

```text
C_1^V=<U^u V^v W^w: v<3>,        rank 18,
C_1^W=<U^u V^v: v<=3>,           rank 12,
C_1=C_1^V direct_sum C_1^W.                           (2.3)
```

The degree-two corner is

```text
C_2=<U^u V^v: v<3>,               rank 9.             (2.4)
```

Define the Koszul differentials

```text
d_1(a,b)=Va+Wb,
d_2(c)=(Wc,-Vc).                                      (2.5)
```

The quotient normal-form lattice is

```text
R_T=<1,U,U^2>_Z,                                      (2.6)
```

with `rho:C_0->R_T` obtained by setting `V=W=0`.

## 3. Higher syzygy and the corner sign

The checker proves

```text
d_1 d_2=0.                                            (3.1)
```

The sign is essential.  At a corner monomial `c`, using `(Wc,+Vc)` instead
would give

```text
d_1(Wc,+Vc)=2VWc != 0.                                (3.2)
```

This is the smallest exact model of the orientation issue that also appears
when two returned faces meet in a finite rectangle.  The two face paths must
carry opposite boundary signs before any determinant or Smith estimate is
taken.

The Smith computations are stronger than a rational rank check:

```text
rank(d_1)=21,       every nonzero invariant factor is 1,
rank(d_2)=9,        every nonzero invariant factor is 1,
rank ker(d_1)=30-21=9=rank im(d_2).                   (3.3)
```

Since `im(d_2)` is saturated and has the full rational kernel rank,

```text
ker(d_1)=im(d_2) over Z.                              (3.4)
```

Likewise `coker(d_1)` is torsion-free of rank three, and `rho` identifies it
with (2.6).  Thus neither the second relation nor the higher syzygy introduces
a finite factor:

```text
D_Koszul=1.                                           (3.5)
```

## 4. Euler and Spencer compatibility

On every monomial, `E_U` acts by the `U`-degree.  Let `E_i` be its diagonal
matrix on `C_i` and `E_R` its matrix on `R_T`.  The checker verifies

```text
E_0 d_1=d_1 E_1,
E_1 d_2=d_2 E_2,
rho E_0=E_R rho.                                      (4.1)
```

Hence the full two-generator relation complex is compatible with the
normalized Euler--Spencer differential, not merely its `H_0` quotient.

This again uses a special property: both `V` and `W` have `U`-degree zero.
For a general relation resolution, the mixed differential must be lifted
recursively and (4.1) is replaced by a chain homotopy with endpoint terms.

## 5. The relation-decorated Macaulay map

Embed the previous relation-free one-axis map into the face `W=0`:

```text
Phi_old:F_old -> C_0|_(W=0).                          (5.1)
```

Add a second source copy multiplied by `W` and define

```text
Phi_free=[Phi_old, W Phi_old]:F_old direct_sum F_old -> C_0,
Phi_rel=rho Phi_free.                                 (5.2)
```

The second block vanishes in `R_T`, exactly as a relation-boundary face
should.  It enlarges the source kernel but does not change the certificate
image.

The checker obtains

```text
rank F=16,
rank Phi_rel=3,
rank ker(Phi_rel)=13.                                 (5.3)
```

After deleting the primitive constant row, the remaining rank is two, so

```text
rank Lambda=16-2=14,
rank Q=14-13=1.                                       (5.4)
```

Thus adding the complete `W` face contributes equally to the source kernel
and constant-line preimage.  It creates no spurious certificate direction.

## 6. Primitive constant, generator, and metric

The quotient basis (2.6) starts with `1`, making

```text
C=Z*1 subset R_T                                      (6.1)
```

a primitive direct summand.  The same nontrivial certificate from the
principal prototype, extended by zero on the `W` block, satisfies

```text
b=(-2,0,3,0,0,0,0,0; 0,...,0),
Phi_rel(b)=1.                                         (6.2)
```

The adjacent Smith divisors give

```text
a=Delta(A)/Delta(B)=1.                                (6.3)
```

Using those same adjacent matrices and their Euclidean Gram matrices gives

```text
covol(Q)^2=1/74.                                      (6.4)
```

The additional zero image block changes neither Gram determinant: it lies in
the source syzygy directions already removed by the quotient.  This is a
finite-dimensional demonstration that a complete relation face must be
quotiented before interpreting the metric.

## 7. Evaluation augmentation

At the relation point `(2,0,0)`, define

```text
epsilon_0(f)=f(2,0,0),
epsilon_R(g)=g(2).                                    (7.1)
```

Then

```text
epsilon_0 d_1=0,
epsilon_R rho=epsilon_0,
epsilon_R(1)=1.                                       (7.2)
```

The source functional

```text
lambda=epsilon_R Phi_rel                              (7.3)
```

annihilates all thirteen source syzygies and sends the oriented quotient
generator (6.2) to `a=1`.  Thus the evaluation augmentation survives both
relation degrees and uses the same `Phi_rel` as the Smith and Gram ledgers.

## 8. What this says about four faces

The prototype contains two relation faces and their Koszul intersection.  It
proves two reusable rules for the actual four-face endpoint.

1. Face maps must be assembled as one signed complex.  Estimating the `V`
   and `W` faces independently would miss the cancelling corner syzygy.
2. A saturated Koszul corner with unit Smith factors contributes no finite
   exponent.  A factorial or relation-prime charge is justified only when
   the actual face lattice has nonunit invariant factors.

It does not yet contain the multiplier/jet lower and upper faces generated
by truncating `h_infty`.  Those faces have different cell types and may carry
Euler, factorial, or relation-extension indices.  Equation (3.5) cannot be
transferred to them from rank data alone.

## 9. Gap to an arbitrary prime/free resolution

The two-generator prototype is a complete intersection with a length-two,
self-dual Koszul resolution.  An arbitrary prime may instead have:

1. more generators and higher syzygies not given by Koszul signs;
2. a nonminimal or longer based free resolution;
3. torsion in a chosen integral model even when the rational quotient is a
   domain;
4. differentials not preserved by `E_U` or the mixed Roy operator;
5. nonsplit relation filtrations contributing `D_p^L_p`;
6. a constant class that is rationally nonzero but not visibly primitive in
   the finite integral window;
7. evaluation compatible with `H_0` but not yet with the chosen chain lift;
8. returned multiplier/jet faces whose intersections are not the relation
   Koszul corners tested here;
9. nontrivial chain equivalences whose Smith factors and Gram distortion must
   be recorded once.

The general theorem therefore still needs:

```text
a based saturated free resolution C_rel;
a chain augmentation epsilon_z;
a recursive lift of Theta_X and the Spencer homotopy;
an integral endpoint selected using h_infty;
the fully signed four-face total complex;
proof that its torsion exponent is D_p^L_p times only listed factors;
a same-object pullback Gram bound.                    (9.1)
```

## 10. Status

The progression is now exact:

```text
relation-free quotient
  -> one principal relation (V)
  -> two-generator regular sequence (V,W) with higher syzygy.
```

At the third stage, `H_0`, the higher relation syzygy, the primitive constant,
evaluation, `Phi_rel`, rank-one `Q`, positive generator, and quotient metric
all coexist in one checked complex.  The second relation and its signed corner
introduce no new finite index in this model.

Gate I remains open for arbitrary relation primes because complete-
intersection exactness, Euler stability, and unit Smith factors are special
inputs, not consequences of primeness.
