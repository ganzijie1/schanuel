# Relation-free one-axis T2--T4 Spencer bridge

Date: 2026-11-25

## 1. Scope

This note proves the first concrete part of the endpoint identification.  It
works after all of the following restrictions:

```text
one orbit axis;
no relation resolution C_rel;
one fixed multiplier/jet rectangle;
the normalized Rees variable U is retained;
the target is taken before the T4 high-bulk contraction.              (1)
```

Within (1), the normalized mixed packet and the pure-Euler packet underlying
`Phi_q` are explicitly chain homotopic by an integral source change.  The
constant class can also be sent to `e_(0,0)` by an explicit integral color
difference.  The natural central evaluation map is, however, not generally
unimodular and none of these changes is an archimedean isometry.  Thus the
result is an exact rational/chain bridge, not yet the full integral metrized
T2--T4 identification.

## 2. The pure packet is exactly `Phi_q`

Let

```text
V=direct_sum_(j=0)^B Z[U][N]/(N^(A+1)),
J=S+N,                 S|V_j=j,
A_U=2^S exp(UN),       v=(1,...,1).
```

Use ordinary jet coordinates, so the factorials in the truncated exponential
are absorbed by the row coordinate.  For an orbit node `m` and Euler order
`k`, put

```text
p_(m,k)(U)=A_U^m J^k v.                              (2)
```

Its `(j,r)` coordinate is

```text
p_(m,k)[j,r]
 =2^(mj) sum_(u=0)^r binom(r,u)m^u(k)_(r-u)
                         j^(k-r+u) U^u,              (3)
```

where terms with `r-u>k` vanish.  If a source multiplier is `U^s`, the
coefficient of `U^t` in (3) is, with `u=t-s`,

```text
2^(mj) binom(r,u)m^u(k)_(r-u)j^(k-r+u).              (4)
```

This is exactly the defining entry of the T2 coefficient-Toeplitz matrix
`Phi_q`.  Consequently the relation-free pure fold

```text
F_pure((b_(m,k)))=sum_(m,k) b_(m,k)(U)p_(m,k)(U)     (5)
```

has coefficient matrix `Phi_q`, with no row or column permutation hidden in
the statement.

Formula (3) also has the bivariate interpretation

```text
D_U=partial_X+U Y partial_Y,
p_(m,k)[j,r]=D_U^r(X^kY^m)|(X,Y)=(j,2^j).            (6)
```

Thus multiplication by the spectral symbol `X` is the coefficient model of
the Euler operator `J=W partial_W`; this is why the T2 exponent `k` is the
pure-Euler jet index in the one-axis T4 symbol.

## 3. Exact normalized mixed-to-pure chain identity

Let

```text
E_U=U partial_U.                                      (7)
```

This is the normalized Rees operator called `N=z partial_Z` in the T4
ledger.  It commutes with `J`.  For each node `m`, define the normalized
mixed packet and pure packet by

```text
q_(m,k)=(E_U+J)^k p_(m,0),
v_(m,r)=J^r p_(m,0)=p_(m,r).                          (8)
```

Then

```text
q_(m,k)=sum_(r=0)^k binom(k,r)E_U^(k-r)v_(m,r).       (9)
```

For `a>=1`, define the Euler--Spencer homotopy

```text
h_a(b,f)=sum_(h=0)^(a-1)(-1)^h
                  (E_U^h b)(E_U^(a-1-h)f),
h_0=0.                                                (10)
```

Since `E_U` is a derivation, adjacent terms telescope and give the exact
cell identity

```text
b E_U^a f-(-1)^a(E_U^a b)f=E_U h_a(b,f).             (11)
```

For a finite source packet `b=(b_(m,k))`, put

```text
(Theta_X b)_(m,r)
 =sum_(k=r)^K (-1)^(k-r)binom(k,r)
                    E_U^(k-r)b_(m,k),                (12)

H(b)=sum_(m,k)sum_(r=0)^k binom(k,r)
                    h_(k-r)(b_(m,k),v_(m,r)).        (13)
```

Substituting (9) into the mixed fold and applying (11) term by term proves

```text
F_mix(b)=F_pure(Theta_X b)+E_U H(b).                  (14)
```

This is the desired relation-free one-axis Spencer square.  It is stronger
than a rank or Smith comparison: every multiplier, node, and jet cell is
accounted for with its exact binomial coefficient and sign.

On a multiplier monomial `U^s`, (12) is the finite matrix

```text
Theta_X(s)[r,k]
 =(-1)^(k-r)binom(k,r)s^(k-r),       r<=k.            (15)
```

It is integral unitriangular and has determinant one.  Its inverse is the
same formula without the sign.  Hence `Theta_X` is an automorphism of every
fixed integral multiplier/jet rectangle; no multiplier degree exits the
window.

The strict diagram is therefore obtained after quotienting the target by
the Euler differential:

```text
 X_mix  ---------------- F_mix ---------------->  Y/E_UY
   | Theta_X                                      ||
   v                                              ||
 X_pure ---------------- F_pure --------------->  Y/E_UY.       (16)
```

Before quotienting, (16) commutes by the explicit chain homotopy (13).

Over `Z`, quotienting by `E_U` is not a cost-free rational operation.  In
the coefficient basis `1,U,...,U^T`, its matrix is

```text
diag(0,1,2,...,T).                                   (17)
```

Thus the cokernel has one free constant class and torsion
`direct_sum_(t=2)^T Z/tZ`.  This is precisely an Euler endpoint and must
remain in the finite-place ledger.  Over the coefficient Euclidean metric,
the free constant summand is orthogonal to the positive-degree summands.

