# Common--Roy `q=2` mod-four divided gluing and metric audit

Date: 2026-11-26

## 1. Verdict

The two 2-primary costs of the minimal changed-owner square admit an
explicit finite `Z/4Z` divided-lattice model:

```text
common-path cost:  SNF (1^9,2,2,2),  three glue blocks;
old-owner cost:    SNF (1,1,2,2),     two glue blocks.
```

For each factor 2 use

```text
H = [[1, 1], [1,-1]],       H^2=2 I,       det(H)=-2.
```

The three path blocks and two owner blocks remain labelled separately.  The
combined glue has determinant magnitude `2^5`, but this is a product of two
independent charges `2^3` and `2^2`, not a new single owner.

There is an exact product-endpoint indicator identity and an injective,
twist-independent finite period map.  These are finite combinatorial maps;
they are not the analytic period map, RH `kappa`, or a Rallis identity.

In the declared standard positive metric, the common path is positive but
is not the whole direct-sum `F^*F` path.  The mismatch already occurs in one
Gram entry modulo four.  It has an exact positive correction of rank ten.

## 2. The two divided lattices

Let `A_path` be the inclusion of the common path in its saturation.  The
minimal-square computation gives

```text
SNF(A_path)=(1^9,2,2,2),    |coker(A_path)_tors|=8.
```

Let `A_owner` be the old mixed-corner owner-loss map expressed in its
saturated image.  Then

```text
SNF(A_owner)=(1,1,2,2),     |coker(A_owner)_tors|=4.
```

This is not only an invariant-factor description.  In the deterministic
HNF saturation bases, representatives and their integral doubled lifts are

```text
Z_path=(e2,e4,e7),              A_path X_path=2 Z_path,

X_path^t =
  [0,0,0,0,0,1,0,0,0,0,0,0;
   0,0,0,-1,2,0,0,0,0,0,0,-1;
   0,0,1,0,0,0,0,0,0,0,0,0],

Z_owner=(e0,e1),                A_owner X_owner=2 Z_owner,

X_owner^t =
  [-1,1,0,0,3,0,0,0,0,0;
   -2,1,0,0,6,0,0,0,0,0].
```

Modulo the respective image lattices, lowering sends all five representatives
to zero.  Thus the defect action is the zero action on `(Z/2)^3` and
`(Z/2)^2`; the glue blocks below respect the existing `T/L` typing.

Use the divided glue matrices

```text
G_path  = H + H + H,        C_path=G_path,
G_owner = H + H,            C_owner=G_owner,

C_path G_path   = 2 I_6,
C_owner G_owner = 2 I_4.
```

All equations hold integrally before reduction and hence over `Z/4Z`.
They provide an explicit scaled inverse on each defect block.  The block
sum `G_path+G_owner` is only bookkeeping; the source labels and charges are
retained.

## 3. Exact product-endpoint indicator

For one block define

```text
glue(x,y)=(x+y,x-y) mod 4.
```

Its image is

```text
Adm={(u,v) in (Z/4Z)^2 : u=v mod 2}.
```

The kernel is `{(0,0),(2,2)}`.  Choose the non-group transversal

```text
T={(x,y): x in {0,1}, y in Z/4Z}.
```

Restriction `glue:T->Adm` is a bijection.  Therefore, for every endpoint
pair `(u,v)`, the following integer identity is exact:

```text
1_Adm(u,v)
 = sum_(x,y in T) 1_(u=x+y mod4) * 1_(v=x-y mod4).
```

Taking the product of three path identities and two owner identities gives

```text
1_AdmPath(z_path) * 1_AdmOwner(z_owner)
 = sum_(t in T^3 x T^2) product_(i=1..5)
     1_(u_i=x_i+y_i) * 1_(v_i=x_i-y_i).
```

This is the requested product-endpoint identity.  It contains exactly
`8^3 * 8^2 = 32768` product endpoints, with one contributing term for each
admissible combined endpoint and zero otherwise.

## 4. Finite period map and nonvanishing boundary

Let `Fun(Adm^5)` and `Fun(T^5)` be complex function spaces.  Define

```text
(PeriodFinite f)(t)=f(glue(t)).
```

Since `glue:T^5->Adm^5` is a bijection, `PeriodFinite` is a permutation map
of dimension 32768.  It is injective and contains no twist parameter.  The
path and owner components separately have dimensions `8^3=512` and
`8^2=64` and are likewise injective.

Thus a finite comparison identity whose right side is `PeriodFinite` cannot
have zero scalar unless its input is zero.  However, no analytic comparison
identity connects this finite map to the Common--Roy lifts.  Consequently
this construction does not prove the RH comparison scalar, `kappa`, or a
Rallis factor nonzero.  The earlier finite `lambda=1` remains only the exact
linear-square scalar.

## 5. Positive Gram path and metric obstruction

Write the original direct-sum edge as

```text
F=(f0,f1): Z^12 -> Z^42,
G_F=F^*F=f0^*f0+f1^*f1.
```

In the minimal common owner `D=Z^24`, `j1` is the identity and the common
path is `A=g1`.  With the declared standard Euclidean metrics,

```text
G_A=A^*A=g1^*g1.
```

Both are positive definite, with

```text
det(G_F)=2288515494,
det(G_A)=43919104.
```

They are neither equal nor scalar multiples.  The smallest mod-four witness
is already the first diagonal entry:

```text
(G_F)00=13=1 mod4,
(G_A)00=11=3 mod4.
```

Multiplying the path by any mod-four unit cannot repair this: every odd
unit has square one modulo four.  Hence the exact finite equality with
`lambda=1` cannot be promoted to an adjoint-square identity in the declared
metric.

There is nevertheless an exact positive completion.  The rows
`e0,e4,e8` added to `f1` are three of the five corner rows of `f0`.  Delete
those three rows from `f0` and call the remaining matrix `W`.  Then

```text
G_F = G_A + W^*W,
rank(W)=rank(W^*W)=10.
```

Thus the common path is a positive Gram subpath of `F^*F`, not the whole
path.  Any real positive Gram repair needs at least ten auxiliary metric
directions because the defect has rank ten.  This rank-ten correction is
the minimal metric obstruction; it is independent of both finite Smith
charges.

## 6. Status

```text
PATH DEFECT Z/4Z GLUING, THREE FACTORS                   CLOSED FINITELY
OWNER DEFECT Z/4Z GLUING, TWO FACTORS                    CLOSED FINITELY
TWO SMITH COSTS KEPT INDEPENDENT                         CLOSED
ACTUAL DEFECT REPRESENTATIVES / DOUBLED LIFTS             CLOSED
DEFECT LOWERING ACTION MOD 2                              ZERO
PRODUCT-ENDPOINT INDICATOR IDENTITY                      CLOSED FINITELY
TWIST-INDEPENDENT FINITE PERIOD MAP INJECTIVE            CLOSED
ANALYTIC/RH PERIOD MAP OR KAPPA NONZERO                  OPEN
COMMON PATH POSITIVE GRAM                                CLOSED
COMMON PATH EQUAL TO DECLARED F*F                        FALSE MOD 4
MINIMAL POSITIVE METRIC CORRECTION RANK                  10
RALLIS / UNIFORM q,N / NEAR-ISOMETRY / HS / G1          OPEN
```

Machine check:
`computations/check_commonroy_q2_mod4_divided_gluing_metric.py`.
