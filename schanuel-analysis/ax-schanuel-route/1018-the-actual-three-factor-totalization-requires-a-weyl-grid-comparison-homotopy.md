# The actual three-factor totalization requires a Weyl--grid comparison homotopy

Status: theorem for the signed **central** totalization and for the existing
one-chart Hermite-to-grid comparison square; obstruction theorem for the
naive Ferrers--grid tensor product.  Note 1019 subsequently supplies the
linear amplitude-Koszul comparison functorially from the strong retract.
The separate Weyl--grid Note 1019 subsequently supplies the required
twisted lift.  The remaining issue is reflected-overlap generation and the
filtered quasi-isomorphism, not the square of the total differential.

This distinction is essential.  Notes 1007 and 1009 prove two correct but
different facts: the ordinary Koszul factors have a signed tensor product,
and the actual Hermite relation space is the quotient of a grid pullback.
They do not imply that the noncommutative Ferrers differential can be
tensored coefficientwise with the grid differential.

## 1. The three displayed factors

Fix a finite Ferrers truncation.  Its presentation is

```text
C^F_1 --delta_F--> C^F_0,                         (1.1)
```

where `C^F_1` has the edge generators `E_(c,H)`, `C^F_0` has the vertices
`V_(c,H)`, and `delta_F` is equation (2.2) of Note 1014.  It is injective by
Notes 1015--1016.  Its coefficients lie in

```text
W=Q<z,D>/(Dz-zD-1),                               (1.2)
```

not in a commutative polynomial ring.

The amplitude and frequency complexes are

```text
K_A=K(x^(L+1),y^(L+1)),
K_G=K(P_u,P_v).                                    (1.3)
```

Write their ordered exterior generators as `(e_x,e_y)` and
`(gamma_u,gamma_v)`.  The degree-two conventions are

```text
d_A(e_x e_y)=x^(L+1)e_y-y^(L+1)e_x,
d_G(gamma_u gamma_v)=-P_v gamma_u+P_u gamma_v.     (1.4)
```

The second sign agrees with the actual reflection sign in Note 1009.

## 2. The central signed totalization

First replace every entry of `delta_F` by a central symbol.  On a homogeneous
tensor of tridegree `(p,q,r)` define

```text
D(a tensor b tensor c)
 =delta_F(a) tensor b tensor c
  +(-1)^p a tensor d_A(b) tensor c
  +(-1)^(p+q) a tensor b tensor d_G(c).            (2.1)
```

### Theorem 2.1 -- CENTRAL THREE-FACTOR TOTALIZATION

Under the pairwise-commuting coefficient hypothesis, `D^2=0`.  The mixed
boundaries forced by (2.1) include

```text
D(E e_x)       =delta_F(E)e_x-x^(L+1)E,
D(e_x gamma_u) =x^(L+1)gamma_u-P_u e_x,
D(E gamma_u)   =delta_F(E)gamma_u-P_u E,           (2.2)

D(E e_x gamma_u)
 =delta_F(E)e_x gamma_u
  -x^(L+1)E gamma_u
  +P_u E e_x.                                     (2.3)
```

The pure squares vanish and every pair of cross terms cancels.  Equation
(2.3) records the otherwise easy-to-miss positive sign on the third term.
The checker verifies all `2*4*4=32` exterior states.

This theorem is the precise content of the formal tensor statement in Note
1007.  Its commuting hypothesis must be checked before applying it to the
actual Ferrers module.

## 3. The actual Ferrers and grid differentials do not commute

For an edge of Note 1014, its lower-layer coefficient has the form

```text
B=z P^a+R P'P^(a-1),       a=R-r_D>=1.            (3.1)
```

The lower grid differential multiplies by the same operator `P=P(D)`.  From
`Pz=zP+P'` one gets the literal Weyl commutator

```text
[P,B]=PB-BP=P'P^a != 0.                            (3.2)
```

Consequently the square of the naive mixed differential on
`E_(c,H) gamma_v` contains a nonzero component

```text
P delta_F(E)-delta_F(E)P,                          (3.3)
```

whose `V_(c,H-1)` coefficient is `P'P^a` up to the orientation sign.  The
`R P'` term in (3.1) commutes with `P` and cannot cancel (3.2).

### Corollary 3.1 -- NO NAIVE ACTUAL TENSOR PRODUCT

The complex `C^F tensor K_G` with differential obtained by simply inserting
the actual Weyl entries into (2.1) does **not** satisfy `D^2=0`.  Therefore
`C^F tensor K_A tensor K_G` is not yet an actual Hermite complex, even
though its exterior signs are correct.

This is not a contradiction with the edge identity.  It says that applying
a Weyl row operator and then taking the single-grid quotient carrier is not
the same operation as multiplying the already-divided carrier by that Weyl
coefficient.

## 4. The genuine comparison already proved at quotient-data level

Let `epsilon_F:C^F_0 -> Rel_T` send a vertex to its actual Hermite row
relation.  Let

