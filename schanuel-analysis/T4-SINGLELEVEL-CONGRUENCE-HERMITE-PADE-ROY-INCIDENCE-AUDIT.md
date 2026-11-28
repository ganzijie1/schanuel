# Single-level congruence-constrained Hermite--Pade Roy incidence

Date: 2026-11-28

## 0. Verdict

At one fixed production level, the actual problem can be reduced exactly to
one affine closest-vector constant on the saturated Hermite--Pade kernel.
Let

```text
J_T:E=Z^D -> Z^T,
F=ker J_T,
V:Z^d ~= F -> E                                      (0.1)
```

where the columns of `V` are a saturated integer kernel basis.  Let `U` be
the full normalized coefficient/nonorigin-halo observation matrix after the
same based source has been chosen, so the Roy body is

```text
K={x in F_R: ||Ux||_infinity<=1}.                    (0.2)
```

For a proposed marked residue `g mod 16E`, first check `J_Tg=0 mod 16`.
Failure already excludes the cylinder.  If it passes, compute its Bockstein

```text
beta_16(g)=[J_Tg/16] in coker J_T.                   (0.3)
```

If `beta_16(g)!=0`, the cylinder misses `F` before any metric question.  If
it vanishes, choose one exact lift `x_g=g+16r in F`, write `x_g=Vt_g`, and
define

```text
kappa_16(U,V,t_g)
 =min_(z in Z^d)||UV(t_g+16z)||_infinity.            (0.4)
```

Then, for every shrink factor `C`,

```text
(K/C) intersect (g+16E) != empty
  iff kappa_16(U,V,t_g)<=1/C.                         (0.5)
```

This is the exact single-level same-owner incidence constant.  It contains
no volume heuristic and is independent of the chosen kernel basis and lift.

There are two new structural reductions.

1. The origin matrix modulo 16 uses only the first six `Z`-degree layers:

   ```text
   J_T mod 16 factors through coefficients with 0<=i<=5. (0.6)
   ```

   Indeed `(h)_i=i! binom(h,i)` is divisible by `16` for every `i>=6`.
   Thus mod-16 compatibility can be searched in at most `6(B+1)` active
   columns plus free high layers.  This does not make the Bockstein vanish.

2. After restriction to `F`, every origin observation row is identically
   zero:

   ```text
   J_TV=0.                                            (0.7)
   ```

   Hence the integer triangular origin block cannot participate in an
   invertible row selection for `UV`.  Every positive incidence theorem must
   be conditioned by coefficient rows and genuine nonorigin halo rows.  This
   rules out a proposed shortcut that uses Smith/Hermite conditioning of
   `J_T` as though it were conditioning of the restricted Roy body.

The closest-vector constant admits an actual-transpose lower certificate.
Put `A=UV`.  For `y in Z^d`, define

```text
omega_A(y)=min{||lambda||_1:A^T lambda=y}.            (0.8)
```

Then

```text
kappa_16 >=
 delta_16(A,t_g)
 :=sup_(y in Z^d, omega_A(y)>0)
   dist(<y,t_g>,16Z)/omega_A(y).                      (0.9)
```

Therefore `delta_16>1/C` is a rigorous certificate that the actual marked
cylinder is absent.  An explicit `z` with norm at most `1/C` is a rigorous
hit certificate.  Compact-support Poisson summation supplies a third,
target-specific positive certificate if neither direct certificate is easy.

For the desired direct-span compiler, take `C=8s`.  The remaining statement
is exactly

```text
beta_16(g_N)=0 and kappa_16(U_N,V_N,t_(g_N))<=1/(8s_N). (0.10)
```

Current work does not supply an active growing-`W` marked class satisfying
the first clause uniformly, nor a bound for the second clause.  The fixed
seed and its `Z^r` block do not fit the active degree/depth box.  Thus the
single-level gate has been reduced to a computable constant, but actual
same-owner incidence and Schanuel's conjecture remain open.

