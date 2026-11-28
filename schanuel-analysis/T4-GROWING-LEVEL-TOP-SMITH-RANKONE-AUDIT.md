# T4 growing-level top-Smith rank-one audit

Date: 2026-11-27

## 0. Verdict

Let

```text
K=ker_Z O_(A,B,T),
O_(A,B,T)P=((D^kP)(0,1))_(0<=k<T),
D=partial_Z+W partial_W,
R_c(P)=P(Z,c).
```

The factor `|c-1|^T` in the full index of `R_c(K)` is genuine, but it
does not give a uniformly surviving scalar on one auxiliary polynomial.
There are two distinct rank-one objects.

1. Division by `exp(z)-c` gives an explicit last-jet functional.  Its value
   on every `P in K` is exactly `(c-1)^T S_P(c)`, where `S_P` is an integer
   polynomial of degree at most `B-1`.
2. The largest Smith factor gives an abstract primitive quotient functional.
   It can be much larger than the primitive content of the explicit last-jet
   functional; the two must not be identified.

Neither object supplies the missing same-`P` survival theorem.  For any
predetermined `L` scalar quotient reads, their exact common kernel in `K`
has rank at least

```text
rank K-L=(A+1)(B+1)-T-L.                              (0.1)
```

Thus even `L=B+1` growing levels leave a kernel of the full active
`N^(9/5+o(1))` rank.  Exact computation at `(A,B,T)=(3,6,6)` shows that the
seven top-Smith reads at `c=3^n`, `1<=n<=7`, are independent on `K`, yet
their common kernel still has rank `15`.

Moreover the image lattices do not form a tower when `c-1` forms a
divisibility tower.  Already `R_9(K)` is not contained in `R_3(K)`, and
`R_81(K)` is not contained in `R_9(K)`.  Therefore the RH-style idea of
accumulating one compatible top quotient through `3,9,81,...` is false for
the literal return lattices.

```text
FULL SPECIALIZATION INDEX HAS |c-1|^T:             TRUE
EXPLICIT RANK-ONE LAST-JET DIVISIBILITY:            PROVED
EXPLICIT LAST-JET READ IS THE TOP SMITH READ:        FALSE
B+1 TOP-QUOTIENT LEVELS FORCE SAME-P SURVIVAL:       FALSE
RETURN LATTICES AT 3,9,81 ARE NESTED:                FALSE
GROWING LEVEL ALONE CLOSES SCHANUEL GATE:            FALSE
SCHANUEL PROVED:                                     FALSE
```

## 1. The explicit last-jet functional

Put `d=c-1` and define the Eulerian numerator by

```text
(d/dz)^r [1/(exp(z)-c)]_(z=0)=-E_r(c)/d^(r+1),
E_0(c)=1,
E_r(c)=sum_(m=0)^(r-1) <r,m> c^m.                   (1.1)
```

For `q(Z)=R_c(P)=sum_(i=0)^A q_i Z^i`, define

```text
L_(c,k)(q)
 =sum_(i=0)^min(A,k) (k)_i d^i E_(k-i)(c) q_i.      (1.2)
```

Polynomial division in `W` gives

```text
P(Z,W)=q(Z)+(W-c)Q_c(Z,W),
Q_c=(P(Z,W)-P(Z,c))/(W-c).                          (1.3)
```

Since `P(z,exp z)` has its first `T` jets equal to zero, division of its
Taylor series by `exp(z)-c` gives, for every `0<=k<T`,

```text
L_(c,k)(R_cP)=d^(k+1) (D^k Q_c)(0,1).               (1.4)
```

This is an exact scalar divisibility theorem, not an exterior-index
inference.

For `k=T-1`, expand the divided difference:

```text
S_P(c)=(D^(T-1)Q_c)(0,1)
      =sum_(r=0)^(B-1) c^r
         sum_(j=r+1)^B sum_(i=0)^A
           c_(i,j) (T-1)_i (j-1-r)^(T-1-i).         (1.5)
```

Hence `S_P in Z[c]`, `deg S_P<=B-1`, and

```text
L_(c,T-1)(R_cP)=(c-1)^T S_P(c).                     (1.6)
```

If `S_P` is nonzero, `B` distinct levels suffice to find a nonzero read.
The missing premise is exactly `S_P != 0`.  It is false on a large linear
subspace of `K`.

For example, at `(A,B,T)=(2,3,8)`, the polynomial with coefficient rows
ordered by `W^j` and then `1,Z,Z^2`,

```text
(1701,573,55),
(-6636,-1620,-944),
(5019,-2115,361),
(-84,12,0),                                           (1.7)
```

is nonzero, has all eight origin jets equal to zero, and satisfies
`S_P(c)=0` identically.  Thus its last-jet read vanishes at every level,
not merely at a finite exceptional set.

## 2. Why this is not the largest Smith quotient

Let `H_c` be a column-HNF basis of `R_c(K)` and let `D_c` be its largest
Smith invariant.  A primitive row `ell_c` realizes the top cyclic quotient
when

