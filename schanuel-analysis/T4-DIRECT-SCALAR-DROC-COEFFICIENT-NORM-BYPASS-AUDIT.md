# Direct scalar DROC: coefficient-body bypass of the global T2 Gram

Date: 2026-11-27

## 1. Verdict

A correctly typed direct scalar DROC does bypass the global seven-layer T2
Gram **after** one has produced the same coefficient vector in both the
Roy-short body and the primitive owner fibre.  The final contradiction is
one-dimensional:

```text
Mz=3E,             epsilon(E)=1,
epsilon i(y)=h(y), y=Yz,
epsilon i(Yz)=epsilon(Mz)=3,
|h(Yz)| <= sum_i |h_i| eta_i < 1.                   (1.1)
```

No exterior power, determinant interpolation, target Gram, condition number,
or SKI cross-term occurs in (1.1).  The relevant Archimedean norm is the
gauge of the original coefficient/Roy convex body and its elementary dual
row norm.  Exact pullback of a global T2 Gram is unnecessary for this last
scalar step.

However, the current results do not supply the joint vector `z` in (1.1).
They supply separately:

```text
an exact bounded algebraic lift z_SKI with M z_SKI=3E;
Roy-short coefficient vectors selected in a homogeneous convex body.
```

The coefficient bound on `z_SKI` is harmless, but its analytic halo bounds
are not proved.  Conversely, a Roy-short vector is not known to lie in the
affine owner fibre `M^(-1)(3E)`.  Standard coefficient norm alone cannot
force this affine intersection.

Thus direct scalar DROC replaces strong global `GG` by a strictly smaller
possible supplier:

```text
DirectAffineRoyOwner:
  K_N intersect Lambda_N intersect {x:M_N x=3E_N} is nonempty,
```

with the selected point obeying the declared halo rows and all comparison
heights subcritical.  A direct inhomogeneous convex-body theorem could prove
this without T2.  No such theorem is currently present.  Strong typed `GG`
is one possible route to an owner-fibre norm comparison, but it is not
logically required by the scalar consumer.

```text
SCALAR DROC AFTER A JOINT OWNER-SHORT VECTOR          CLOSES WITHOUT GG
COEFFICIENT / ROY CONVEX-BODY GAUGE                   SUFFICIENT
SEVEN-LAYER EXTERIOR GRAM IN THE SCALAR INEQUALITY    UNUSED
CURRENT SKI LIFT IS PROVED ROY-SHORT                  FALSE
CURRENT ROY-SHORT VECTOR IS IN M^(-1)(3E)             FALSE
STANDARD COEFFICIENT GRAM FORCES AFFINE INTERSECTION  FALSE
DIRECT AFFINE ROY OWNER THEOREM                       OPEN
SCHANUEL PROVED                                       FALSE
```

## 2. The typed scalar chain

Let `Lambda_N` be the actual coefficient lattice and let `K_N` be its Roy
convex body.  It may combine coefficient bounds and analytic row bounds:

```text
K_N={x:
      ||x||_(coeff,N)<=H_N,
      |ell_(i,N)(x)|<=eta_(i,N) for i in I_N}.       (2.1)
```

An ellipsoidal coefficient Gram is allowed in the first inequality, but is
not required; boxes and mixed adelic gauges are equally valid.  Let

```text
Y_N:Lambda_N -> C^(I_N),
(Y_Nx)_i=ell_(i,N)(x).                               (2.2)
```

The required algebraic data are an owner endpoint `M_N`, primitive target
vector `E_N`, and a coefficient vector `z_N` with

```text
M_N z_N=a_N E_N,        a_N=3.                       (2.3)
```

The DROC data must be connected to this endpoint by an actual commuting
evaluation square, not merely by reusing the same row labels.  In its
minimal scalar form, there is an inclusion of the old analytic target into
the expanded target and a normalized row satisfying

```text
epsilon_N i_N(y)=h_N(y),
epsilon_N(E_N)=1,
epsilon_N i_N(Y_Nx)=epsilon_N(M_Nx)                  (2.4)
```

for the source vectors to which the argument is applied.  A full theorem
would state the last identity as equality of source functionals.

For a point `z_N` satisfying (2.1)--(2.4),

```text
|a_N|
 =|epsilon_N(M_N z_N)|
 =|h_N(Y_N z_N)|
 <=sum_i |h_(i,N)| eta_(i,N).                        (2.5)
```

If every active radius is at most
`eta_N=exp(-N^(u+o(1)))` and

```text
log(1+||h_N||_1)=o(N^u),                             (2.6)
```

then the right side of (2.5) tends to zero while `|a_N|=3`.  This is the
complete Archimedean scalar estimate.  For unequal radii, the exact dual
cost is `sum_i |h_i| eta_i`; replacing it by `||h||_1 max eta_i` is only a
convenient upper bound.

For the active six-term row,

```text
h=(1,2,-3,0,-2,2),       ||h||_1=10.                 (2.7)
```

Thus `10 eta_N<3` already contradicts (2.5).  The added DROC correction
coordinate is zero on `i_N(Y_Nz_N)`, so the coefficient `d` in
`epsilon=(h,d)` contributes no analytic value and no norm term.

## 3. Why the target weighted Gram is absent

The DROC identity is literal:

```text
epsilon(y,0)=h(y).                                   (3.1)
```

Therefore one estimates the scalar in the old analytic coordinates before
performing the nonidentity target shear which reduces the extension to a
split unit pair.  There is no need to estimate the norm of `(y,0)` in a
transported target Gram and no need to compare that Gram with the local
45-dimensional seven-layer metric.

