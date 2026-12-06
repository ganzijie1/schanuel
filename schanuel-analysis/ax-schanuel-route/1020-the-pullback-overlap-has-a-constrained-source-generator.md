# The pullback overlap has a constrained source generator

Status: strict, reflection-equivariant chain map from an enlarged chart
source to the exact pullback complex of Note 1009.  Every grid overlap now
has a source generator and maps to its literal common carrier.  The added
overlap block is contractible, so this construction reduces the remaining
quasi-isomorphism question exactly to whether the Ferrers chart vertices
generate all of `Rel_T`; that surjectivity is not proved here.

## 1. The reflected-carrier coordinate warning

Retain the notation

```text
G_2=direct_sum_(i,j) S_(<T-2B),
Q_T={(A,C):P_uA+P_vC belongs to im S_T},
d_2(H)=(-P_vH,P_uH),
pi:Q_T -> Rel_T.                                             (1.1)
```

For a lower chart vertex `x^-`, let `g^-(x^-)=G` be its carrier, so

```text
kappa_0(x^-)=(0,G).                                           (1.2)
```

If `x^+=rho x^-`, its global upper carrier is not generally `G`; it is

```text
g^+(x^+)=tau G,
kappa_0(x^+)=(tau G,0),                                      (1.3)
```

where `tau` sends `(i,j,u,v)` to `(j,i,v,u)`.  Equation (3.3) of Note 1008
says exactly (1.3).  It says that the carriers agree **after reflection of
coordinates**, not that `tau G=G` inside the fixed global coordinates of
`Q_T`.

Consequently the tempting source expression has image

```text
kappa_0(-P_v x^+ +P_u x^-)=(-P_v tau G,P_uG),                  (1.4)
```

whereas

```text
d_2(G)=(-P_vG,P_uG).                                          (1.5)
```

They agree if and only if `tau G=G`.  Moreover, applying `d_1` to (1.4)
gives

```text
P_uP_v(G-tau G),                                              (1.6)
```

not zero in general.  Thus a reflected pair by itself is not a Koszul
overlap in the fixed coordinates of (1.1).  The phrase "common reflected
carrier" in Notes 1008--1009 must retain its `tau`; dropping it would give
the wrong source boundary.

This is visible in the smallest actual examples.  For the `L=1,h=0`
lower layer, the `(i,j)=(0,1)` carrier is `1`, while the corresponding
component of `tau G` is zero.  The checker below constructs this from the
original rational Hermite rows.

## 2. Genuine chart-to-chart fiber overlaps

Let `C_0^+` and `C_0^-` denote the upper and lower quotient-data vertex
sources, extended by the polynomial coefficients that remain inside the
cutoff.  Their genuine common-carrier fiber product is

```text
I_T=C_0^+ times_E C_0^-
   ={(x^+,x^-):g^+(x^+)=g^-(x^-)=H}.                           (2.1)
```

For `xi=(x^+,x^-) in I_T`, adjoin a degree-one generator `Omega_xi` and
define

```text
partial Omega_xi=-P_v x^+ +P_u x^-,
kappa_1(Omega_xi)=H.                                          (2.2)
```

Then (2.2) is a strict chain square:

```text
kappa_0 partial Omega_xi
 =(-P_vH,P_uH)
 =d_2 kappa_1(Omega_xi).                                      (2.3)
```

This is the desired formula whenever a common carrier is already present
on both chart sides.  A merely reflected pair belongs to (2.1) precisely
when its carrier is `tau`-invariant.  The distinction is a coordinate
condition, not a sign choice.

## 3. Universal constrained overlap source

The fiber product (2.1) need not contain every `H in G_2`.  To represent
the entire kernel of `pi` without asserting an unproved chart-generation
statement, introduce two abstract copies of `G_2`:

```text
O_T=<Omega_H:H in G_2>       in degree one,
B_T=<b_H:H in G_2>           in degree zero.                   (3.1)
```

The symbol `b_H` is one **constrained pair**, not two separately admissible
pure quotient generators.  Define

```text
partial_O(Omega_H)=b_H,
kappa_1(Omega_H)=H,
kappa_0(b_H)=(-P_vH,P_uH)=d_2(H).                              (3.2)
```

Because

```text
d_1(-P_vH,P_uH)=-P_uP_vH+P_vP_uH=0,                           (3.3)
```

