# The endpoint-to-Macaulay map is a relative Hom obstruction

Status: EXACT LINEAR-ALGEBRA REDUCTION once `kappa_L` is supplied;
COUNTEREXAMPLE to the claim that four boundary conditions alone annihilate
all circuit multiples; OPEN for the actual finite matrices `kappa_L`.

## 1. The two complexes and the missing input

Let `E_L` be the transferred Hermite endpoint complex and let

```text
kappa_L:K_chart,L -> E_L                                  (1.1)
```

be the filtered chart-chain map required in Note 997.  Let `D_N` be either
the dual Koszul complex of the circuit generators or the full truncated
Macaulay dual complex.  A proposed endpoint-to-circuit comparison is a
degree-zero map

```text
Psi:E_L -> D_N.                                           (1.2)
```

No note currently supplies finite matrices for (1.1).  Consequently an
actual `L=1,2` computation cannot yet be performed.  What can be completed
now is the exact linear system into which those matrices must be inserted.

Use homological differentials.  If `d_E,p:E_p->E_(p-1)` and
`d_D,p:D_p->D_(p-1)`, then (1.2) is a chain map exactly when

```text
d_D,p Psi_p - Psi_(p-1) d_E,p =0                         (1.3)
```

for every `p`.  Vectorizing gives

```text
[I tensor d_D,p - d_E,p^t tensor I] vec(Psi)=0,           (1.4)
```

with the evident block placement between adjacent `Psi_p` variables.
Endpoint normalization, anchor values, and Macaulay annihilation are
additional linear rows in this same system.  Thus existence over the
coefficient field is exactly equality of the coefficient and augmented
ranks.  Integral existence requires the corresponding Smith divisibility
conditions, not only rational consistency.

## 2. The first two small matrix shapes

For a two-term source and target

```text
E_1 --e--> E_0,        D_1 --d--> D_0,                    (2.1)
```

the unknown pair `(X_1,X_0)` obeys the single matrix equation

```text
d X_1=X_0 e.                                              (2.2)
```

In the smallest nontrivial shape `dim E_1=dim D_1=1` and
`dim E_0=dim D_0=2`, write

```text
e=(e_1,e_2)^t, d=(d_1,d_2)^t,
X_0=[[a,b],[c,f]], X_1=(u).
```

Then the complete system is

```text
d_1 u=a e_1+b e_2,
d_2 u=c e_1+f e_2.                                      (2.3)
```

Its obstruction is the one-dimensional cokernel condition

```text
d_2(a e_1+b e_2)-d_1(c e_1+f e_2)=0.                    (2.4)
```

For the next shape `E_1,D_1` of dimension two and `E_0,D_0` of dimension
three, (2.2) is six scalar equations in the four entries of `X_1` plus the
nine entries of `X_0`.  Once the endpoint values fix some entries of
`X_0`, consistency is tested by projecting the two columns of `X_0 e` to
`coker(d)`.  This is the useful small-`L` calculation: no determinant guess
is needed.

## 3. The cohomological obstruction

Put

```text
Hom^r(E,D)=product_p Hom(E_p,D_(p-r)),
delta(phi)=d_D phi-(-1)^r phi d_E.                        (3.1)
```

A chain map is a zero-cocycle.  If its endpoint or associated-graded part
is prescribed, choose any lift `Psi_tilde`.  Its defect

```text
delta(Psi_tilde)                                          (3.2)
```

defines a class in the first cohomology of the relative Hom complex in
which the prescribed entries are held fixed.  The lift exists if and only
if this class vanishes.  Two lifts differ by a relative zero-cocycle, and
chain-homotopic lifts differ by a relative coboundary.

The cone in Note 997 makes the boundary condition slightly subtler than
literal annihilation.  With

```text
C_red=Cone(kappa_L),
d_Cone=[[d_E,kappa_L],[0,-d_K]],                          (3.3)
```

a map `C_red->D` consists of a chain map `Psi:E->D` and a homotopy `h`
satisfying

```text
d_D h+h d_K=Psi kappa_L.                                 (3.4)
```

Therefore the exact obstruction to descent is

```text
[Psi kappa_L] in H^0 Hom(K_chart,L,D_N).                  (3.5)
```

