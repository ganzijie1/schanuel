# T4 actual-labelled multigenerator four-face endpoint

Date: 2026-11-25

## 1. Verdict

For the fixed regular prime

```text
I=(f,g)=(V-U^2,W-UV) in Z[U,V,W]
```

and the non-tangent Roy derivation

```text
delta=partial_U+V partial_V+W partial_W,
```

there is now one finite based integer endpoint which simultaneously contains

```text
the actual Phi_q production labels and entries;
the two returned conormal columns;
the Koszul syzygy and its degree-three coherence cell;
the diagonal forward collar of two adjacent multiplier windows;
all four signed multiplier/jet faces;
evaluation on the relation variety;
Smith, a nontrivial primary consumer, and column norms.
```

The exact checker proves `d_tot^2=0`, literal cancellation of the common bulk
outside the forward collar, and a nontrivial primary summand using this same
matrix.  This closes the finite assembly gap between the three earlier
prototypes.  It does **not** prove the construction for an arbitrary relation
prime, higher conormal jets, all Roy windows, the all-parameter T2 metric, Gate
G, Gate I, or Schanuel's conjecture.

## 2. Actual production object

Use the genuine coefficient-Toeplitz entries

```text
Phi[(t,j,r),(s,m,k)]
 =2^(mj) binom(r,t-s) m^(t-s) (k)_(r-t+s) j^(k-r+t-s),       (2.1)
```

with the usual support conditions.  The checked adjacent windows are

```text
q_left=1, q_right=2,    0<=m<2, 0<=k<3,
0<=j<=1, 0<=r<=1,      0<=t<=3.                              (2.2)
```

Thus the common target basis has 16 labels and

```text
Phi_left : Z^12 -> Z^16,
Phi_right: Z^18 -> Z^16.                                     (2.3)
```

Every one of the twelve common production columns is literally equal in the
global target basis.  The new `s=2` layer is not forward closed under the
Spencer arrow

```text
(s,m,k) -> (s-1,m,k-1),       coefficient -sk.                (2.4)
```

Its smallest diagonal forward collar has twelve cells.  Six common cells
remain outside that collar; these, rather than the naive whole common layer,
are the cancellable common bulk.

## 3. Multigenerator conormal complex

For one relation multiplier `h=1`, order the degree-one roles as

```text
(r_f,r_g,-s_f,-s_g,-c_f,-c_g),
r_i=delta(h f_i), s_i=delta(h)f_i, c_i=h delta(f_i).           (3.1)
```

The based ambient complex is

```text
C3=S -> C2=S^4 -> C1=S^6 -> S,

d2=[p_f,p_g,q_R,q_S],       d3=(g,-f,-1,-1)^T,                (3.2)
```

where `p_f,p_g` are the two Leibniz cells, `q_R,q_S` are the shifted and
static Koszul lifts, and

```text
d1 d2=0,             d2 d3=0                                  (3.3)
```

hold in the ambient polynomial ring.  The checker re-verifies (3.3) before
any specialization.

Now evaluate on the actual quotient point

```text
(U,V,W)=(3,9,27).
```

Here `f=g=0`, while

```text
(delta f,delta g)=(3,-9),
d1=(3,-9,0,0,-3,9).                                          (3.4)
```

Consequently the conormal return remains visible and has exact content 3.
For every production source label, retain a full copy of (3.2), and compose
its evaluated `d1` with that label's actual `Phi_right` column.  This gives

```text
A3=Z^18 -> A2=Z^72 -> A1=Z^108 -> A0=Z^16.                   (3.5)
```

The twelve common adjacent labels carry identical six-role columns.  After
the genuine forward collar is removed, all `6*6=36` remaining role columns
cancel literally.

Specializing on `I` necessarily makes the coefficients `f,g` in the two
Koszul-lift columns zero.  Their degree-three coherence cell is nevertheless
retained, and the symbolic ambient complex is checked before specialization.
This distinction prevents the finite evaluated endpoint from being
misreported as an ambient arbitrary-prime resolution theorem.

