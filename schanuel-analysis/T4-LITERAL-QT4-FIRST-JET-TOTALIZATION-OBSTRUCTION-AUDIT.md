# Literal `q_T4` first-jet totalization obstruction

Date: 2026-11-27

## 1. Verdict

The existing actual-labelled first-conormal/four-face complex cannot be the
missing map in `TotalizedRestrictedRoySurvival`.  This is an all-window rank
obstruction, not an abstract dimension warning.

For the literal production labels

```text
(s,m,k),  0<=s<=q, 0<=m<2, 0<=k<3,
```

the actual coefficient-Toeplitz matrix `Phi_q` has

```text
shape(Phi_q)=(4q+8) x (6q+6),
coker(Phi_q)=Z^2 direct-sum Z/2.                         (1.1)
```

At `(U,V,W)=(3,9,27)`, the evaluated first conormal row is

```text
c=(3,-9,0,0,-3,9).
```

Consequently the degree-one relation differential has image
`3 im(Phi_q)`.  Tensoring with the complete split four-face complex kills
eight of its nine target copies by unit pivots and leaves precisely one
copy.  Therefore the literal totalized endpoint satisfies, for every
`q>=0`,

```text
H_0(Tot_q)
 = coker(d_tot,1)
 = Z^2 direct-sum (Z/3)^(4q+5) direct-sum Z/6.            (1.2)
```

In particular

```text
rank_Q H_0(Tot_q)=2                                      (1.3)
```

independently of the window.  Any map from the operator-Vandermonde Roy
image to this actual `H_0` has rank at most two.  Its third exterior power
is zero.  Hence the growing restricted packet required by
`TotalizedRestrictedRoySurvival` cannot survive in this endpoint.

This does not refute the principal thickening route.  It proves that the
current first-jet endpoint must be replaced by a depth-growing Hasse or
infinitesimal-thickening endpoint before it can serve as `q_T4`.

```text
CURRENT_FIRST_JET_Q_T4_RESTRICTED_SURVIVAL: IMPOSSIBLE_FOR_R_AT_LEAST_3
CURRENT_FIRST_JET_TOTALIZED_FREE_RANK: EXACTLY_2
CURRENT_FIRST_JET_TOTALIZED_SMITH_GROUP: PROVED_ALL_WINDOWS
PRIMITIVE_INTEGRAL_LITERAL_TO_ACTUAL_COMPARISON: IMPOSSIBLE_MOD_3
DEPTH_GROWING_HASSE_Q_T4: NOT_EMITTED
REDUCED_POINT_HASSE_PROLONGATION_GIVES_GROWING_HOMOLOGY: FALSE
TOTALIZED_RESTRICTED_ROY_SURVIVAL: OPEN_AFTER_ENDPOINT_REPLACEMENT
GATE_I: OPEN
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not used.

## 2. Exact production rank and content

Order the target labels as

```text
(t,j,r),  0<=t<=q+1, 0<=j<=1, 0<=r<=1.
```

The two rows `(q+1,0,0)` and `(q+1,1,0)` are identically zero: support of
an ordinary-order-zero row requires `t=s`, while `s<=q`.  Delete these two
rows.  In the remaining `4q+6` rows select the production columns

```text
s=0:  (0,m,k), m=0,1, k=0,1,2;
s>=1: (s,m,k), m=0,1, k=0,1.                             (2.1)
```

The resulting square band matrix has determinant

```text
(-1)^q 2^(q+1).                                          (2.2)
```

This follows by eliminating the two ordinary-jet-one overlap rows at each
successive `s`; the same four-column diagonal block repeats, and the final
two-mode block contributes `-2`.  The initial block contributes `2`.
Thus `rank_Q Phi_q=4q+6`.

The integral reduction is equally simple.  In each successive band, unit
pivots remove four rows and columns.  The terminal six-row block has Smith
form

```text
diag(1,1,1,1,1,2).
```

Therefore

```text
SNF(Phi_q)=1^(4q+5),2,                                   (2.3)
```

which proves (1.1).  The checker reconstructs the literal `phi_entry`
matrix and independently verifies (2.2)-(2.3) on a regression range; the
band elimination above is the all-`q` proof.

## 3. The conormal factor does not add rational directions

The actual degree-one conormal differential is the horizontal block matrix

```text
A_1=[3 Phi_q | -9 Phi_q | 0 | 0 | -3 Phi_q | 9 Phi_q].   (3.1)
```

Every block is divisible by `3 Phi_q`, and the first block is exactly
`3 Phi_q`.  Hence, as integral sublattices,

```text
im(A_1)=3 im(Phi_q).                                     (3.2)
```

Scaling the nonzero Smith factors in (2.3) gives

```text
SNF_nonzero(A_1)=3^(4q+5),6,                             (3.3)
coker(A_1)=Z^2 direct-sum (Z/3)^(4q+5) direct-sum Z/6.
```

This is stronger than observing that the conormal row has content three:
it identifies the complete image lattice.

## 4. Four-face totalization leaves one copy

For the complete four-face differential

```text
d_K: Z^12 -> Z^9,
```

the literal Smith form is

```text
SNF(d_K)=1^8,0.                                          (4.1)
```

The degree-one total differential is

```text
d_tot,1=[I_9 tensor A_1 | d_K tensor I_(4q+8)].           (4.2)
```

Apply unimodular source and target transformations putting `d_K` in (4.1).
Eight target copies acquire identity blocks and disappear from the
cokernel.  The remaining target copy sees exactly `A_1`.  Thus

```text
coker(d_tot,1) isomorphic to coker(A_1),                  (4.3)
```

which proves (1.2) without forming the large totalized matrix.  At `q=2`,
(1.2) is exactly the previously computed
`Z^2 direct-sum (Z/3)^13 direct-sum Z/6`.

The distinction between `T_0` and `H_0` matters.  Mapping raw values only
into the free group `T_0` can retain many coordinates, but it is not an
arithmetic endpoint: it has not quotiented relation/conormal/four-face
boundaries.  Every consumer that kills those boundaries factors through
`H_0`, where (1.3) applies.

## 5. The earliest integral chain-map obstruction

There is also an obstruction before common-bulk cancellation.  The literal
repaired B/R production complexes admit rational chain comparisons with the
actual conormal complex, but no primitive integral comparison preserving the
evaluation row.

Indeed every actual raw boundary in (3.1) is divisible by three.  The
literal column labelled `(0,0,0)` has primitive evaluated boundary `1`
modulo three.  An integral identity

```text
d_actual J_1 = J_0 d_literal,
epsilon_actual J_0 = epsilon_literal                     (5.1)
```

would send a 3-divisible left side to this nonzero residue, a contradiction.
The existing rational lift has denominator three.  Clearing it produces a
controlled isogeny, but its target comparison has no unit pivot and cannot
be used as a based `Cone(id)` cancellation.  Thus even before the rank-two
homology obstruction, the current literal candidate does not emit the
primitive integral `q_T4` required by the theorem.

## 6. Merely increasing the evaluated Hasse order still fails

The existing all-order `J_h(K(f))` constructor is an honest chain complex,
but specializing it at the reduced relation point does not create `h+1`
independent normal layers.  This is already exact for one smooth principal
relation.

Let

```text
f^[a]=theta^a f,       f(z)=0,       theta f(z)!=0.
```

In the Hasse basis `0<=b,r<=h`, its degree-one differential is

```text
J_h(d_f)[r,b]=binom(r,b) f^[r-b](z),   b<=r.              (6.1)
```

The diagonal is zero.  The first subdiagonal is

```text
J_h(d_f)[b+1,b]=(b+1) theta f(z),                         (6.2)
```

so it has rank exactly `h` and

```text
dim_Q coker J_h(d_f)|_z=1                                (6.3)
```

for every `h`.  More generally, if the first nonzero normal derivative has
fixed order `nu`, the cokernel dimension is `nu`, not `h+1`.

Over `Q`, Kunneth for the tensor product with the production complex gives

```text
H_0(Phi_q tensor J_h(K(f))|_z)
 =H_0(Phi_q) tensor H_0(J_h(K(f))|_z).                   (6.4)
