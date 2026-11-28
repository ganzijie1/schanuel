# Actual arbitrary-relation primitive owner-split audit

Date: 2026-11-27

## 1. Verdict

The lowest-jet augmentation supplies an integral primitive owner split on
the **relation-Hasse boundary** at every finite Hasse cutoff.  The same is
true after the graph-conormal enlargement and on the boundary subcomplex of
the finite split four-face prototype.

It does not supply a scalar augmentation of the genuine
production--Hasse total differential.  There it is only a chain map back to
the production complex:

```text
A_0 D_1 = Phi_q A_1,                                  (1.1)
```

not `A_0D_1=0`.  Composing `A_0` with the production constant row gives the
same SKI owner coordinate `E_q`, but the right side of (1.1) is nonzero.

For the complete actual endpoint the obstruction is absolute.  The proved
all-window SKI identity is

```text
M_q z_q=3E_q.                                         (1.2)
```

Hence no integral or rational row can satisfy simultaneously

```text
lambda_q M_q=0,             lambda_q(E_q)=1,          (1.3)
```

because (1.2)--(1.3) imply `0=3`.  Thus the `J` in the conditional absolute
DROC owner-preservation theorem cannot be the full actual endpoint `M_q`.
It may be the relation-boundary submatrix, where the lowest-jet split exists,
but then a new **relative DROC theorem** must prove that stabilizing that
submatrix is compatible with all remaining production/SKI columns and keeps
the same marked consumer `E_q`.

No such actual-labelled relative theorem is currently emitted.  Moreover,
the arbitrary-prime integral all-window relation endpoint itself remains
open after localized generic-LCI construction.  Therefore the DROC Smith
gate is closed on the relation-only finite windows, but not on the actual
arbitrary-relation endpoint.

```text
BARE RELATION-HASSE LOWEST-JET OWNER SPLIT              PROVED
BARE SPLIT INTEGRAL AND SATURATED                       PROVED
HASSE-CUTOFF COMPATIBILITY                              PROVED
GRAPH-CONORMAL OWNER SPLIT                              PROVED
FINITE SPLIT-FOUR-FACE BOUNDARY OWNER SPLIT             PROVED
PRODUCTION-HASSE LOWEST-JET MAP                         VECTOR-VALUED CHAIN MAP
PRODUCTION-HASSE SCALAR SAME-E AUGMENTATION              FALSE
ACTUAL ALL-WINDOW M_q OWNER-SPLIT AUGMENTATION           IMPOSSIBLE
SAME E AS SKI CONSUMER                                  PROVED_COORDINATEWISE
RELATIVE DROC WITH EXTRA PRODUCTION COLUMNS              NOT EMITTED
ARBITRARY-PRIME INTEGRAL ALL-WINDOW SATURATION           OPEN
DROC SMITH GATE ON RELATION SUBBLOCK                     CLOSED
DROC SMITH GATE ON ACTUAL ARBITRARY ENDPOINT             OPEN
SCHANUEL PROVED                                          FALSE
```

## 2. Bare relation-Hasse boundary

Let

```text
F_1 --d_1--> F_0 --rho--> R -> 0                       (2.1)
```

be an integral based relation presentation evaluated at a relation point
`z`, so the selected relation generators vanish at `z`.  Its order-`H`
Hasse prolongation has blocks

```text
J_H[r,b]=binom(r,b) delta^(r-b)d_1(z),    0<=b<=r<H.  (2.2)
```

The lowest target row sees only `d_1(z)` and is therefore zero.  With

```text
lambda_H=e_(lowest)^T,       E_H=e_(lowest),           (2.3)
```

one has

```text
lambda_H J_H=0,       lambda_H(E_H)=1.                 (2.4)
```

Both vectors are integral coordinate vectors.  Consequently `E_H` is
primitive in the free quotient by `sat(im J_H)`, and the determinantal-
divisor owner criterion from the reconciliation audit holds.  The inclusions
`H -> H+1` retain the lowest coordinate literally, so the rows and owners in
(2.3) are strictly compatible across cutoffs.

This statement assumes an integral based relation presentation.  The current
generic-LCI arbitrary-prime construction is localized and has not yet been
descended to the original saturated integral endpoint.  Thus (2.4) is a
formal all-cutoff theorem once that presentation is supplied, not a proof of
the missing arbitrary-prime integral supplier.

## 3. Graph and split four-face layers

For the graph boundary

```text
d_graph=(J_H,I):L_H -> B_H direct-sum L_H,             (3.1)
```

put

```text
lambda_graph=(lambda_H,0),
E_graph=(E_H,0).                                       (3.2)
```

Equations (2.4) give

