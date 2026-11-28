# T4 actual endpoint finite SKI audit

Date: 2026-11-27

## 1. Verdict and scope

Let

```text
M=Phi_actual:Z^1164 -> Z^144
```

be the fixed `q=2` actual endpoint, let `c` be its primitive-constant target
row, and let `B` be `M` with that row deleted.  The existing oriented lift
`z` gives a complete integral split-kernel interface.  The same six source
coefficients prove the analogous statement pointwise for every production
window `q>=0`:

```text
FIXED T4 ACTUAL ENDPOINT SKI                         EXACT
POINTWISE ALL-WINDOW q>=0 SKI                        EXACT
INCLUSION-NATURAL BOUNDED SPLIT                      PROVED
POINTWISE SIMULTANEOUS BULK LOWERING/ENLARGEMENT      PROVED
a / lambda / D / Dopt                               3 / 0 / 1 / 1
CONTENT RATIO cont_142(M)/cont_141(B)                3
STANDARD-ORTHOGONAL TARGET BULK RATIO                3 (volume), 9 (Gram)
LOWERING-STABLE COMPLEMENT                           NOT PROVED
DECLARED ROY G-INVARIANCE                             OPEN
AFREC EXTERIOR SAME-OBJECT IDENTIFICATION             OPEN
WEIGHTED SAME-OBJECT GRAM RATIO                       OPEN
SUBCRITICAL RETURN                                   NOT PROVED
GATE I / SCHANUEL                                    OPEN
MASULLO_940_PAGE_ROUTE                               EXCLUDED_FALSE_PROOF
```

The Masullo 940-page false-proof route is permanently excluded and is not a
source or dependency of this audit.

## 2. Primitive integral functional

The certificate has

```text
Mz=3E,
z=e_0+2e_6-3e_12-2e_24+2e_30,
```

where `E` is the constant target basis vector.  The constant row `c` has
eight nonzero entries, each divisible by 3, and their gcd is exactly 3.
Therefore

```text
u=c/3 in Hom(Z^1164,Z).
```

Taking the constant coordinate of `Mz=3E` gives

```text
u(z)=1.                                                   (2.1)
```

Thus both `u` and `z` are primitive.  Equation (2.1) gives the integral
direct sum

```text
S=Z^1164=Z z direct-sum ker(u).                           (2.2)
```

This is not merely an abstract splitting.  Here `u_0=z_0=1`; for every
`j != 0` put

```text
f_j=e_j-u_j z.
```

Then `u(f_j)=0`.  Adding `u_j` times the first column to the `f_j` column
turns `[z,f_1,...,f_1163]` into `[z,e_1,...,e_1163]`, whose determinant is
`z_0=1`.  Hence `z,f_1,...,f_1163` is an explicit unimodular basis realizing
(2.2).

## 3. Exact SKI parameters

Deleting the constant coordinate from `Mz=3E` gives

```text
Bz=0.                                                     (3.1)
```

Moreover `c=3u`, so for every `x in ker(u)`,

```text
c(x)=0.                                                   (3.2)
```

In the basis (2.2), write a source vector as `tz+x`.  Equations
(3.1)--(3.2) give the literal adjacent form

```text
B(tz+x)=Bx,
M(tz+x)=(3t,Bx).                                         (3.3)
```

This is SKI with

```text
e_*=z,  S_0=ker(u),  a=3,  lambda=0.
```

No localization is used.  Thus `D=1`, and because a positive localization
denominator cannot be smaller than one, `Dopt=1`.

## 4. Finite content identity from the existing Smith data

The visible rank-128 unit block reduces the two large Smith calculations to
the already certified `16 x 108` Schur endpoints.  Their nonzero factors are

```text
M:  1^128,3^13,6,
B:  1^128,3^12,6.
```

Since `rank(M)=142` and `rank(B)=141`, the products of these factors are the
respective maximal determinantal contents:

```text
cont_142(M)=2*3^14,
cont_141(B)=2*3^13,
cont_142(M)=3 cont_141(B).                               (4.1)
```

Thus the finite content ratio is derived from the existing Smith/Schur data;
the checker does not recompute the Smith form of the `144 x 1164` matrix.

## 5. Exact common-bulk determinant identity

Choose the 13 pivot columns of the deleted-row `a1` Schur block and the 128
visible unit columns of `d_K tensor I_16`.  Their `B`-images form a
rank-141 matrix `Y`.  Replace each selected source vector `e_j` by
`f_j=e_j-u_jz`.  Because `Bz=0`, its boundary image remains the same column
of `Y`; because `c(f_j)=0`, its augmented image is `(0,Y_j)`.

Together with `Mz=(3,0)`, the image Gram matrix is literally

```text
Gram_M(z,f_j) = diag(9,Y^T Y).                            (5.1)
```

Therefore

```text
det Gram_M = 9 det(Y^T Y),
vol_M      = 3 vol_B.                                    (5.2)
```

The checker verifies the full block identity (5.1), including rank 141 of
`Y`, without expanding a large determinant.  Strictly speaking, Smith data
alone determines (4.1), not Euclidean Gram determinants; (5.2) additionally
uses the standard orthogonal splitting `Z E direct-sum R`, or any
block-orthogonal target metric which separates `E`.  It is not a statement
for an unknown T2 weighted Gram having cross terms.  The weighted same-object
Gram ratio remains open.