```text
MOD16_ORIGIN_MATRIX_USES_ONLY_SIX_Z_LAYERS:           PROVED
BOCKSTEIN_FIRST_GATE:                                 EXACT
SATURATED_KERNEL_AFFINE_PARAMETERIZATION:             PROVED
SINGLELEVEL_INCIDENCE_CONSTANT_KAPPA16:               DEFINED
KAPPA16_LE_1_OVER_C_IFF_ACTUAL_HIT:                  PROVED
ORIGIN_ROWS_VANISH_ON_RESTRICTED_KERNEL:              PROVED
ORIGIN_SMITH_CONDITIONS_RESTRICTED_ROY_ROW_BASIS:     FALSE
ACTUAL_TRANSPOSE_DUAL_LOWER_CERTIFICATE:              PROVED
EXPLICIT_PRIMAL_VECTOR_UPPER_CERTIFICATE:             PROVED
ACTIVE_GROWING_W_MARKED_BOCKSTEIN_LIFT:               OPEN
ACTIVE_KAPPA16_LE_1_OVER_8S:                          OPEN
SINGLELEVEL_SAME_OWNER_MOD16_INCIDENCE:               OPEN
SCHANUEL_PROVED:                                      FALSE
```

## 1. Six-layer localization modulo 16

In coefficient order `(i,j)`, the origin matrix is

```text
J_T[h;(i,j)]=0                         if h<i,
              (h)_i j^(h-i)           if h>=i.       (1.1)
```

For `i>=6`,

```text
(h)_i=i! binom(h,i),
v_2(i!)>=v_2(6!)=4.                                  (1.2)
```

Every such column is zero modulo 16.  Thus

```text
J_T mod 16 = J_T mod 16 composed with pi_(i<=5).      (1.3)
```

This is uniform in `A,B,T`.  In the active box it reduces the nontrivial
mod-16 jet matrix from `(A+1)(B+1)` columns to at most `6(B+1)`, whose rank
scale has exponent `3/5`, not `9/5`.

The reduction applies only to the first congruence test.  Dividing
`J_Tg` by 16 exposes the integral vector in (0.3), and its membership in
`im J_T` depends on the full Smith image.  Finite calculations already show
that this Bockstein can vanish at one cutoff and fail at the next.  Therefore
(1.3) is not an all-depth lifting theorem.

## 2. Exact affine parameterization inside the kernel

The kernel `F` is saturated: if `nx in F`, then
`nJ_Tx=0` in the torsion-free group `Z^T`, hence `J_Tx=0`.  Choose a
`Z`-basis `V` of `F`.

If `beta_16(g)=0`, equation (0.3) gives `r in E` such that

```text
x_g=g+16r in F.                                      (2.1)
```

Every other point of `F` in the same ambient cylinder has the form

```text
x=x_g+16w,       w in E.                             (2.2)
```

Because `J_Tx=J_Tx_g=0`, equation (2.2) gives `16J_Tw=0`, so `w in F`.
Writing `x_g=Vt_g` and `w=Vz` proves

```text
F intersect (g+16E)=V(t_g+16Z^d).                    (2.3)
```

This proves (0.4)--(0.5).  Replacing `x_g` by another lift changes `t_g`
by `16z_0`; replacing `V` by `VW`, `W in GL_d(Z)`, applies a bijection to
the optimization variables.  Hence `kappa_16` is intrinsic.

If the marked relative Smith property depends only on the coefficient
class modulo 16, every vector counted by (2.3) retains it.  No separate
Smith recomputation is needed after a certified hit.

## 3. The actual restricted observation matrix

Before restriction, the normalized observation matrix has schematic blocks

```text
U_full=stack(D_H^(-1) I_D,
             D_origin^(-1) J_T,
             D_halo^(-1) A_nonorigin).               (3.1)
```

On kernel coordinates,

```text
A=U_full V
 =stack(D_H^(-1)V,
        0,
        D_halo^(-1)A_nonorigin V).                   (3.2)
```

The zero middle block is exact.  In particular:

* the unit/factorial pivots of `J_T` cannot be selected into an invertible
  `d`-row chart of `A`;
* Bombieri--Vaaler estimates for the integer origin matrix construct or
  bound `V`, but do not condition the nonorigin rows in (3.2);
* a row-selection theorem must control the literal normalized halo matrix
  after composition with the same `V`.

For any invertible `d`-row submatrix `B` of `A`, define

