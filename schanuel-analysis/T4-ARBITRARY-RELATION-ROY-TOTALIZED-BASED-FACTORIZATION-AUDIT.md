# T4 arbitrary-relation Roy totalized based-factorization audit

Date: 2026-11-27

## 1. Verdict

There is a precise localized based factorization for a **hypothetical
multivariate Roy packet**, but the current scalar Roy packet cannot be its
source when the returned normal rank is greater than one.

Let a generic-LCI chart have a selected rank-`r` conormal basis
`f_1,...,f_r`, selected Roy axes `delta_1,...,delta_r`, and transverse
Jacobian block

```text
J=(delta_i f_j mod p)_(1<=i,j<=r),    Delta=det J != 0.       (1.1)
```

In total degree `h`, use the same ordered monomial labels `beta`, `|beta|=h`,
on a multivariate Roy jet block and on `Sym^h(p/p^2)`.  Labelled placement is
literally the identity.  The returned Hasse readout is `Sym^h J`, and

```text
det(Sym^h J)=Delta^binom(h+r-1,r).                         (1.2)
```

Consequently the complete prefix `0<=h<H` has the single Jacobian-minor
owner

```text
Delta^E(r,H),   E(r,H)=binom(H+r-1,r+1).                  (1.3)
```

For `r=1`, `Delta=u=delta(f) mod p` and (1.3) is exactly
`u^(H(H-1)/2)`.  Thus the principal transverse owner is the rank-one case of
the Jacobian-minor owner, not an additional factor to multiply into it.

The production, Koszul/Spencer and four-face labels can be carried unchanged:
on any fixed labelled finite window `Lambda`, the readout is

```text
I_Lambda tensor direct_sum_(h<H) Sym^h J,                 (1.4)
```

so its top exterior is the same labelled exterior and has owner
`Delta^(|Lambda| E(r,H))`.  This statement neither changes columns nor hides
a basis reduction.  It is only a relation-side factorization; it presupposes
one independent analytic coordinate for every symmetric label.

The existing scalar Roy packet fails that prerequisite structurally.  At a
fixed node `m` and total order `h`,

```text
delta^alpha q_(m,k)=m^alpha q_(m,k+h),   |alpha|=h,       (1.5)
```

so all `binom(h+r-1,r-1)` rows have rank at most one.  Already for `r=2`,
`h=1` the desired two-coordinate block has only one scalar coordinate.  With
the two axis nodes, degree two is still deficient: the mixed row vanishes and
the three symmetric labels have rank at most two.  Koszul or four-face
totalization only tensors these values with algebraic labels; it cannot create
missing independent analytic coordinates.

There is also no universal integral repair.  For the universal one-axis row
`K=(a,b)`, a polynomial section would require `ax+by=1` in `Z[a,b]`, which is
impossible after setting `a=b=0`.  On the chart `a!=0`, the section uses
`a^(-1)` and degree `h` uses `a^(-h)`.  Hence a chosen minor and its powers
are unavoidable unless that minor is an integral unit.

```text
LOCALIZED_MULTIGENERATOR_GRADED_PLACEMENT:             PROVED_IDENTITY
DEGREE_H_RETURN_MATRIX:                                SYM_H_J
DEGREE_H_JACOBIAN_DETERMINANT_EXPONENT:                BINOM_H_PLUS_R_MINUS_1_R
PREFIX_JACOBIAN_DETERMINANT_EXPONENT:                  BINOM_H_PLUS_R_MINUS_1_R_PLUS_1
PRINCIPAL_TRANSVERSE_OWNER_RECOVERED:                  u_TO_H_H_MINUS_1_OVER_2
SAME_LABELLED_WINDOW_EXTERIOR_OWNER:                   PROVED_KRONECKER_POWER
UNIVERSAL_INTEGRAL_SECTION_WITHOUT_MINOR_INVERSION:    FALSE
SCALAR_ROY_FULL_SYMMETRIC_PROVIDER:                    IMPOSSIBLE_R_GT_1
TOTALIZATION_CREATES_ANALYTIC_RANK:                    FALSE
REQUIRED_NEW_PROVIDER:                                 MULTIVARIATE_OR_TENSORIZED_ROY
ARBITRARY_RELATION_TOTALIZED_BASED_FACTORIZATION:      CONDITIONAL_ON_NEW_PROVIDER
SCHANUEL_PROVED:                                       FALSE
```

