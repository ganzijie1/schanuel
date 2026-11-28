# DirectAffineRoyOwner: primitive selection and unimodular completion audit

Date: 2026-11-27

## 1. Verdict

Two elementary lattice facts hold:

1. every nonzero lattice point in a centrally symmetric convex body can be
   divided by its lattice content to give a primitive point in the same body;
2. any two primitive vectors in a free integral lattice are related by a
   unimodular source automorphism.

Neither fact proves `DirectAffineRoyOwner`.  A same-object source basis
change must transport the endpoint map, analytic evaluation rows, coefficient
metric and Roy body together.  Under that transport, the physical owner
value, every analytic value and body membership are exactly invariant.  It
only changes coordinates.

If one instead changes the endpoint map so that an arbitrary primitive
Roy-short vector becomes an owner vector while leaving the evaluation rows
and body fixed, one has changed the actual relation/evaluation object.  The
normalized evaluation square is no longer the old one.  If one keeps the
actual endpoint and evaluation fixed, a short vector becomes an owner only
when it already satisfies `Mx=3E`.

The obstruction occurs with a height-one permutation matrix, so a better
unimodular completion-height theorem cannot repair it.

```text
PRIMITIVE POINT FROM A HOMOGENEOUS ROY BODY           YES
UNIMODULAR MAP BETWEEN PRIMITIVE VECTORS              YES
SAME-OBJECT BASIS CHANGE PRESERVES OWNER AND VALUES   EXACTLY
BASIS CHANGE TURNS AN ARBITRARY SHORT VECTOR INTO OWNER FALSE
KEEPING EVALUATION FIXED AFTER ACTIVE CONJUGATION     CHANGES OBJECT
LOW COMPLETION HEIGHT REPAIRS THE SEMANTIC FAILURE    FALSE
DIRECT AFFINE ROY OWNER                               OPEN
SCHANUEL PROVED                                       FALSE
```

## 2. Primitive selection: what it gives and what it loses

Let `Lambda` be a based saturated lattice and `K` a convex body containing
zero.  If

```text
0!=x in Lambda intersect K,
x=g x_prim,
g=content_Lambda(x)>=1,
```

then `x_prim in Lambda` is primitive and

```text
x_prim=(1/g)x in K.                                  (2.1)
```

Thus a homogeneous Roy/Minkowski theorem may always choose a primitive
nonzero representative.  Every homogeneous coefficient and analytic bound
improves under (2.1).

An affine owner condition is not homogeneous.  From

```text
Mx=3E
```

one obtains

```text
M x_prim=(3/g)E,                                    (2.2)
```

not `3E`.  The right side may not even be integral.  For example, with
`M=(1 0)` the vector `(3,0)` lies in the owner fibre, while its primitive
division `(1,0)` lies in the fibre over `E`.  Primitive reduction therefore
does not preserve `M^(-1)(3E)`.

The actual fixed SKI lift avoids this particular issue because it is already
primitive and the endpoint row itself has content three.  But primitive
selection applied to an independently chosen Roy-short point does not connect
that point to the fixed SKI lift.

## 3. Algebraic unimodular completion

For primitive `z_0,x in Lambda`, there exists `U in GL(Lambda)` with

```text
U z_0=x.                                             (3.1)
```

This follows by completing each primitive vector to an integral basis.  In
rank two the construction is explicit.  For `z_0=e_1` and
`x=(a,b)^T`, choose Bezout coefficients `p,q` with `ap+bq=1`; then

```text
U=[[a,-q],
   [b, p]],              det U=1,       Ue_1=x.      (3.2)
```

For fixed rank, extended Euclid gives polynomial-height completions.  In a
growing rank, a subcritical simultaneous bound for `U` and `U^(-1)` would
still need proof; arbitrary Smith/Hermite completion does not supply the
required asymptotic bound automatically.

That quantitative issue is secondary here.  Section 5 gives a no-go with a
permutation matrix satisfying

```text
||U||=||U^(-1)||=1.                                  (3.3)
```

Thus even an ideal completion has no power to change an intrinsic analytic
value.

## 4. Same-object basis theorem

Let one actual object consist of

```text
Lambda, G_coeff, M:Lambda->T, Y:Lambda->C^s,
K={x: ||x||_(G_coeff)<=H, |(Yx)_i|<=eta_i}.
```

Choose a new based coordinate system by a unimodular matrix `V`, where the
new coordinate column `xi` represents the old physical vector `x=Vxi`.
The same object has coordinate matrices