## 4. The constant class and the target coordinate

Let `P_(A,B)` have monomial basis `X^kY^m`, and let the central divided-jet
evaluation be

```text
V_0(P)_(j,r)=partial_X^r P(j,2^j)/r!.                (18)
```

It is integral and invertible over `Q`.  The natural polynomial constant is
not a standard T2 coordinate:

```text
V_0(1)=sum_(j=0)^B e_(j,0).                          (19)
```

Define the consecutive color-difference matrix

```text
(Delta y)_0=y_0,
(Delta y)_j=y_j-y_(j-1),       1<=j<=B,              (20)
```

and apply it separately on every jet layer.  It lies in `GL_Z`, and

```text
Delta V_0(1)=e_(0,0).                                (21)
```

Thus, before the relation factor is restored, the exact target choice is

```text
(J0,d)=(0,0),
Theta_Y=Delta V_0.                                   (22)
```

If T4 has already been written in the central jet-data lattice, `V_0` is
omitted and `Theta_Y=Delta`.

The color difference is controlled but not isometric:

```text
||Delta||_2<=2,
||Delta^(-1)||_2<=B+1.                               (23)
```

More importantly, `V_0` is not generally an integral equivalence.  The
smallest transparent example is `(A,B)=(0,2)`, where

```text
V_0=
[1 1  1
 1 2  4
 1 4 16],
det V_0=6.                                           (24)
```

The difference map sends the constant column `(1,1,1)^T` to `e_(0,0)`, but

```text
det(Delta V_0)=6.                                    (25)
```

Hence the natural T4 polynomial lattice and the T2 jet-data lattice are
already different at this relation-free one-axis fiber.  Their rational
objects are identified, and the target class is identified, but the integer
lattices are not.  The full-lattice Smith content must therefore be retained
in any chain-level comparison.  It must not, however, be charged
automatically to the selected rank-one certificate: after the difference
map, the constant line lands primitively and its source preimage is
unchanged.  The exact Smith form and this distinction are proved in
`T2-T4-EVALUATION-LATTICE-SATURATION.md`.

## 5. Archimedean cost in this restricted theorem

For `0<=s<=q`, the absolute column sums of (15) are bounded by

```text
(1+s)^k<=(q+1)^(K-1).
```

The same bound holds for the inverse, up to a factor `K` in the row norm.
For example,

```text
cond_2(Theta_X)
 <=K (q+1)^(2(K-1)).                                  (26)
```

This is an explicit polynomial-exponential-in-jet-order coordinate cost,
not an isometry.  Formula (23) gives the separate color-difference cost.
For an ambient target-coordinate comparison, the central evaluation still
has a nontrivial condition number and belongs to the T2
central-frame/spectral conditioning ledger.  For the intrinsic rank-one
quotient norm, by contrast, the affine source solution sets before and after
evaluation are literally equal; hence central evaluation contributes exactly
factor `1`.  Equation (24) rules out an ambient integral isomorphism, not this
more precise certificate equality.

## 6. Minimal incompatibilities ruled out

Three shortcuts are now rigorously excluded.

1. **Strict mixed=pure equality is false.**  Equation (14), not equality of
   the two folds, is the correct statement.  Even a one-cell packet can have
   a nonzero `E_U H` term.
2. **The natural constant is not a standard target.**  For `B>=1`, (19) is
   not any single `e_(J,d)`; the difference map (20) is necessary.
3. **Target identification is not lattice identification.**  Equation (24)
   is an exact index-six counterexample to unimodularity.

These failures do not refute a T2--T4 bridge.  They determine the exact
source change, target change, chain homotopy, and finite index which that
bridge must contain.

## 7. Exact theorem before restoring the relation factor

Combining the preceding sections gives:

> **Relation-free one-axis bridge.**  For every fixed finite multiplier,
> orbit-node, and jet window, the normalized Rees mixed fold is integrally
> chain homotopic to the pure-Euler coefficient-Toeplitz map `Phi_q` by the
> source automorphism (12) and homotopy (13).  On the free constant Euler
> endpoint, the central evaluation followed by consecutive color difference
> sends the polynomial constant class to `e_(0,0)`.  This is a rational
> chain identification of the full endpoint spaces, with full-lattice Smith
> defect given by `V_0`.  On the selected primitive constant line, however,
> it induces an exact equality of the integral rank-one certificate
> subquotients and of their minimum source norms.  Thus the certificate line
> has finite and intrinsic archimedean cost `1`; only an ambient-coordinate
> comparison uses the combined condition number of `Theta_X`, `Delta`, and
> `V_0`.

The theorem does not contain `C_rel`, the relation-derived endpoint, the
homological perturbation contraction `h_infty`, or its four returned faces.
Restoring those pieces requires proving that the relation lift commutes with
(12)--(22), and that the extra faces map to the selected T2 bulk-cokernel
classes.  This is the remaining full endpoint-identification theorem.

## 8. Reproducer

`computations/t2_t4_relation_free_spencer.py` verifies with exact symbolic
coefficients:

1. every entry of the coefficient-Toeplitz formula (4);
2. the full symbolic identity (14) on a nontrivial finite packet;
3. determinant one of (15) on every multiplier degree in the test window;
4. the constant-class identity (21);
5. the exact determinant-six lattice obstruction (24)--(25).

The checker uses no numerical approximation and no large symbolic inverse.