It is enough that the composite be null-homotopic; demanding it to be the
zero matrix is unnecessarily strong.  Conversely, vanishing only on the
four homology classes is too weak unless the relevant Hom complex has no
additional extension class.

## 4. Full Macaulay annihilation is an independent row-space condition

Let `V_N=A/m^(N+1)`, let `M_N` be the row space of all allowed circuit
multiples `z^beta F_i`, and let `B_L` be the row space supplied by the four
chart recurrence chains after applying `kappa_L`.  A functional `lambda`
passes the boundary test precisely when

```text
B_L lambda=0,                                             (4.1)
```

whereas it is a circuit inverse-system element precisely when

```text
M_N lambda=0.                                             (4.2)
```

Assuming `B_L subset M_N`, the implication (4.1) implies (4.2) for every
`lambda` if and only if

```text
rowspan(B_L)=rowspan(M_N).                                (4.3)
```

If the construction is required to respect multiplication, replace
`B_L` in (4.3) by its truncated module closure

```text
R_N=A_(<=N) B_L mod m^(N+1).                              (4.4)
```

The residual obstruction module is

```text
Q_N=M_N/R_N.                                              (4.5)
```

For a boundary-annihilating `lambda`, failure of full annihilation is its
induced nonzero pairing with `Q_N`.  In a resolved version the same object
is the class in `H^0 RHom(Q_N,k)`.  Thus four chains suffice only after an
`A`-linear/Koszul-linear generation theorem proves `Q_N=0`.

This qualification matters in the present route.  Note 214 proves that
the truncated row space has nonzero boundary curvature under each natural
source multiplication.  Hence module closure is not a formal consequence
of the four recurrence chains.

## 5. Exact four-condition counterexample

Take

```text
A=k[[x,y]],       I=(y),       N=4.                       (5.1)
```

In `A/m^5`, impose the four vertical boundary conditions

```text
lambda(y)=lambda(y^2)=lambda(y^3)=lambda(y^4)=0.          (5.2)
```

The functional

```text
lambda=[xy]                                               (5.3)
```

passes all four conditions, but `xy=xF` is a Macaulay row and
`lambda(xy)=1`.  Thus four independent boundary equations do not imply
full ideal annihilation.  This is an abstract stress test, not an
identification of (5.2) with the actual four chart chains.  Its point is
that the number four carries no closure information.

On the other hand, the truncated `A`-module closure of the first row `y`
already equals every monomial row containing `y`; after closure, (4.3)
holds.  The missing theorem is therefore precisely multiplication
compatibility of the endpoint comparison, not a fifth isolated boundary
condition.

## 6. The finite acceptance system once `kappa_L` is known

Choose bases and collect all unknown entries of `Psi` and `h` into a
vector `u`.  The literal finite test is the affine system

```text
chain-map rows:          delta(Psi)=0,
cone rows:               d_D h+h d_K-Psi kappa_L=0,
Macaulay rows:           M_N lambda(Psi)=0,
contraction rows:        C_j Psi_(N+1)-Psi_N T_j=0,
pointed row:             lambda(Psi)(z^alpha)=1.          (6.1)
```

Call its coefficient matrix `A_(L,N)` and right side `b`.  Over a field,

```text
rank A_(L,N)=rank [A_(L,N)|b]                             (6.2)
```

is necessary and sufficient.  Over the arithmetic coefficient ring, the
Smith form must also show that `b` lies in the integral image and that the
pointed value remains primitive.  This one system simultaneously tests the
Hermite chain lift, removal of the four chart classes, every circuit
multiple, cross-level contraction, and endpoint normalization.

## 7. Verdict

The four boundary chains are enough to define the chart reduction through
`Cone(kappa_L)`, provided the composite has the null-homotopy (3.4).  They
are not, by themselves, enough to annihilate all circuit multiples.  That
stronger conclusion is equivalent to the vanishing of the quotient
obstruction (4.5), or to its derived analogue.

The next constructive datum remains the finite filtered matrix `kappa_L`.
Once it is written, equations (1.4) and (6.1) give a direct exact check for
the first small values of `L`; until then, any claimed actual small-`L`
chain-map computation would be using an unspecified matrix.

The checker `tools/check_endpoint-macaulay-relative-hom.py` verifies the
small two-term obstruction, cone null-homotopy criterion, four-condition
counterexample, and truncated module-closure rank criterion over `Q`.