```text
M_V=M V,
Y_V=Y V,
G_V=V^T G_coeff V,
z_V=V^(-1) z.                                       (4.1)
```

Then exactly

```text
M_V z_V=Mz,
Y_V z_V=Yz,
z_V^T G_V z_V=z^T G_coeff z,
z_V in K_V  iff  z in K.                            (4.2)
```

This is the **Same-Object Unimodular Basis Theorem**.  In particular, if the
fixed SKI vector `z_0` is not Roy-short in the original body, no coordinate
system makes the same physical vector Roy-short.

There is an equivalent active notation.  If `U z_0=x`, transport the whole
object by

```text
M^U=M U^(-1),
Y^U=Y U^(-1),
G^U=U^(-T)G_coeff U^(-1).                            (4.3)
```

Then

```text
M^U x=Mz_0,
Y^U x=Yz_0,
x^T G^U x=z_0^T G_coeff z_0.                        (4.4)
```

So the new vector named `x` inherits the old vector's analytic values, not
the values which made `x` short in the untransported body.

## 5. Height-one minimal no-go

Take

```text
Lambda=Z^2,        z_0=e_1,        x=e_2,
M=(3 0),           E=1,
ev=(1 0)=M/3,
G_coeff=I_2.                                           (5.1)
```

Let the Roy body use the strip `|ev(v)|<1`.  Then `x=e_2` is primitive and
Roy-short, while

```text
Mz_0=3E,           Mx=0.                              (5.2)
```

The height-one swap

```text
U=[[0,1],[1,0]]
```

sends `z_0` to `x`.  Transporting the same object gives

```text
M^U=(0 3),         ev^U=(0 1),
M^U x=3E,          ev^U(x)=1.                        (5.3)
```

The vector `x` is no longer inside the transported strict Roy strip.  If one
keeps the old row `ev=(1 0)`, then `ev(x)=0`, but

```text
ev != M^U/3.                                          (5.4)
```

The normalized evaluation semantics have changed.  This is the smallest
possible counterexample: rank two, identity coefficient Gram, primitive
vectors, and a unimodular completion of minimal height.

More generally, suppose a source automorphism is required to preserve the
actual endpoint and evaluations:

```text
M U=M,             Y U=Y.                            (5.5)
```

If `x=Uz_0`, then automatically

```text
Mx=Mz_0=3E,        Yx=Yz_0.                          (5.6)
```

Thus the stabilizer orbit cannot improve analytic smallness.  If a candidate
short vector has different analytic values, no semantics-preserving `U`
maps the owner vector to it.

## 6. Target conjugation does not help

Allow a target based isomorphism `T` fixing the primitive owner `E` and a
source isomorphism `U`, with

```text
T M=M U^(-1),      T E=E.                            (6.1)
```

To preserve the normalized scalar consumer one must also transport the row:

```text
epsilon^T=epsilon T^(-1).                            (6.2)
```

For `x=Uz_0`, equations (6.1)--(6.2) give

```text
epsilon^T(TMz_0)=epsilon(Mz_0)=3.                   (6.3)
```

Again the scalar is invariant.  Keeping `epsilon` literally fixed while
using a nontrivial `T` is allowed only if `epsilon T=epsilon`; otherwise it
changes the evaluation functional.  The Roy-adapted rank-one target shear
was useful precisely because its transported row was tracked explicitly; it
does not license forgetting this transport.

## 7. Consequence for DirectAffineRoyOwner

Unimodular completion is useful after a joint owner-short vector has already
been found: it can make that primitive vector the first basis vector and
expose an SKI block.  It cannot find the vector.

A valid shortcut would need a new theorem of one of the following forms:

```text
1. direct affine selection:
   K_N intersect Lambda_N intersect M_N^(-1)(3E_N) != empty;

2. a semantics-preserving automorphism U_N with
   M_N U_N=M_N, Y_N U_N=Y_N and U_N z_0=x_N,
   where x_N is Roy-short.
```

The second form already implies `Y_Nx_N=Y_Nz_0`; it cannot turn a non-small
owner scalar into a small one.  Therefore only the first form can provide
new analytic content.  Once it is proved, primitive completion may organize
the resulting source basis, subject to a subcritical height bound, but it is
bookkeeping rather than the source of the contradiction.

## 8. Exact checker

Run

```powershell
python computations/check_t4_direct_affine_roy_owner_unimodular_completion.py
```

The checker verifies primitive reduction and its owner loss, an exact
rank-two Bezout completion, same-object Gram/map/value invariance, the
height-one swap counterexample, and failure of the normalized evaluation
identity when the endpoint alone is conjugated.

