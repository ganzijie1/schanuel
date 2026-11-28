# T4 rank-two fixed B3 exterior: Taylor-short-space countermodel

Date: 2026-11-27

## 0. Verdict

The two-variable Taylor-box theorem does **not** force its short space to
have a nonzero exterior on the prescribed six low multijet labels

```text
B3={(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)}.           (0.1)
```

This failure occurs inside the literal integral coefficient lattice and at
an actual Roy exponential coordinate.  Fix one grid node whose first
exponential coordinate is the integer

```text
c=3*2^m,                                             (0.2)
```

and use the rank-two lattice

```text
P_(A,B)=Z{X_1^a1 X_2^a2 Y_1^b1 Y_2^b2:
             0<=a_j<=A, 0<=b_j<=B}.                 (0.3)
```

For `B>=3`, the integral sublattice

```text
I_c^3=(Y_1-c)^3 Z{X_1^a1 X_2^a2 Y_1^b1 Y_2^b2:
                    0<=a_j<=A, 0<=b1<=B-3, 0<=b2<=B} (0.4)
```

has asymptotically full rank, supports the same Taylor-box construction,
and is annihilated by every B3 multijet at that node.  Hence one may obtain
arbitrarily many independent Roy-small columns whose prescribed B3 wedge is
identically zero.

This refutes a universal or automatic fixed-label-survival claim.  It does
not prove that no different, transverse choice of six Roy-small vectors
exists.  Such a choice needs an additional quotient-aware inhomogeneous
selection theorem.

```text
FIXED_B3_WEDGE_FOR_EVERY_TAYLOR_SHORT_SPACE:          FALSE
INTEGRAL_TRIPLE_NODE_IDEAL_COUNTERSPACE:              PROVED
COUNTERSPACE_USES_SAME_COEFFICIENT_LATTICE:           TRUE
COUNTERSPACE_TAYLOR_BOX_EXPONENT_BUDGET:              STRICTLY_FEASIBLE
NONLINEAR_SCALAR_VALUE_PRODUCTS_USED:                 FALSE
PRESCRIBED_B3_SIX_VECTOR_SELECTION:                   OPEN
FIXED_B3_SAME_LABELLED_EXTERIOR_SURVIVAL:             OPEN
MULTIVARIATE_ROY_HALO_PROVIDER:                       OPEN
SCHANUEL_PROVED:                                      FALSE
```

## 1. Exact six-row annihilation

Use the commuting integral derivations

```text
D_j=partial_(X_j)+Y_j partial_(Y_j).                 (1.1)
```

Let the selected node have coordinates
`(xi_1,xi_2,c,c_2)`, where the `xi_j` may be transcendental.  Put
`F=Y_1-c`.  Since

```text
D_1 F=Y_1,       D_2 F=0,                            (1.2)
```

Leibniz's rule shows

```text
D_1^r(F^3 Q) is divisible by F^(3-r),  0<=r<3.      (1.3)
```

The operator `D_2` preserves every power of `F`.  Therefore, for every
`beta=(beta_1,beta_2)` with `|beta|<3`,

```text
(D^beta(F^3Q))(xi_1,xi_2,c,c_2)=0.                  (1.4)
```

All six prescribed rows vanish on (0.4), so

```text
wedge^6(pr_B3 Phi_analytic(S))=0                     (1.5)
```

for every `S subset (I_c^3)_Q`.  This is one linear map on one coefficient
lattice.  No product of evaluated scalar values is involved.

The full B3 map itself is not degenerate.  On the six columns
`X^gamma`, `|gamma|<3`, its determinant is `4`, as in the finite rank-two
prototype.  Thus (1.5) is a positional failure of the short space, not a
rank defect of the six labels.

Nor is (0.4) killed at every node.  At a node with first exponential
coordinate `c'!=c`, its order-zero value contains `(c'-c)^3 Q`, which is
nonzero for suitable `Q`.  The counterspace is compatible with multinode
analytic sampling; it only loses the prescribed fixed-node B3 frame.

## 2. Exact rank cost

The ambient and triple-ideal ranks are

