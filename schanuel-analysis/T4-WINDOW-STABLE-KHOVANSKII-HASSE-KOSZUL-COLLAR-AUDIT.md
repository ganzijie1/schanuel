# T4 window-stable Khovanskii-Hasse-Koszul collar audit

Date: 2026-11-29

## 0. Verdict

There is a positive, exact structural module.  On the actual
`M=2,E=3,R=B=1` coefficient-Toeplitz production complex, any integral
`2r x 2r` matrix, in particular the finite `A_fin`, can be placed on the
absolute left staircase

```text
(t,0,0), 0<=t<r;       (t,0,1), 0<=t<r.              (0.1)
```

An explicit integral cell section produces a source map `K` satisfying
`Phi K=J_0 Phi`.  It is natural under every right-window enlargement,
has multiplier bandwidth one, and has exactly the Smith factors of `A_fin`
plus units.  Hence the selected-prime owner is paid once, not once per
production label.  Tensoring this identity with the conormal and four-face
factors gives their complete chain maps.

The proposed finite relative Khovanskii-Hasse-Koszul collar does **not**
finish the lift.  For

```text
B_L=A_J[H]/(H)^(L+1),       L=T+2r,                  (0.2)
```

the kernel of `B_L -> B_T`, equipped with the Koszul differential on `H`,
has nonzero homology at both boundaries.  The smallest one-variable case is

```text
0 -> (H,...,H^(2r)) --H--> (H,...,H^(2r)) -> 0,      (0.3)
```

whose `H_0` and `H_1` are both rank one.  The top class is not a boundary;
after enlarging the window it stops being a cycle and a new top class
appears.  Thus no nonzero top-boundary owner is adjacent-window stable.

The actual bare Spencer extension already fails over `Q` at `r=1,q=1`.
Consequently the positive absolute-left construction is only a module for a
future `WindowStableKhovanskiiHasseKoszulLift`.  Such a theorem must use the
specific relation ideal and Khovanskii certificate to add cells killing the
displayed boundary-homology projection.  The relative truncated Koszul
complex alone cannot do it.

```text
ABSOLUTE-LEFT PRODUCTION LIFT:                       CONSTRUCTED
INTEGRAL BOUNDED-STENCIL SOURCE MAP:                 CONSTRUCTED
ADJACENT-WINDOW NATURALITY:                         PROVED
CONORMAL / FOUR-FACE EXTENSION:                      MATRIX-VERIFIED
ONCE-PAID A_fin SMITH OWNER:                        PROVED
FINITE RELATIVE KOSZUL COLLAR ACYCLIC:              FALSE
TOP-BOUNDARY HOMOLOGY WINDOW-STABLE:                 FALSE
BARE SPENCER EXTENSION:                             FALSE AT r=1,q=1
CERTIFICATE-CONDITIONED EXTRA KOSZUL CELLS:          REQUIRED
SCHANUEL PROVED:                                    FALSE
```

## 1. The absolute-left integral section

Order the four target rows in one coefficient cell as

```text
(t,0,0),(t,0,1),(t,1,0),(t,1,1),                    (1.1)
```

and the six source columns as `(t,m,k)`, with `m=0,1`, `k=0,1,2`.  The
integer matrix

```text
R_cell = [ 1  0  0  0
           2  2 -2  1
          -3 -2  3 -1
           0  0  0  0
          -2 -1  2 -1
           2  1 -2  1 ]                              (1.2)
```

satisfies

```text
Phi R_cell = [I_4;0],                                (1.3)
```

where the zero block includes the possible return to coefficient degree
`t+1`.  Formula (1.3) is translation invariant in `t`.

Let `E_S` include the `2r` rows (0.1), let `R_S` take the corresponding
columns of translated copies of (1.2), and put

```text
L_S=E_S^t Phi,       L_S R_S=I_(2r),
J_0=I+E_S(A_fin-I)E_S^t,
K=I+R_S(A_fin-I)L_S.                                 (1.4)
```

Then

```text
Phi K=J_0 Phi,       K R_S=R_S A_fin.                (1.5)
```

Everything is integral.  Since `L_S` is a split epimorphism,

```text
Z^(source)=R_S Z^(2r) direct-sum ker L_S,             (1.6)
```

and `K` is integrally conjugate to `diag(A_fin,I)`.  Therefore

```text
SNF(K)=SNF(A_fin) plus unit factors,
det K=det A_fin.                                     (1.7)
```

This is the once-paid owner statement.  No copy is made at the other
production labels.