```text
G_2=direct_sum S_(<T-2B),
G_1=Q_T,
d_2(H)=(-P_v H,P_u H),
pi:G_1 -> Rel_T                                  (4.1)
```

be the exact pullback presentation of Note 1009.  For a lower vertex
`V` with actual row `lambda_V`, define

```text
kappa_0(V)=(0,S_T(lambda_V)/P_v),                 (4.2)
```

and use the reflected formula `(S_T(lambda_V)/P_u,0)` in the upper chart.
Notes 1008, 1012 and 1013 prove the divisibility needed in (4.2), and

```text
pi kappa_0=epsilon_F.                             (4.3)
```

For an edge `E`, exactness of (4.1) gives a unique `kappa_1(E)` satisfying

```text
d_2 kappa_1(E)=kappa_0 delta_F(E),                (4.4)
```

provided `kappa_0` is evaluated by applying each actual Hermite row
operator first and dividing its spectral polynomial afterwards.  On every
pure lower-chart or pure upper-chart Ferrers edge,

```text
kappa_0 delta_F(E)=0,       kappa_1(E)=0.          (4.5)
```

Indeed `delta_F(E)` is the literal zero row, and all its operated summands
remain divisible by the same single grid factor.  The uniqueness in (4.5)
uses injectivity of `d_2`.  The checker verifies (4.5), component by
component after monic division, in 1148 exact amplitude-edge cases.

Thus there is a real augmented comparison square

```text
C^F_1 --------delta_F-------> C^F_0 ----epsilon_F----> Rel_T
 |                              |                         ||
kappa_1                       kappa_0                     ||
 |                              |                         ||
G_2 -------------d_2--------> Q_T --------pi----------> Rel_T.   (4.6)
```

It is not the coefficientwise tensor product ruled out by Corollary 3.1.
The distinction is exactly the divide-after-action rule in (4.2)--(4.5).

What is still absent is a source generator for every mixed reflected
upper/lower overlap and a proof that its image under `kappa_1` is the common
carrier `H`.  Note 1009 proves that such overlaps in `Q_T` are precisely
`im d_2`; it does not prove that the current Ferrers source contains all of
them or that (4.6) is a quasi-isomorphism.

## 5. Amplitude lift: corrected by Note 1019

The spectral target of Note 1009 is, as a vector space,

```text
E_T=A_L tensor Q[u,v]_(<T),
A_L=Q[x,y]/(x^(L+1),y^(L+1)).                    (5.1)
```

Notes 64, 90 and 150 give an integral Koszul resolution of `A_L` and a
chain lift of the cone gauge.  However, the actual map

```text
S_T:R_T -> E_T                                   (5.2)
```

and the compatibility condition defining `Q_T` are currently only maps and
subspaces after passage to `A_L`.  No cited note gives:

```text
an amplitude-Koszul lift of S_T,
a resolution of the pullback subspace Q_T,
or mixed homotopies cancelling (3.2).             (5.3)
```

The canonical rectangle monomial representative is merely a linear section
of `A_L`; by itself it does not make `im S_T` or `Q_T` a subcomplex of the
amplitude resolution.  Note 150 explicitly records the remaining dependence
of the spectral factors on `UV`, so independence of the two factors cannot
be assumed.

This section records the gap as it stood before the retract observation.
Note 1019 closes the **linear chain-level** version of it: for the strong
retract `K_A <-> A_L`, every linear quotient operator `f` lifts strictly as
`i_A f p_A`, and compositions are preserved because `p_A i_A=1`.  Thus
`S_T`, the pullback sequence, and reflection all have integral
amplitude-Koszul lifts without requiring them to be multiplication maps.

No multiplicative amplitude lift is needed.  The obstruction (3.2) is
instead removed by the explicit Weyl--grid twisted lift of the later Note
1019: on a grid exterior state containing the relevant generator, replace
`B` by `B-P'P^(a-1)`.  The identity
`P(B-P'P^(a-1))=BP` makes every mixed square vanish without inverting `P`.

## 6. Exact remaining construction

The missing global comparison has now been narrowed to the following data.

1. Add the reflected overlap generators whose comparison is the common
   carrier `H` in (4.4).
2. Prove that these generators exhaust the pullback overlaps and that the
   resulting comparison is a filtered quasi-isomorphism.
3. Apply the already constructed Weyl--grid twisted differential and the
   amplitude strong-retract lift, and only then pass to the SDR/HPL formulas
   of Note 1007.

The differential-level three-factor complex is now valid, but it must not
be confused with the still-unproved comparison theorem: until the overlap
generation and filtered quasi-isomorphism are written, it is not yet a
presentation of every actual Hermite relation.

## 7. Verification

Run

```text
python tools/check-actual-koszul-totalization-boundary.py
```

It verifies:

```text
D^2=0 on all 32 central exterior states;
the three mixed signs in (2.2)--(2.3);
[P,zP^a+R P'P^(a-1)]=P'P^a for 1<=a<=6;
the actual divide-after-action square (4.5) in 1148 exact cases.
```