```text
L=(A+1)^2(B+1)^2,
L_I=(A+1)^2(B-2)(B+1),
codim(I_c^3)=3(A+1)^2(B+1).                          (2.1)
```

Multiplication by `(Y_1-c)^3` is injective over `Z`: the leading `Y_1^3`
coefficient is one.  It is therefore an honest sublattice of (0.3), not a
rational replacement.

For the active exponents

```text
(a,b,h,k,d,u)=(6/5,3/5,32/25,33/50,1,27/20),        (2.2)
```

the relevant powers are

```text
rank P:                       2a+2b=18/5,
codim(I_c^3):                 2a+b=3,
Taylor-box exceptional codim: 3u-d=61/20.            (2.3)
```

Both losses in (2.3) are strictly below `18/5`.  In particular,

```text
L_I-O(N^(61/20+o(1))) >> 6.                          (2.4)
```

Running the affine-fibre Taylor-box argument on this anisotropic coefficient
cube (only the first `Y` bound is reduced from `B` to `B-3`) therefore still
gives an asymptotically full independent family;
multiplication by the monic factor preserves independence.

The volume inequality is unchanged at leading order:

```text
L_I Delta has exponent 2a+2b+d=23/5,
V^3 has exponent 3u=81/20,
23/5-81/20=11/20>0.                                  (2.5)
```

Thus the counterspace is not too small to support the proven polydisc halo.

## 3. Height and polydisc costs

The coefficient `l1` multiplier of the factor is exactly

```text
|| (Y_1-c)^3 ||_1=(1+|c|)^3.                         (3.1)
```

For Roy nodes `c=3*2^m`, `m<=K`, its logarithm is `O(K)`.  Along the
trajectory `Y_1=exp(z_1)` on an outer bidisc of radius `R=O(K)`,

```text
log ||(exp(z_1)-c)^3|| <=3 log(exp(R)+|c|)=O(K).      (3.2)
```

This cost has exponent `k=33/50<u=27/20` and is also below the already
budgeted basis-growth exponent `b+k=63/50`.  Starting with the factor-free
Taylor remainder at `exp(-2N^(u+o(1)))`, multiplication still leaves
`exp(-N^(u+o(1)))` on the inner bidisc and hence at every grid multijet.
The same grid, norm, height bound and coefficient lattice are retained.

## 4. Why additive binning does not make six vectors

The affine-box proof is homogeneous: points occupying one analytic box give
small **differences**.  It controls the codimension of their span, but not
its position relative to the fixed quotient

```text
P_(A,B) -> P_(A,B)/(Y_1-c)^3.                        (4.1)
```

Running exactly the same binning inside (0.4) produces a large occupied
fibre whose every difference has zero B3 read.  Adding the six B3 values to
the list of small-coordinate bins only makes these values close; on (0.4)
they are already exactly equal to zero.  It cannot create independent
residue classes in (4.1).

A valid six-vector construction must instead prescribe six independent
2-jet residues modulo `(Y_1-c)^3` and solve six simultaneous
**inhomogeneous** approximation problems while keeping all grid values
small.  Equivalently it needs a covering-radius, restricted-invertibility,
or quotient-balanced fibre theorem for the actual exponential sampling
map.  Neither the present pigeonhole count nor injectivity of the full
sampling matrix supplies this.

## 5. Scope

The countermodel proves

```text
Taylor-box halo + many independent columns
  does not imply fixed-B3 exterior survival.          (5.1)
```

It does not prove

```text
every Roy-small family has zero fixed-B3 exterior.    (5.2)
```

Consequently the fixed-label provider remains open rather than false as an
existential theorem.  What is false is its claimed automatic derivation
from dimension, affine-fibre binning, or the present Taylor-box halo.

## 6. Reproduction

Run:

```powershell
python computations/check_t4_r2_fixed_b3_taylor_shortspace_nogo.py
```

The checker builds the literal four-variable coefficient lattice, the six
ordinary invariant-jet rows, and the integral multiplication columns for
`(Y_1-c)^3`.  It verifies exact six-row annihilation, injectivity and rank of
the ideal block, nonvanishing at a second node, the independent determinant
`4` of the full B3 map, and every exponent and height inequality above.