```text
lambda_graph d_graph=0,
lambda_graph(E_graph)=1.                               (3.3)
```

This proves the primitive owner split on the graph boundary.  It does not
identify the graph endpoint with the actual endpoint; the graph enlargement
changes homology until an additional based comparison is supplied.

Likewise, if a split four-face complex has augmentation `lambda_K` with
`lambda_K d_K=0`, then on its tensor product with the relation complex

```text
lambda_K tensor lambda_H                              (3.4)
```

kills the total boundary and takes
`E_K tensor E_H` to one.  This is exactly what the finite WMTT prototype
checks.  Appending genuine Roy/production columns is a separate operation;
(3.4) need not kill those columns.

## 4. Failure at production attachment

Let `P_1 --Phi_q--> P_0` be the genuine production complex.  In total degree
zero and one,

```text
T_0=P_0 tensor F_0,
T_1=(P_0 tensor F_1) direct-sum (P_1 tensor F_0),

D_1=[I tensor J_H, Phi_q tensor I].                   (4.1)
```

The lowest-Hasse maps are

```text
A_0=I_(P_0) tensor lambda_H,
A_1=0 direct-sum (I_(P_1) tensor lambda_H).           (4.2)
```

They obey (1.1).  This is a valid, integral, cutoff-compatible chain map to
the production complex.  It is not a scalar augmentation.

Let `ell_0` select the production target label `(t,j,r)=(0,0,0)`.  The same
coordinate owner used by the SKI consumer is

```text
E_q=e_(0,0,0) tensor E_H,
lambda_q=ell_0 A_0,       lambda_q(E_q)=1.             (4.3)
```

But

```text
lambda_q D_1=ell_0 Phi_q A_1 !=0.                     (4.4)
```

The fixed six production coefficients

```text
(1,2,-3,0,-2,2)                                       (4.5)
```

already give `Phi_q x=e_(0,0,0)` in every window.  Tensoring `x` with the
lowest relation coordinate gives

```text
D_1(x tensor E_H)=E_q.                                (4.6)
```

Thus `[E_q]=0` in this total cokernel.  It is not a nonzero primitive free
class, so the necessary and sufficient owner-saturation condition fails at
the production attachment itself.

## 5. Complete actual endpoint and all-window compatibility

In the conormal/four-face actual endpoint, the first conormal coefficient
changes (4.6) to the already proved SKI identity (1.2).  The target
coordinate is still literally the same `(0,0,0)` constant coordinate in
every window, and the source vector `z_q` has fixed support under the window
inclusions.  Therefore the obstruction is all-window compatible:

```text
3[E_q]=0 in coker(M_q)             for every q>=0.     (5.1)
```

This proves nonexistence of (1.3), rather than merely failure of the obvious
lowest-jet row.  In particular, searching for a more complicated integral
linear combination of target rows cannot repair the full-endpoint split.

There is no conflict with the SKI split-kernel theorem.  SKI constructs a
primitive **source** functional `u_q` and source decomposition

```text
S_q=Z z_q direct-sum ker(u_q),
M_q(tz_q+x)=(3t,B_qx).                                 (5.2)
```

That is not a target augmentation killing `M_q`.  Confusing `u_q` with the
target row `lambda_q` is exactly the type error exposed by (1.2).

## 6. Earliest remaining theorem

The next possible statement is relative, not absolute.  It must partition
the actual endpoint as

```text
M_q=[J_(rel,q) | A_(prod,q)],                          (6.1)
```

and prove simultaneously that:

1. the lowest-jet row gives a primitive integral split of `J_(rel,q)`;
2. the DROC elementary expansion of `J_(rel,q)` extends over the columns
   `A_(prod,q)` by actual labelled unimodular operations;
3. the marked coordinate remains the SKI `E_q` and the adjacent scalar stays
   `3`, with no new Smith factor;
4. these operations commute with window inclusions, returned faces and the
   actual Roy evaluation row;
5. the arbitrary relation localization is integrally descended and
   saturated before the construction is used.

The current graph formula, fixed `r=2,H=3` Smith calculation, and
vector-valued lowest-Hasse chain map do not prove this relative theorem.
The earliest concrete gap is item 2 at production attachment; item 5 is an
independent arbitrary-prime global gap.

## 7. Exact checker

Run

```powershell
python computations/check_t4_actual_arbitrary_relation_primitive_owner_split.py
```

The checker verifies the compatible bare-Hasse and graph augmentations, the
split-four-face boundary augmentation, the vector-valued production chain
map, the same-coordinate scalar failure, `E_q` entering the production
boundary image, and `M_qz_q=3E_q` on several actual windows.

