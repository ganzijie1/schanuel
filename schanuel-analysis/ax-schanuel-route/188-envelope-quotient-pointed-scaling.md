# Envelope-quotient scaling for the pointed problem

## 1. Why the ambient source overcounts

The ambient box `A_L` has dimension of order `L^(2m)`, but polynomials in
`I(E_R(W))` vanish on the entire radial orbit and at the identity. They
belong to every radial jet kernel and can account for a large kernel while
contributing nothing to pointed separation.

Therefore the pointed problem must be formed in the filtered coordinate
ring

```text
B=K_0[E_R(W)]=A/I(E_R(W)).                      (1.1)
```

The ideal `I(E_R(W))=I_R(infinity)` is `R`-stable, so the radial derivation,
dilation pullbacks, and evaluation at `o` descend to `B`. Put

```text
e=dim E_R(W).                                   (1.2)
```

For a fixed ample mixed filtration,

```text
dim B_L asymp L^e.                              (1.3)
```

By note 183, `e>=m+1`. This Ax--Schanuel dimension jump is exactly the
source surplus relevant after anchor-zero ambient directions are removed.
Note 770 gives the exact value

```text
e=m+a,   a=dim Zcl_(K_0)(C c).                                (1.4)
```

Thus condition (2.4) below is exactly `x N^m=o(L^a)`: each extra source
power is an explicit projective-direction transcendence degree.

## 2. The quotient radial map

Since `[k]W subset E_R(W)`, define

```text
J^E_(L,N,T): B_L -> direct_sum_(k<=N,q<T)
                         H^0(W,O(L+q,kL)),      (2.1)
```

by the same pullback and radial restriction as in note 182. The target
rank bound is unchanged:

```text
rank J^E_(L,N,T)
 <=C_W sum_(i=0)^a
       L^(m-1-i)(L+T)^(i+1)N^(m-i).            (2.2)
```

Here `a=dim pi_x(W)`. Write `T=Lx` with `1<<x<<N`. Consecutive terms in
(2.2) have ratio `x/N`, so the `i=0` upper-bound term dominates:

```text
rank J^E=O_W(L^m x N^m).                        (2.3)
```

Comparing with (1.3) gives the sufficient kernel condition

```text
x N^m=o(L^(e-m)).                               (2.4)
```

## 3. The minimal-envelope scale

In the difficult branch `e=m+1`, condition (2.4) is

```text
x N^m=o(L).                                     (3.1)
```

For

```text
x=N^beta,       0<beta<1,
L=N^ell,        ell>m+beta,                     (3.2)
```

the quotient kernel retains a fixed positive proportion and

```text
T/L=x -> infinity.                              (3.3)
```

Thus removing all automatic anchor-zero equations does not destroy the
strict analytic surplus. It makes the required growth of `L` larger but
leaves a broad polynomial parameter region.

When `e>=m+2`, the condition weakens to

```text
ell(e-m)>m+beta.                                (3.4)
```

The minimal envelope is quantitatively the worst branch, as predicted by
note 186.

## 4. Height ledger survives the quotient

Arithmetic Hilbert--Samuel on a fixed projective model of `E_R(W)` gives
average source and quotient slopes `O_E(L)`. For (3.2), the ratios to the
analytic scale remain

```text
NL/(NT)=1/x,
T/(NT)=1/N,
T log N/(NT)=log N/N,
T log(L+T)/(NT)=O(log N/N).                     (4.1)
```

All tend to zero. The corrected source quotient changes the dimension
condition but not the strict conditional height margin.

## 5. Nonvanishing on the scalar orbit

In the minimal branch, note 186 identifies

```text
E_R(W)_C=L_c x G_m^m
```

and proves that the scalar exponential curve is Zariski dense there.
Therefore every nonzero class in `B_L` restricts to a nonzero exponential
polynomial. No perturbation is needed in this branch.

For `e>=m+2`, a nonzero class on `E_R(W)` may still vanish on the smaller
complex orbit closure; the node-preserving perturbation or a further
orbit-closure quotient remains necessary.

## 6. What remains after the correction

A positive-dimensional quotient kernel still need not meet the affine
slice `P(o)=1`: it can lie inside the single evaluation hyperplane. Thus
(2.4) does not solve pointed consistency by dimension alone.

It does eliminate a false source of surplus and proves that the pointed
problem remains numerically feasible in the only source space whose
sections can be nonzero at the identity.

### TARGET 6.1 -- ENVELOPE-QUOTIENT POINTED SURVIVAL

For parameters (3.2), prove that either

```text
ker J^E_(L,N,T) notsubset ker e_o,              (6.1)
```

or the first dual zero-mode boundary class has an algebraic primitive of
height `o(NT log x)`.

This is the quotient-corrected version of the targets in notes 183--187.

The polynomial regime `x=N^beta`, `x<<N`, used above is a convenient
existence region but not optimal. Note 192 retains both mixed Hilbert terms
and proves the power-optimal choices: `N asymp x asymp L^(1/3)` for `m=2`,
and fixed `N` with `x asymp L^(1/2)` for `m>=3`.
