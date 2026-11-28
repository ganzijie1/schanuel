# T4: lower-order mixed-jet lift and the Spencer obstruction

## 1. Exact integral binomial gauge before quotienting

In the ambient polynomial ring put

```text
D=partial_Z+J,       J=W partial_W,
q_k=D^k P,           v_k=J^k P.                       (1)
```

Since `partial_Z` and `J` commute,

```text
q_k=sum_(r=0)^k binom(k,r) partial_Z^(k-r) v_r.       (2)
```

For the additive Rees filtration, write `N=z partial_Z` and define the lower
triangular jet-index operator

```text
T(N)_(k,r)=binom(k,r) N^(k-r),       r<=k.            (3)
```

It is integral, has unit diagonal, and satisfies

```text
T(N)^(-1)=T(-N).                                      (4)
```

Indeed the `(k,s)` entry of the product is

```text
binom(k,s) N^(k-s) sum_(r=s)^k binom(k-s,r-s)(-1)^(r-s),
```

which is `1` for `k=s` and zero otherwise.  Thus on the **prolonged jet
module**, where the jet index is retained as a direct-sum coordinate, the
ordinary mixed packet and the Euler packet are integrally unitriangularly
equivalent.  Lower mixed terms introduce no Euler denominator there.

## 2. Why this does not yet identify Macaulay images

The Roy Macaulay map folds all jet-index summands into one polynomial target:

```text
(m_k)_k |-> sum_k m_k q_k.                            (5)
```

The entries of `T(N)` differentiate the polynomial target.  They are not
ordinary scalar source-column operations after the fold (5).  In general,
an ideal is not closed under differentiation.  The smallest counterexample
is

```text
P=Z:       (P,DP)=(Z,1),       (P,JP)=(Z,0).          (6)
```

Hence (2)--(4) cannot by themselves replace the Roy packet by pure Euler
jets.

There is a second obstruction after reduction modulo a fixed relation prime
`p`: `D` may act on the chosen filtered presentation while `partial_Z` and
`J` need not preserve `p` separately.  Therefore `T(N)` is an ambient gauge,
not automatically an endomorphism of `R_p`.

## 3. Infinite-window contraction after one localization

Let `C_0` be the normalized symbol complex obtained from the coefficient
Koszul row, `K(Y_1^a,...,Y_ell^a)`, and the fixed free relation resolution.
Work over

```text
O'=O[(g_a b! D_p D_fixed)^(-1)].                     (7)
```

In additive degree greater than `beta_p+ell*(a-1)`, Section 3 of
`T4-RELATION-REES-DEFECT.md` proves that `C_0` is acyclic.  Each degree
strand is a bounded complex of finite free `O'`-modules.  A bounded acyclic
complex of projectives is contractible: starting at one end, every cycle is
projective and every short exact sequence splits.  Choosing these splittings
strand by strand gives an additive-degree-preserving contraction on the
infinite high-degree bulk,

```text
d_0 h_0+h_0 d_0=1-pi,                                (8)
```

where `pi` projects to the low-degree, constant-row, and relation endpoint.

Let `delta` be the lower-additive-degree part of the actual mixed Roy
differential.  It must be lifted on the fixed free resolution from the
**actual map** defined by `D^kP`; one must not assume that `partial_Z` or `J`
acts on `R_p`.  The lift is constructed recursively: at each resolution
degree the failure of the previous square to commute is a cycle, and the
acyclic projective bulk supplies a preimage.  This gives

```text
d=d_0+delta,       d^2=0,                             (9)
```

with `delta` strictly lowering the additive filtration.

Because `delta h_0` is locally nilpotent, the finite Neumann sum

```text
h_infty=h_0(1+delta h_0)^(-1)
       =sum_(n>=0) (-1)^n h_0(delta h_0)^n            (10)
```

is defined on every element.  The basic perturbation identity gives

```text
d h_infty+h_infty d=1-pi_infty,                      (11)
```

where `pi_infty` is the transferred endpoint projection.  Thus the full
lower-order Roy differential creates no new interior Rees homology on the
infinite window after the single localization (7).

This argument uses the ambient gauge (2)--(4) only to identify the
perturbation as filtration-lowering.  Relation compatibility is supplied by
the recursive chain lift in (9), not by a nonexistent action of
`partial_Z` on the quotient.

## 4. Rectangular truncation and its exact commutator

Grade the prolonged source by multiplier degree `n` and jet order `k`, and
write its cells as

```text
B^(n,k)=M_n tensor e_k tensor C_rel.                  (12)
```

Besides the vertical Koszul/relation differential, the binomial gauge has
the elementary Spencer arrow

```text
S(m tensor e_k)=-k (partial_Z m) tensor e_(k-1),
S:B^(n,k)->B^(n-1,k-1).                               (13)
```