```text
gcd{ell_c(x):x in R_c(K)}=D_c.                       (2.1)
```

Such a row can be extracted exactly from `D_c H_c^(-1)`.  This construction
proves scalar content directly.  It does not infer it from `det H_c`.

The explicit row (1.2) need not be a top row.  At

```text
(A,B,T,c)=(3,4,14,3),
Smith(R_c(K))=(2,4,4,1536),                          (2.2)
```

whereas the primitive form of `L_(3,13)` has content only `4` on the same
image lattice.  Consequently the convenient polynomial-in-`c` identity
(1.6) cannot be promoted to the largest Smith factor.

Conversely, existence of an abstract top row does not imply it is nonzero
on the Waldschmidt/Roy polynomial.  It has an exact hyperplane kernel.

## 3. Common kernel of many actual top quotients

For each selected level `c_l`, choose any primitive top character `ell_l`
as in (2.1).  On the original coefficient lattice it is the single row

```text
P -> ell_l(R_(c_l)P).                                (3.1)
```

Intersecting `L` such kernels with the saturated origin kernel loses at
most `L` ranks, proving (0.1).  This statement is independent of the Smith
basis and remains true if each top character is chosen optimally.

At `(A,B,T)=(3,6,6)`, `rank K=22`.  Exact HNF/Smith extraction for

```text
c=3,9,27,81,243,729,2187                            (3.2)
```

shows that all seven top rows are independent modulo the origin rows.
Their common exact-zero kernel therefore has rank `22-7=15`.  This is the
best possible rank loss for seven scalar reads, and it is still far from
observing all nonzero `P`.

There is already a small two-level witness.  With coefficient rows ordered
by `W^j` and then `1,Z,Z^2,Z^3`, take

```text
(157,218,83,12),
(-164,-68,53,-13),
(7,0,0,0),
(0,0,0,0),...,(0,0,0,0).                            (3.3)
```

It has six exact origin jets.  Its returns are

```text
R_3(P)=(-272,14,242,-27),
R_9(P)=(-752,-394,560,-105),                         (3.4)
```

so neither return is zero, but the respective primitive top-Smith
characters both give scalar value zero.  Thus choosing a level where the
return polynomial is nonzero does not ensure top-quotient survival.

At the active powers,

```text
rank K=N^(9/5+o(1)),        B+1=N^(3/5+o(1)).        (3.5)
```

The common-kernel rank remains `N^(9/5+o(1))`.  One rank-one quotient per
level cannot replace an `(A+1)`-dimensional/exterior observability theorem.

## 4. The return lattices do not nest

For `(A,B,T)=(3,6,6)`, column-HNF bases are

```text
H_3 = [[8,0,0,0], [0,2,0,0], [0,0,2,0], [1,1,0,2]],
H_9 = [[16,0,0,0], [6,16,0,0], [2,6,8,0], [72,66,43,128]].  (4.1)
```

The transition contains

```text
(H_3^(-1)H_9)_(4,1)=67/2.                            (4.2)
```

Therefore `R_9(K)` is not contained in `R_3(K)`.  Likewise

```text
(H_9^(-1)H_81)_(2,1)=-115/8,                         (4.3)
```

so `R_81(K)` is not contained in `R_9(K)`.  Although
`2 | 8 | 80`, divisibility of the diagonal constants `c-1` does not prevent
the image lattices from rotating.  There is no literal compatible Smith
tower on which one can accumulate the same cyclic quotient without new
comparison maps and their finite/archimedean costs.

## 5. Height ledger

The raw divisor in (1.6) has logarithm `T log(c-1)`.  But the coefficient
`E_(T-1)(c)` of the same raw functional has leading term `c^(T-2)`, so its
archimedean height already has the same order `T log c`.  Primitive
normalization divides the scalar divisor and the row coefficients by the
same common content; it does not create a free surplus.

For `n=O(log N)`, both terms have the critical `N^(27/20+o(1))` scale.  For
`n=N^(3/5+o(1))`, both have exponent

```text
27/20+3/5=39/20.                                     (5.1)
```

Thus the explicit last-jet row has no proven strict product-formula margin.
The abstract top row can have much larger finite content, but Sections 3
and 4 show that it lacks same-object survival and tower compatibility.

The remaining legitimate target is therefore stronger and precise: build
a family of rank-one quotient reads whose common kernel misses the actual
Roy short space, with controlled bases/comparison maps and an archimedean
height strictly smaller than the retained finite content.  None of those
three properties follows from the specialization index alone.

## 6. Reproduction

Run:

```powershell
python computations/check_t4_growing_level_top_smith_rankone.py
```

The checker verifies (1.4)--(1.7), the strict last-jet/top-Smith gap, exact
top characters for seven growing levels, the rank-15 common kernel, the
two-level nonzero-return witness, both non-nesting transitions, and the
active exponent ledger.