the image of `b_H` belongs to `Q_T`, and `pi kappa_0(b_H)=0`.
Equations (3.2) give the literal commuting square

```text
O_T  --------partial_O--------> B_T
 |                              |
kappa_1                       kappa_0
 |                              |
G_2 -------------d_2----------> Q_T.                           (3.4)
```

No assertion that either pure term `(-P_vH,0)` or `(0,P_uH)` separately
lies in `Q_T` is needed.  Only their constrained pair is used.

## 4. Attachment to the Ferrers comparison

Let

```text
C_1^F --delta_F--> C_0^F                                    (4.1)
```

be the reflected two-chart Ferrers source.  On pure chart edges, Note 1018
proved

```text
kappa_0 delta_F=0,       kappa_1^F=0.                          (4.2)
```

Define the overlap-completed source

```text
C_hat_1=C_1^F direct_sum O_T,
C_hat_0=C_0^F direct_sum B_T,

delta_hat(E,Omega_H)=(delta_F E,b_H).                          (4.3)
```

Extend the comparison by (3.2), while retaining the actual divide-after-
action map on `C_0^F`.  Equations (3.4) and (4.2) prove

```text
d_2 kappa_hat_1=kappa_hat_0 delta_hat.                          (4.4)
```

Thus (4.4) is a strict chain map into the exact pullback complex, not just
a quotient-level analogy.  The mixed Weyl--grid correction of Note 1019
acts on the Ferrers summand; the constrained overlap summand (3.2) already
uses the ordinary central grid identity (3.3).  Their direct-sum attachment
introduces no new commutator.

## 5. Reflection and the exterior sign

On polynomial families let `tau_0` exchange `(i,j,u,v)` with
`(j,i,v,u)`.  Reflection on the oriented grid degree two is

```text
tau_2(H)=-tau_0(H).                                            (5.1)
```

Indeed,

```text
tau_Q d_2(H)
 =tau_Q(-P_vH,P_uH)
 =(P_v tau_0H,-P_u tau_0H)
 =d_2(-tau_0H).                                                (5.2)
```

Define on the source

```text
tau(Omega_H)=Omega_(-tau_0H),
tau(b_H)=b_(-tau_0H).                                         (5.3)
```

Then `tau^2=1`, `tau partial_O=partial_O tau`, and both vertical arrows in
(3.4) are reflection equivariant.  This is the source-level origin of the
minus sign on `gamma_u wedge gamma_v`.

## 6. Exact homological reduction

The map `partial_O:O_T -> B_T` is the identity on its labels, hence it is a
contractible two-term block.  Since `d_2` is injective, (3.4) identifies it
with the contractible kernel subcomplex

```text
G_2 --d_2--> im(d_2) subset Q_T.                               (6.1)
```

Consequently

```text
H_1(C_hat)=H_1(C^F),
H_0(C_hat)=coker(delta_F),                                     (6.2)
```

and the target has

```text
H_1(G_2 -> Q_T)=0,
H_0(G_2 -> Q_T)=Rel_T.                                        (6.3)
```

For the finite Ferrers presentation `delta_F` is injective by Note 1015,
so the degree-one homology on both sides is zero.  Therefore the completed
comparison is a quasi-isomorphism **if and only if** the remaining map

```text
coker(delta_F) -> Rel_T                                       (6.4)
```

is an isomorphism.  Construction of the overlap block proves neither
surjectivity nor injectivity of (6.4).  It isolates them: the only remaining
homological issue is the chart-generation/triangular-inverse theorem, not a
missing grid-overlap generator.

## 7. Exact verification

Run

```text
python tools/check-pullback-overlap-source.py
```

For 18 actual lower/reflected-upper carrier families with `1<=L<=3`, the
checker starts from the original Hermite rows, divides by the appropriate
single grid factors, and verifies exactly over `Q`:

1. `g^+(rho x)=tau g^-(x)`;
2. `d_1d_2=0` for every constrained source overlap;
3. the chain square (3.4);
4. the oriented reflection formula (5.2) and `tau^2=1`;
5. formula (1.6) for the naive reflected-pair boundary;
6. the fiber-product formula (2.3).

Only one of those 18 reflected examples is literally `tau`-invariant.  This
simultaneously validates the overlap construction and rules out silently
replacing `tau G` by `G` in the global pullback coordinates.