The rows and section in (1.4) are absolute.  For every `q>=r`, the map at
`q+1` restricts literally to the map at `q`; hence adjacent-window
naturality is exact.  The readout uses only the same cell and its incoming
Toeplitz neighbor, so the multiplier stencil has width one.  Relation roles
are direct copies over source labels, giving maps `K tensor I_6`,
`K tensor I_4`, and `K`; the signed four-face tensor functor then preserves
all chain identities.  This extension introduces no new Smith owner.

## 2. The finite relative Koszul collar

Let

```text
I_(T,L)=(H)^(T+1)/(H)^(L+1),       L=T+2r.           (2.1)
```

The literal relative complex for `B_L -> B_T` is

```text
K_rel(T,L)=K(H_1,...,H_ell; I_(T,L)).                (2.2)
```

Its differential increases Hasse degree by one and lowers exterior degree
by one.  It is an integral finite complex and its square is zero.  It is
also functorial under the quotient `B_(L+1)->B_L`.

It is not acyclic.  Every monomial of degree `T+1` survives in `H_0`, because
no element of (2.1) can map down to it.  Every monomial of degree `L`,
tensored with the top exterior generator, survives in `H_ell`, because
multiplication by every `H_i` is truncated to zero and there is no incoming
Koszul degree.  In particular,

```text
rank H_0 >= binom(T+ell,ell-1),
rank H_ell = binom(L+ell-1,ell-1).                   (2.3)
```

The checker constructs all matrices for `ell=1,2,3`, `T=0,1,2`, and
`r=1,2`; it verifies square-zero and computes the complete homology vectors.

## 3. Minimal window-naturality obstruction

Take `ell=1,T=0,r=1`.  Then

```text
I_(0,2)=<H,H^2>,       d(H e)=H^2,       d(H^2 e)=0. (3.1)
```

Thus

```text
H_0=<[H]>,       H_1=<[H^2 e]>.                     (3.2)
```

In the next truncation, `d(H^2 e)=H^3`, so the old top representative is no
longer a cycle; the new top class is `[H^3e]`.  Under the natural quotient
back to `I_(0,2)`, this new class maps to zero.  Hence the inverse-system map
on top boundary homology is zero, not an identification.  Attaching a cell
to kill the top class at one finite level only moves the same problem to the
next level.

This is an exact obstruction to treating the finite relative Koszul kernel
as a window-stable contractible collar.  Completion removes the moving top
boundary, but a finite determinant argument cannot silently replace its
finite complex by that completion.

## 4. Actual bare Spencer obstruction

For `r=1,q=1`, put the actual

```text
A_fin=[[-63798,69972],[0,3528]]                      (4.1)
```

on `(0,0,0),(0,0,1)`.  The rational image of the displayed Spencer return
is generated by production sources with `s=0` and `k<=1`.  The row
functional

```text
y=e_(0,0,0)-e_(0,1,0)+e_(0,1,1)+e_(1,0,1)          (4.2)
```

annihilates their production image, while

```text
y J_0 Phi e_(0,0,0)=-63799 !=0.                     (4.3)
```

Therefore no map on the bare Spencer source can complete the chain square,
even over `Q`.  The explicit production lift (1.4) shows the missing
direction directly:

```text
K[(0,0,2),(0,0,0)]=191397.                          (4.4)
```

It needs the next Hasse/Koszul direction `k=2`, but the finite relative
Koszul collar leaves its top component as homology rather than a boundary.

## 5. What a certificate-conditioned theorem must add

The result is not tied to a universal smallness assertion for a bare Roy
orbit.  It must be used only after fixing the counterexample relation prime
`q`, Khovanskii generators `F_i`, and a nonzero invariant Jacobian
`det(D_jF_i mod q)`.  Those data would have to emit additional Koszul or
Schreyer cells whose boundary is exactly the projection (4.3), and prove:

1. the new cells kill every relative boundary-homology projection, not just
   the displayed sample;
2. their maps commute with `B_(L+1)->B_L`;
3. complete Koszul determinant cancellation occurs before selecting the
   one `A_fin` exterior; and
4. localization, factorial and metric costs are charged to the same
   certificate-conditioned object.

Without those extra certificate-dependent cells, (2.3)-(4.3) prove that
`WindowStableKhovanskiiHasseKoszulLift` is not supplied by the bare relative
Koszul/Spencer collar.  The absolute-left module remains valid and reusable,
but the complete lift remains open.

## 6. Reproduction

Run

```powershell
python computations/check_t4_window_stable_khovanskii_hasse_koszul_collar.py
```

The checker verifies the integral cell section, production chain identity,
window restriction, Smith owner, all conormal and signed four-face chain
identities, relative Koszul square-zero and homology, the moving-top-class
obstruction, and the exact `r=1,q=1` Spencer witness.
