# Radial multicenter Hilbert ledger

## 1. The algebraic radial derivation

Put

```text
D_i=partial_(x_i)+y_i partial_(y_i),
R=sum_i x_i D_i.
```

Unlike the constant leaf direction `sum_i c_iD_i`, the derivation `R` is
defined over the field of definition of `W`. On the scalar exponential
curve `gamma(t)=(tc,exp(tc))` it satisfies

```text
(R P)(gamma(t))=t d/dt P(gamma(t)).              (1.1)
```

At every nonzero integer `k`, the conditions

```text
(R^qP)(gamma(k))=0,       0<=q<T,                (1.2)
```

are therefore equivalent to ordinary vanishing of order at least `T`.
Indeed, `(t d/dt)^q` and `t^q(d/dt)^q` are related by triangular Stirling
matrices with diagonal one. Scalar zeros do not require all coordinate
multi-jets `D^alpha` used in note 43.

## 2. Bigraded Hilbert polynomial

Compactify the additive and toric factors and write `A` and `M` for the
two nef hyperplane classes. Let

```text
r=dim W=m-1,
a=dim closure(pi_x(W)).
```

For sufficiently large `u,v`, the leading part of the bihomogeneous
Hilbert polynomial is

```text
H_W(u,v)
 =sum_(i=0)^a c_i u^i v^(r-i)+O_W((u+v)^(r-1)), (2.1)
```

where

```text
c_i=(A^i M^(r-i) . [W])/(i!(r-i)!) >=0.        (2.2)
```

The upper limit follows because `A^(a+1)` has zero intersection degree on
`W`. After fixing an ample model, this gives the uniform bound

```text
H_W(u,v)<=C_W sum_(i=0)^a (u+1)^i(v+1)^(r-i).  (2.3)
```

This form is needed when `u/v` varies; retaining only the `i=a` term is
in general invalid.

## 3. Radial multicenter rank bound

For a source box `A_L`, define

```text
J^rad_(L,N,T): A_L -> direct_sum_(k=1)^N direct_sum_(q=0)^(T-1)
                              H^0(W,O(L+q,kL)),

P |-> (([k]^*R^qP)|_W)_(k,q).                  (3.1)
```

Each application of `R` raises additive degree by at most one and does not
raise Laurent degree; pullback by `[k]` multiplies Laurent degree by `k`.

### THEOREM 3.1 -- RADIAL MULTICENTER CODIMENSION

```text
codim ker J^rad_(L,N,T)
 <=C_W sum_(i=0)^a
       L^(r-i) (L+T)^(i+1) N^(r-i+1).          (3.2)
```

More precisely, before simplifying the sums the right side is

```text
C_W sum_(i=0)^a sum_(q<T)sum_(k<=N)
                  (L+q+1)^i(kL+1)^(r-i).       (3.3)
```

### Proof

The rank of each component of (3.1) is at most its target Hilbert
function. Apply (2.3), then sum powers in `q` and `k`. Rank-nullity proves
(3.2). QED.

## 4. A nonempty asymptotic parameter region

Write

```text
T=L x,       x=N^beta,       L=N^ell,           (4.1)
```

where `0<beta<1`. Since `x/N ->0`, the largest term in (3.2) is the `i=0`
term. Using `r=m-1`, its ratio to `dim A_L asymp L^(2m)` is

```text
O_W(x N^m/L^m)=O_W(N^(beta+m-ell m)).           (4.2)
```

Hence every choice

```text
ell>1+beta/m                                    (4.3)
```

leaves a fixed positive kernel proportion for large `N`, while

```text
T/L=x=N^beta -> infinity.                       (4.4)
```

Thus the algebraic radial system has the strict zero-density margin of
note 42, for every additive projection dimension `a`.

## 5. Analytic and height ledger

The exponential type of a source box is `tau=O_c(L)`. Optimizing the disk
radius at `R_disk asymp NT/tau asymp Nx` gives a negative zero term

```text
N T log(T/tau) asymp beta N T log N.            (5.1)
```

The corrected per-rank height terms from notes 45 and 177, with the extra
linear target-slope term caused by the additive degree `L+q`, obey

```text
NL/(NT)=1/x,
T/(NT)=1/N,
T log N/(NT)=log N/N,
T log(L+T)/(NT)=O(log N/N),
L log N/(NT)=log N/(Nx).                        (5.2)
```

They are all `o(1)`. Conditional on a pointed inhomogeneous Siegel lemma
for (3.1), coefficient height is `o(NT)`, strictly below (5.1).

## 6. What this does and does not close

Theorem 3.1 corrects the global scale issue in notes 175 and 181 without
returning to the overdetermined coordinate-jet packet. Proper intersections
among the `[k]W` are harmless, as in note 180, because (3.1) uses a direct
sum of targets.

It does **not** prove that the affine slice

```text
ker J^rad_(L,N,T) intersect {P(o)=1}             (6.1)
```

is nonempty. When `o` belongs to a support `[k]W`, the `q=0` condition
conflicts with `P(o)=1`; when it does not, bounded-degree separation with
multiplicity `T` remains a genuine regularity problem. If the anchor lies
on the minimal support, replacing `P(o)` by the first nonzero radial
coefficient leads back to `RADIAL-COEFFICIENT DESCENT` in note 164. These
are now the only gates in the radial multicenter route; the dimension,
zero-density, collision, and conditional height ledgers have strict
margins.

### Later pointed-source correction

The ambient source count in Section 4 includes equations vanishing on the
entire radial envelope and therefore at the anchor. They cannot contribute
to pointed survival. Note 188 passes to the envelope coordinate ring. In
the worst minimal-envelope branch it replaces the sufficient condition
`ell>1+beta/m` by `ell>m+beta`; the strict zero-density and conditional
height margins nevertheless survive.