## 2. Based matrix and exact owner

At a smooth LCI point, the associated graded relation algebra is

```text
gr_p(S) = Sym_(S/p)(p/p^2).                            (2.1)
```

After choosing the `r` conormal columns and `r` axes in (1.1), degree `h`
has the common based index set

```text
B_h={beta in N^r: |beta|=h}.                           (2.2)
```

A multivariate ordinary Roy packet `j_(beta)` can therefore be placed as
`j_(beta)[f^beta]`; this is the identity in the bases (2.2).  Polarized Hasse
readout acts by `Sym^h J`.  If the eigenvalues of `J` are `lambda_i`, the
eigenvalues of `Sym^h J` are `lambda^beta`.  Every `lambda_i` occurs with
total exponent

```text
(h/r)|B_h|=binom(h+r-1,r),                              (2.3)
```

which proves (1.2).  The hockey-stick identity gives

```text
sum_(h=0)^(H-1) binom(h+r-1,r)=binom(H+r-1,r+1),       (2.4)
```

proving (1.3).  Formula (1.4) then follows without a change of the production
labels.  Its determinant is the `|Lambda|`-th power of (1.3), exactly as the
top exterior of a Kronecker repetition requires.

This also fixes ownership: localizing by `Delta` permits a based inverse, but
descending it costs precisely the powers in (1.2)-(1.3).  One may not charge
both `Delta^E` and a separate `u^(H(H-1)/2)` for the same rank-one block.

## 3. Why the scalar packet cannot be totalized into the missing block

For two axes and a fixed node, order one gives the column

```text
q_(m,k+1) (m_1,m_2)^T,                                 (3.1)
```

whose rank is at most one, while `Sym^1` has rank two.  Adding the two pure
axis nodes does not supply the mixed degree-two coordinate.  In the ordered
basis `(2,0),(1,1),(0,2)` their value matrix has the form

```text
[ q_1  0 ]
[  0   0 ]
[  0  q_2],                                           (3.2)
```

of rank at most two rather than three.

The total differential in the production Hasse--Koszul construction is
built from Kronecker products with identity matrices on the fibre labels.
Replacing a rank-one analytic value block by several labelled copies does
not increase the rank of the analytic evaluation map on the same raw Roy
column.  Thus a square exterior obtained by counting the copies would be a
changed-owner exterior, not the original Roy-small exterior.

## 4. Required provider

An `IntegralMultivariateRoyProvider(r,H,Lambda)` must supply, on the same raw
finite window:

1. independent linear analytic coordinates indexed by every `beta` in
   (2.2), rather than labelled copies of one scalar value;
2. Roy-small bounds for their same top exterior;
3. an integral based placement into the selected conormal block;
4. the one-time `Delta^E` descent cost and all production-window repetitions;
5. compatibility with saturation, boundary faces and the weighted metric.

A genuinely multivariable auxiliary polynomial could satisfy item 1.
Tensor products of scalar values also create mixed labels, but are nonlinear
in the original coefficient lattice and therefore require a new height and
Minkowski argument.  Neither provider presently exists.  The relation-side
matrix theorem is proved; the arbitrary-relation Roy factorization remains
conditional, and Schanuel's conjecture is not proved.

## 5. Reproduction

Run:

```powershell
python computations/check_t4_arbitrary_relation_roy_totalized_based_factorization.py
```

The checker verifies symmetric-power determinant exponents, the prefix
identity, labelled-window Kronecker ownership, the rank-one/rank-two scalar
obstructions, unavoidable minor inversion and the report contract.