```text
L_B=max_i ||A_i B^(-1)||_1.                          (3.3)
```

Then the parallelotope

```text
{t:||Bt||_infinity<=1/(C L_B)}                       (3.4)
```

lies in the restricted body `{t:||At||_infinity<=1/C}`.  The best chart
constant

```text
L_*(A)=min_B L_B                                     (3.5)
```

is finite and computable at a fixed level, but no uniform bound for the
actual growing matrix is known.  Formula (3.2) shows exactly which rows
must be estimated.

## 4. Dual lower certificate on the actual matrix

Let `A=UV`.  If `A^T lambda=y in Z^d`, then for every `z in Z^d`,

```text
lambda^T A(t_g+16z)
 =<y,t_g>+16<y,z>.                                   (4.1)
```

Consequently

```text
dist(<y,t_g>,16Z)
 <=||lambda||_1 ||A(t_g+16z)||_infinity.             (4.2)
```

Minimizing first over `z`, then over representations of `y`, and maximizing
over integral `y` proves (0.9).  This is a direct certificate on the
transpose of the real observation matrix.  Certified interval arithmetic
can be used for rows containing `log 2`, `log 3`, and their exponentials.

The certificate is especially useful as a no-go detector.  If one halo
combination produces an integral coordinate character with small
`||lambda||_1` and nonzero pairing with `t_g mod 16`, the thin halo excludes
the desired cylinder.  Thinness alone again has the opposite implication
from incidence.

The dual bound need not be equal to `kappa_16`; it is a rigorous lower
bound.  A positive proof may instead provide:

```text
one explicit z with ||A(t_g+16z)||_infinity<=1/C,     (4.3)
```

or apply the compact-support Poisson criterion to an inner parallelotope
from (3.4).  Either route uses the same matrix and same kernel basis.

## 5. What can now be computed at one level

An exact/certified single-level record is:

```text
SingleLevelCongruenceRoyCertificate:
  A_degree,B_degree,T and ordered coefficient basis;
  integer matrix J_T and saturated kernel basis V;
  marked ambient residue g;
  beta_16(g), with an exact lift x_g and coordinate t_g if zero;
  normalized coefficient and nonorigin halo matrix U;
  C=8s;
  either a primal z satisfying (4.3),
  or a dual (y,lambda) satisfying delta>1/C,
  or a row chart B, L_B and rigorous target Poisson partial sum/tail.
                                                               (5.1)
```

The output is decisive at that level:

```text
PRIMAL or positive Poisson certificate -> marked same-owner hit;
DUAL certificate                       -> marked cylinder absent;
neither                                -> finite unresolved CVP. (5.2)
```

This replaces the vague request for modular equidistribution by one
computable number `kappa_16`.  It does not make the active matrices small:
`d=N^(9/5+o(1))`, and exact CVP is not proposed as an asymptotic algorithm.
A uniform proof must exploit additional structure in the nonorigin block of
(3.2).

## 6. Current active stopping point

The fixed marked seed `P_dagger` has a stable mod-16 edge, and fixed masks
can make all its origin jets divisible by 16.  But:

1. fixed-`W` multiplicative masks reach order only `A+B/8+O(1)`, below
   `T=N^(27/20-o(1))`;
2. `Z^rP_dagger` needs `r>=T-6>A`, so it leaves the active box;
3. no growing-`W` marked class has been proved to have `beta_16=0`
   uniformly at the active cutoffs;
4. even conditional on such a class, no primal, dual, or Poisson certificate
   settles (0.10) for the actual halo matrix.

Thus there is not yet a production instance on which one can honestly
report a favorable `kappa_16`.  The contribution here is the six-layer
arithmetic compression, the exact restricted matrix, and a decisive finite
certificate interface.  Schanuel remains unproved.

## 7. Reproduction

Run

```powershell
python computations/check_t4_singlelevel_congruence_hermite_pade_roy_incidence.py
```

The checker verifies six-layer localization over a grid of exact jet
matrices, saturation and affine parameterization on the depth-six marked
model, exact vanishing of origin rows after kernel restriction, the dual
lower-bound inequality on finite examples, basis/lift invariance, and all
status markers.