```

For a smooth principal relation the right factor has dimension one, while
`H_0(Phi_q)` has dimension two by (1.1).  Thus its totalized free rank is
still two for every Hasse depth.  Increasing the order in the already
evaluated Hasse--Koszul complex is therefore not the required theta
multiplicity lift.

The growing object in the principal `Theta_H` theorem is instead the
nonreduced thickening `S/(f^H)` together with its separate normal-layer
readouts.  Evaluation on `S/(f)` kills all positive layers.  The order of
operations is essential:

```text
retain f-adic layers -> totalize -> construct normal return              viable target;
evaluate on f=0      -> prolong Hasse -> take H_0                        fixed rank.
```

## 7. What a viable replacement must change

The fixed first-conormal complex cannot be repaired by adding more
multiplier-window labels: (1.3) is independent of `q`.  A viable map must
change the relation fibre itself.  The minimal replacement contract is

```text
DepthGrowingHasseQT4(N,p,P_i):
  relation_fibre    S/(p^H), its Rees object, or a derived Hasse object
                   retaining H distinct normal layers before evaluation,
                   with H=N^(rho+o(1));
  coefficient_map  the literal Theta_H/operator-Vandermonde image of the
                   same selected Roy polynomials P_i;
  totalization      complete signed production/conormal/four-face maps on
                   that depth-H fibre;
  homology_rank     rank at least r after all boundaries, not merely in T0;
  integral_owner    Smith/Pluecker content in the saturated depth-H lattice;
  comparison        primitive based map, or a charged isogeny whose factor
                   remains subcritical and whose consumer descends;
  metric_return     the actual weighted T2 pullback and arithmetic minor.
```

The existing `Theta_H` rank theorem supplies the first two items only for a
principal thickening before this totalization.  No current file binds it to
the all-boundary `H_0` in (7.1).  Consequently the correct next target is a
depth-growing homology computation, not another rank test on the current
first-jet complex.

## 8. Reproduction

Run

```powershell
python computations/check_t4_literal_qt4_first_jet_totalization_obstruction.py
```

The checker uses the literal production and four-face constructors.  It
checks the two forced zero rows, the explicit minor determinant, the Smith
pattern, the equality `im(A_1)=3 im(Phi_q)`, the four-face unit Smith block,
the all-window group formula on finite regressions, the exterior-rank
obstruction, the reduced-point all-Hasse fixed-rank formula, the mod-three
comparison witness, and all status anchors.  It never constructs a matrix
larger than `48 x 66`.