## 6. Boundary of the result

The same pointwise SKI holds in every finite production window.  This is
stronger than a single-cutoff calculation.  Section 8 gives an
inclusion-natural simultaneous algebraic basis for its common bulk.  However,
the complement `ker(u_q)` has not been shown invariant under the previously
declared Roy lowering `G`, and the AFREC exterior source has not been
identified with this source.  No uniform arithmetic estimate

```text
log|aD| + residual return cost = o(N^u)
```

has been proved.  In particular the pointwise equality `Dopt_q=1` does not
imply a subcritical return for a growing simultaneous object, Gate I, or
Schanuel's conjecture.

## 7. Pointwise all-window formula

For every `q>=0`, the first six labels in `source_labels(q,2,3)` are

```text
(0,0,0),(0,0,1),(0,0,2),(0,1,0),(0,1,1),(0,1,2).
```

Give them coefficients

```text
x=(1,2,-3,0,-2,2).
```

All have multiplier degree `s=0`.  In the production formula, a target row
`(t,j,r)` can be nonzero only when `0<=t-s<=r`; here the ordinary jet satisfies
`r<=1`.  Hence every row with `t>=2` vanishes automatically.  Direct
substitution in the eight remaining `(t,j,r)` types gives

```text
Phi_q x=e_(0,0,0)                                      (7.1)
```

independently of `q` and of the higher target rows present in that window.
The first conormal role has coefficient 3, so placing `x` in the role-zero
columns gives `z_q` with

```text
d1_q z_q=3e_(0,0,0).
```

Finally the constant `K` row has `d_K[0,*]=0`.  In the total endpoint this
implies

```text
M_q z_q=3E_q,
c_q is entrywise divisible by 3,
u_q=c_q/3,  u_q(z_q)=1,  B_qz_q=0.                    (7.2)
```

Indeed the constant production row is supported only at the two labels
`(s,m,k)=(0,0,0),(0,1,0)`.  On each label the six conormal-role coefficients,
after division by 3, are

```text
eta=(1,-3,0,0,-1,3).
```

This proves directly that the support and coefficients of `u_q` displayed in
Section 8 are independent of `q`.

Therefore, separately for every `q>=0`,

```text
S_q=Z z_q direct-sum ker(u_q),
a_q=3, lambda_q=0, D_q=Dopt_q=1.                     (7.3)
```

The analogues of the content identity (4.1) and the standard-orthogonal wedge
identity (5.2) then hold at every `q` by the general SKI theorem, with the
rank indices appropriate to that window.  The checker scans the complete total endpoint for
`q=0,...,6` and separately verifies the finite universal row formula behind
(7.1); the proof above, rather than the finite scan, establishes all `q`.

## 8. Canonical projected common bulk

For every window define

```text
P_q=I-z_q u_q.
```

Since `u_q(z_q)=1`, this is an integral projection satisfying

```text
P_q^2=P_q,
im(P_q)=ker(u_q),
ker(P_q)=Z z_q.                                        (8.1)
```

The kernel assertion is integral: `P_qx=0` implies
`x=z_q u_q(x)` with `u_q(x) in Z`.  The endpoint identities give

```text
B_qP_q=B_q,
M_qP_q=(0;B_q).                                       (8.2)
```

More explicitly, put `f_j=e_j-u_jz_q` for `j != 0`.  The basis
`[z_q,f_1,...]` is compatible with the labelled inclusions between production
windows: the support and coefficients below are fixed, while every newly
adjoined coordinate has `u_j=0` and hence `f_j=e_j`.  Its coefficients have
absolute value at most 9.  In this basis the endpoint matrices are literally

```text
B_q=[0 | B_q without source column 0],
M_q=diag(3,B_q without source column 0).               (8.3)
```

Therefore any finite multilevel source lowering or enlargement defined on
the common matrix `B_q without source column 0` can be used verbatim on both
sides.  The sole returned block is `z_q -> 3E_q`.  This proves the pointwise
simultaneous algebraic lowering/SKI structure and common finite
determinant-line cancellation.  It also proves the Archimedean bulk identity
for the standard or block-orthogonal target metric described in Section 5.

The coefficient vectors do not depend on `q`:

```text
supp(z_q)={0,6,12,24,30},
coeff(z_q)=(1,2,-3,-2,2),
supp(u_q)={0,1,4,5,18,19,22,23},
coeff(u_q)=(1,-3,-1,3,1,-3,-1,3).
```

Consequently `P_q-I=-z_qu_q` has exactly 40 nonzero entries and maximum
absolute entry 9 in every window.  The full `P_q` retains the growing
identity diagonal and has `rank(S_q)+38` nonzero entries.  Hence the
correction support and row/column sparsity are uniformly bounded, while the
total support of `P_q` is necessarily not constant.

This split does not identify the conormal-totalized production source with
the AFREC exterior-chart source.  No same-object map between those families
has been proved.  Nor does it prove that the original declared Roy `G`
preserves `ker(u_q)`; (8.3) concerns arbitrary finite structures already
defined on its displayed common block.  Therefore (8.1)--(8.3) do not close
the general Roy gap, the weighted T2 Gram problem, the subcritical return
estimate, or Gate I.

## Reproduction

```powershell
python computations/check_t4_actual_endpoint_finite_ski_audit.py
```