Likewise, (2.5) uses one row and one vector.  It has no determinant volume,
no exterior state, and no quotient minimization.  The following objects are
irrelevant once (2.1)--(2.4) are supplied:

```text
G45_(j,m), the seven-layer moving fibre Gram;
the growing exterior assembly A_N;
the global condition number kappa(G_T2,N);
the weighted SKI cross-field rho_N;
the rank-one shear generalized spectrum.
```

The source coefficient gauge is still essential because it is part of the
theorem which produces `z_N`.  Calling that gauge a coefficient Gram does
not turn it into the T2 exterior Gram.  They live on different objects and
serve different consumers.

## 4. The precise remaining selection gate

The known fixed SKI lift has uniformly bounded support and coefficients:

```text
z_SKI=(1,2,-3,0,-2,2),
||z_SKI||_1=10,       ||z_SKI||_2^2=22,
M_N z_SKI=3E_N.                                       (4.1)
```

Hence ordinary coefficient-height constraints in a growing Roy body do not
exclude it.  But membership in `K_N` also requires the exponentially small
analytic inequalities.  Equation (2.5) says that, once the normalized
evaluation square exists, those inequalities cannot hold for `z_SKI` when
`N` is large.  This is the desired contradiction, not an already proved
membership statement.

Conversely, a homogeneous geometry-of-numbers theorem may give

```text
0!=x_N in Lambda_N intersect K_N.                    (4.2)
```

Nothing in (4.2) forces `M_Nx_N=3E_N`.  It may lie in `ker M_N`, another
owner coset, or a large return-zero sublattice.  The missing result is the
inhomogeneous or congruence-constrained statement

```text
exists z_N in Lambda_N intersect K_N
such that M_Nz_N=3E_N.                               (4.3)
```

This is exactly where a direct coefficient-body proof must do new work.  A
source Gram bound only estimates a prescribed affine fibre after the fibre
has been correctly identified; it does not make (4.3) follow from (4.2).

## 5. Minimal matrix counterexample

Let

```text
Lambda=Z^2,       M=(1 0),       E=1,       a=3,
G_coeff=I_2.                                            (5.1)
```

Use the same coefficient box `|x_1|,|x_2|<=3` and compare two analytic
strips with `0<eta<1`:

```text
K_good={x: |x_i|<=3, |x_2|<=eta},
K_bad ={x: |x_i|<=3, |x_1|<=eta}.                    (5.2)
```

Both use the same standard coefficient Gram, lattice, owner map and owner
lift norm.  The good body contains `(3,0)` with `Mx=3`.  The bad body contains
many nonzero lattice points such as `(0,1)`, but

```text
K_bad intersect {x:Mx=3}=empty.                      (5.3)
```

Thus abundance of coefficient-short vectors and perfect coefficient
conditioning do not control the orientation of the analytic strip relative
to the affine owner fibre.

In the normalized DROC square, the bad strip is precisely the forced scalar
orientation: on `Mx=3`, the normalized owner read equals `3`, so it cannot
be smaller than `eta<1`.  A theorem asserting (4.3) then yields the desired
contradiction.  The counterexample shows why that theorem cannot be replaced
by a homogeneous short-vector theorem plus `G_coeff=I`.

## 6. A necessary type warning

The DROC relation boundary and the SKI owner endpoint cannot silently be the
same differential.  If

```text
epsilon D=0,        epsilon(E)=1,                    (6.1)
```

then no vector can satisfy

```text
D z=3E,                                                (6.2)
```

because applying `epsilon` gives `0=3`.  Therefore the equation
`epsilon D=0` for returned-conormal relation columns and the equation
`M z=3E` for the owner endpoint require a displayed chain/evaluation square
between two typed maps.  The valid scalar identity is

```text
ev_N=epsilon_N M_N,
```

not `epsilon_N M_N=0`.  The finite normalized-evaluation audit already
distinguishes these roles through

```text
epsilon_actual Mz=3.                                 (6.3)
```

Any direct-scalar proof which writes (6.1) and (6.2) for the same matrix has
closed the argument by an inconsistent hypothesis, not by Roy smallness.

## 7. Conditional coefficient-only theorem

**Direct Scalar DROC Bypass Theorem.**  Assume uniformly for all large `N`:

1. `Lambda_N,K_N,Y_N` are one actual based coefficient/Roy convex-body
   family;
2. a point `z_N in Lambda_N intersect K_N` is produced in the affine owner
   fibre `M_Nz_N=3E_N`;
3. the actual normalized evaluation square (2.4) holds on that same based
   source and target;
4. the DROC restriction is literal and has
   `log(1+||h_N||_(K_N^polar))=o(N^u)`;
5. all denominator, finite-owner and label-comparison costs are once-paid and
   `o(N^u)`; the integer owner remains the nonzero number `3`.

Then (2.5) gives a contradiction for large `N`.  The proof uses no global T2
seven-layer Gram.

This theorem does not assert assumption 2.  Current DROC construction closes
the row/cocycle height and literal scalar restriction after the grammar
extension.  Current finite SKI closes the owner fibre algebraically.  The
current Roy halo closes smallness for selected homogeneous-body vectors.
Their same-vector affine intersection and normalized evaluation square remain
the exact open interface.

## 8. Exact checker

Run

```powershell
python computations/check_t4_direct_scalar_droc_coefficient_norm_bypass.py
```

The checker verifies the six-term scalar norm chain, the fixed SKI
coefficient norms, the two bodies with identical coefficient Gram but
opposite owner-fibre feasibility, and the algebraic impossibility of using
one matrix simultaneously for `epsilon D=0` and `Dz=3E`.  It also anchors the
existing literal DROC restriction and normalized finite SKI identity.

