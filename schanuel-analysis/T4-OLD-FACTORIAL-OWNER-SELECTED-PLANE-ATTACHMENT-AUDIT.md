# T4 old factorial owner: selected-plane attachment audit

Date: 2026-11-28

## 0. Verdict

There is a canonical abstract owner for the old rowwise factorial:

```text
C_T(r)=[Z^r --F_T I_r--> Z^r],       F_T=(T-1)!.
```

Its determinant section is `F_T^r`, and the comparison with
`C_L(r)`, `F_L=(L-1)!`, has relative determinant
`(F_L/F_T)^r`.  This proves the scalar owner identity, but it does not attach
that owner to the nonzero selected-plane section used by the high-precision
derivative orbit.

On the deep derivative-orbit plane `V=span(D^hP:0<=h<r)`, exact packets have

```text
rank(B_T|V)<r,                 rank(B_L|V)=r,
```

where `B_T` and `B_L` are the old- and high-precision boundary maps.  Hence

```text
wedge^r(B_T|V)=0,             wedge^r(B_L|V)!=0.       (0.1)
```

No determinant-line diagram whose only return section is the old selected
boundary determinant can transport the new nonzero wedge by multiplying it
with `(F_L/F_T)^r`: a scalar multiple of the zero section is still zero.
This is the selected-plane reason that the relative mapping cone has genuine
free halo homology.

The audit also separates the honest height terms.  After the declared
`X^T` boundary factor is removed, the minimal-precision tail has degree at
most `B+2r-1`.  Its extra node-degree cost over `r` rows is therefore

```text
O(r(B+r) log P),                                      (0.2)
```

which is subcritical on the active schedule.  The critical term is the
proved rowwise factorial `r log F_L`, not a second `rL log P` node charge.
Using (0.2) in the product formula still requires a based analytic/Gram
comparison that removes `X^T` on the same adelic section; this audit does not
assert that comparison.

```text
ABSTRACT OLD F_T^r OWNER:                            CONSTRUCTED
RELATIVE SCALAR DETERMINANT (F_L/F_T)^r:             PROVED
OLD SELECTED-PLANE BOUNDARY SECTION NONZERO:         FALSE IN EXACT PACKETS
AUTOMATIC ATTACHMENT OF OLD OWNER TO HIGH WEDGE:     FALSE
POST-X^T HALO DEGREE:                                <=B+2r-1
ADDITIONAL NODE-DEGREE COST:                         SUBCRITICAL
ROWWISE FACTORIAL COST:                              CONDITIONALLY PAYABLE FROM FINITE MARGIN
SAME-OBJECT ANALYTIC/GRAM NORMALIZATION:             OPEN
SCHANUEL PROVED:                                     FALSE
```

## 1. The canonical scalar owner

For positive integers `F_T|F_L`, let

```text
C_T(r)=[Z^r --F_T I_r--> Z^r],
C_L(r)=[Z^r --F_L I_r--> Z^r],
R=F_L/F_T.
```

The based chain map

```text
(I_r,R I_r): C_T(r) -> C_L(r)                         (1.1)
```

commutes because `R F_T=F_L`.  Its target-degree cokernel is
`(Z/RZ)^r`; consequently the relative determinant is `R^r`.  Equivalently,

```text
det(C_L(r))/det(C_T(r))=R^r.                          (1.2)
```

This is the exact scalar content behind the relative-halo identity.  It
shows that increasing precision adds only the ratio.  It does not show that
`det(C_T(r))` was already attached to a nonzero section of the actual
selected Roy plane.

## 2. Selected-plane zero obstruction

Let `P` have exact origin order `nu`, put `T=nu-2r+1`, and define

```text
V=span_Q(P,DP,...,D^(r-1)P).
```

These are the deep half of the derivative orbit.  Let `B_M` be the boundary
tail map produced with logarithmic precision `M`.  The high-precision theorem
gives, for `L=nu+1`,

```text
ord_X B_L(D^hP)=r-1-h,       0<=h<r,                 (2.1)
```

so `B_L|V` has rank `r`.  At `M=T`, the truncation error begins at the
boundary itself and (2.1) need not hold.  In exact packets

```text
(A,B,r,nu)=(3,4,3,10): rank B_T|V=2<3,
(A,B,r,nu)=(4,5,4,14): rank B_T|V=2<4.               (2.2)
```

Choose any `r` node rows on which `B_L|V` has nonzero determinant.  The old
matrix on the same nodes still has rank at most `rank(B_T|V)<r`, so its
determinant is zero.  Thus (0.1) holds on one literal common label set.

More generally, suppose a proposed old-owner attachment has a commutative
top-exterior diagram

```text
wedge^r V --wedge^r B_L--> det Y_L
     |                         |
     | id                      | rho
     v                         v
wedge^r V --wedge^r B_T--> det Y_T
```

with `rho` a scalar isogeny, including multiplication by a power of `R`.
If `wedge^r B_T=0`, commutativity forces
`rho(wedge^r B_L)=0`.  Over characteristic zero a scalar isogeny is
injective, contradicting `wedge^r B_L!=0`.  Therefore a valid return must
contain an additional halo differential/augmentation; the scalar owner
alone cannot supply it.

## 3. Honest node-degree ledger after the boundary factor

At minimal precision `L=nu+1`, the deep boundary rows satisfy

```text
H_(r,T,L)(Q;X)=X^T E_(r,T,L)(Q;X),
deg E<=L+B-T-1=B+2r-1.                               (3.1)
```

For an integer node `p` of size at most `P`,

```text
|E(p)| <= (B+2r) H(E) max(1,P)^(B+2r-1).             (3.2)
```

Thus, after the same adelic line has booked the declared factor `p^T`, the
remaining node-degree contribution to an `r`-fold determinant is bounded by
(0.2).  With

```text
r=N^(3/5+o(1)),     B=N^(3/5+o(1)),
log P=O(log N),     rU=N^(39/20+o(1)),
```

one has

```text
r(B+r)log P=N^(6/5+o(1))=o(rU).                      (3.3)
```

The coefficient terms other than the factorial are also subcritical under
the existing box and derivative bounds: per row they are bounded by
`O(N+B+A log log L+r log(A+B))`.  With
`A=N^(6/5+o(1))`, their `r`-row total has exponent at most `9/5`, below
`39/20`.  The remaining critical clearing is

```text
r log F_L=(1+o(1))rL log L.                          (3.4)
```

For selected labels `p=N^(3+o(1))` and `L=(1+o(1))U/log U`, (3.4) consumes
the fraction `(27/20)/3=9/20` of the declared rowwise finite exponent.  This
does not prove a positive global margin: the required analytic smallness and
the normalization that pairs `p^T` with (3.1) must still be the literal
Roy/T2 Gram pullback.  It does prove that raw degree `L+B` must not be charged
again after `X^T` has already been assigned to the finite owner.

## 4. Consequence

There are now two honest branches:

1. construct a halo-return augmentation whose determinant section remains
   nonzero on `V` and whose triangle contains (1.1); or
2. pay `F_L` row by row, use the residual `11/20` finite margin, and prove
   the Roy/T2 analytic comparison directly on the normalized tails `E`.

The first branch cannot be replaced by the abstract scalar owner.  The
second branch does not need a once-paid exterior-content theorem, but it
still needs the same-object metric theorem.

## 5. Reproduction

Run

```powershell
python computations/check_t4_old_factorial_owner_selected_plane_attachment.py
```

The checker verifies the scalar-complex determinant ratio, the old/high
selected-plane ranks on the same high-pivot node sets, and the active
exponent inequalities in (3.3)--(3.4).