Its finite exponential is integral because

```text
S^t/t! =(-1)^t binom(k,t) partial_Z^t
```

on the `k`-th jet cell.  Thus the binomial coefficients in (2)--(4) are
exactly the cellwise parallel transport of this multiplier-degree/jet-order
bicomplex.  Identity (18) below is the square relation which moves a
`partial_Z` arrow from the polynomial factor to the multiplier factor.

Let

```text
R_T={(n,k): 0<=n<=T, 0<=k<=K},
Q_T=I_T P_T
```

be the projection onto this rectangle inside the infinite complex, and put

```text
d_T=P_T d I_T,       h_T=P_T h_infty I_T.             (14)
```

Using `P_T I_T=1` and (11), direct expansion gives

```text
d_T h_T+h_T d_T
 =1-P_T pi_infty I_T-epsilon_T,                       (15)

epsilon_T=P_T[d(1-Q_T)h_infty
                  +h_infty(1-Q_T)d]I_T.              (16)
```

Formula (16) is the desired truncation commutator.  Every term first exits
the rectangle and then returns.  Therefore it factors through the direct
sum of its four faces:

```text
F_mult^- : n<0 adjacent to n=0,
F_mult^+ : n>T adjacent to n=T,
F_jet^-  : k<0 adjacent to k=0,
F_jet^+  : k>K adjacent to k=K.                       (17)
```

For the usual downward-closed polynomial multiplier window some lower-face
summands vanish, but retaining all four makes the statement stable under
the source changes in (2)--(4).  The constant certificate grade and the
fixed relation-resolution homology already lie in `pi_infty`; they are not
new interior errors in (14).

The local identity which realizes the horizontal arrows of this bicomplex
is the Spencer commutator

```text
partial_Z(m f)-m partial_Z(f)=(partial_Z m) f.         (18)
```

Summing (18) cell by cell cancels every internal edge twice with opposite
sign.  Equations (15)--(17) are the chain-level form of that telescoping.

## 5. Ambient one-copy exponent

Before reducing by `p`, retain the additive-output degree together with the
jet index.  On coefficients of `Z^iW^r`, the pure Euler matrix is

```text
direct_sum_(i=0)^a V_b.                               (19)
```

Equation (2) says that the full mixed matrix is (19) left-multiplied by the
integral unitriangular matrix whose row formula is

```text
(h,k) <- sum_t binom(k,t) (h+t)!/h! (h+t,k-t).        (20)
```

The inverse has the same formula with sign `(-1)^t`.  Hence the mixed matrix
has the same Smith exponent `b!` as (19), independently of the additive
depth `a`.  This also follows from the bicomplex transport (13): its finite
exponential is unimodular.

Tensoring with a free multiplier module, taking direct sums, applying the
fold map, and quotienting a target are right-exact operations.  Each
preserves an annihilator of a cokernel.  Combining (19)--(20) with the
primitive coefficient Koszul row therefore shows that the **ambient**
mixed-to-normalized comparison is killed by

```text
D_amb=g_a b! D_fixed,                                 (21)
```

also after rectangular truncation.  No power depending on `A`, `K`, the
number of axes, or the multiplier rank is introduced by the mixed
differential itself.

Passing to the ordinary quotient by `p` preserves (21).  What is not
automatically preserved is the derived chain lift through a free resolution:
its `Tor` endpoint is the only possible source of an additional prime power.

## 6. What this proves integrally and what it does not

Equations (8)--(17) prove the full lower-order lift and four-face support
after the one localization (7).  In particular, no new prime outside
`g_a b! D_p D_fixed` can occur in the interior, and no chart or Hilbert-rank
determinant is introduced.

The ambient calculation above proves one-copy exponents for `g_a`, `b!`, and
`D_fixed`.  It does **not** by itself prove that the relation-derived
endpoint is killed by one copy of

```text
D_p.                                                  (22)
```

The recursive lift through `C_rel` could, a priori, use higher powers of the
fixed relation primes even though their support is fixed.  To retain the
one-copy claim of `T4-GLOBAL-COEFFICIENT-CECH-REES.md`, one still needs an
integral choice of the relation lift in (9) whose derived endpoint is killed
by `D_p`, or a direct rank-one Smith comparison showing that its higher
powers lie in the common `Cone(id_N)` and cancel.

The general prime-power exponent is supplied by the filtration theorem in
`T4-RELATION-PRIME-POWER-BARRIER.md`: if the endpoint filtration has length
`L_p`, it is killed by `D_p^L_p`.  Hence the general finite-place theorem is
closed with an `O_p(A)` logarithmic relation cost.  Only the optional
one-copy `D_p` refinement remains conditional; it is not part of the default
T4 theorem.