## 4. Complete signed four-face totalization

Let

```text
K2=Z^4 -> K1=Z^12 -> K0=Z^9                                (4.1)
```

be the split complete four-face complex.  Its four lower and four upper cells
are respectively the lower/upper multiplier and lower/upper jet faces.
Totalize (4.1) with (3.5), using

```text
d(x tensor y)=d_K x tensor y+(-1)^deg(x) x tensor d_A y.      (4.2)
```

The one literal complex has dimensions

```text
T5 -> T4 -> T3 -> T2 -> T1 -> T0
72    504   1458  2008  1164  144.                           (4.3)
```

All five products of consecutive displayed integer differentials are zero.
The endpoint matrix used below is exactly

```text
Phi_actual=d_tot,1 : Z^1164 -> Z^144.                         (4.4)
```

No separately isomorphic matrix is substituted for (4.4).

## 5. Smith group and explicit consumer

The Smith factors of (4.4) are

```text
1 (128 times), 3 (13 times), 6 (once),                       (5.1)
```

and its rational rank is 142.  Therefore

```text
coker(Phi_actual) = Z^2 direct-sum (Z/3Z)^13 direct-sum Z/6Z. (5.2)
```

This is a genuine primary endpoint, not an externally adjoined cyclic group.
There is also an explicit order-three class.  Let `v` be the first actual
`Phi_right` column, placed in the constant `K` coordinate of `T0`.  The first
conormal-role column of (4.4) is exactly `3v`, so `3[v]=0`.  Modulo 3 every
relation column vanishes, while the four-face columns have zero support in
the constant `K` coordinate.  Hence `[v]` is nonzero.  A coordinate functional
on a unit entry of `v`, reduced modulo 3, kills all columns of (4.4) and sends
`[v]` to 1.  This is an explicit same-matrix consumer

```text
coker(Phi_actual) -> Z/3Z.                                   (5.3)
```

The modular rank is 128, fourteen below the rational rank, exactly matching
the fourteen Smith factors divisible by 3.  This also separates the primary
torsion in (5.2) from the two free quotient coordinates.

## 6. Column height

Every conormal endpoint column satisfies the exact product identity

```text
||Phi_label tensor c_role||_1
   =||Phi_label||_1 |c_role(3,9,27)|.                         (6.1)
```

For the six roles the scalar norms are `(3,9,0,0,3,9)`.  The maximum column
one-norm of the full same matrix (4.4) is 72.  Thus this finite assembly adds
the local conormal coefficient cost once; it does not exponentiate it by the
number of bulk cells.

## 7. Gate consequence and strict boundary

This audit supplies the previously missing finite compatibility test:

```text
actual Phi labels
 -> complete multigenerator syzygy/coherence cells
 -> forward-collar adjacent cancellation
 -> complete signed four-face totalization
 -> evaluation, Smith consumer, and norm on one endpoint.     (7.1)
```

For this fixed two-generator prime and this finite first-jet packet, the
same-object portion of `SL-3c/SL-4/SL-5/SL-6` is now realized literally.
The following remain open and are not consequences of (7.1):

1. a Schreyer/connection construction for every relation prime and every
   higher conormal jet;
2. uniform adjacent cancellation for all production cutoffs and all Roy
   axes;
3. comparison of (4.4)'s Euclidean metric with the actual all-parameter T2
   Birkhoff frame and Roy smallness;
4. arbitrary-dimensional Gate G, Gate I, and Schanuel's conjecture.

## 8. Exact checker

Run

```text
python computations/t4_actual_labelled_multigenerator_four_face.py
```

The checker emits

```text
ACTUAL_LABELLED_MULTIGENERATOR_FOUR_FACE=PASS
```

only after checking the ambient symbolic syzygy identities, production-label
identity, forward collar, all signed square-zero products, exact Smith form,
explicit order-three class and consumer, and same-matrix column norms.
