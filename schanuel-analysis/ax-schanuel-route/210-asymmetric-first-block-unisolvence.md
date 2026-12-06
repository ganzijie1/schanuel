# Asymmetric first-block grid unisolvence

## 1. Spectral columns

After the binomial frequency transform and removal of the common missing-edge
factor, the asymmetric source has columns

```text
G_(i,j,u,v)(w,s)
 =s^(i-j)(1+w)^(i+j) exp(usw) exp(avw/s),                    (1.1)
0<=i<=L-1,       0<=j<=L,       0<=u,v<B,
B=2L+1.                                                       (1.2)
```

At radial order `q`, its raw angular interval is

```text
-L-q<=n<=L-1+q,                                             (1.3)
```

of length `2L+2q`.

## 2. Exact first-block theorem

### THEOREM 2.1 -- ASYMMETRIC GRID UNISOLVENCE

For every `L>=1` and every `1<=T<=B`, all coefficient rows

```text
[w^q s^n],       0<=q<T,       -L-q<=n<=L-1+q               (2.1)
```

are linearly independent on the source (1.1).  Consequently

```text
rank J_asym(T)=sum_(q=0)^(T-1)(2L+2q)
              =T(2L+T-1).                                  (2.2)
```

### Proof

Suppose a row relation has coefficients `lambda_(q,n)`.  On a column
`(i,j,u,v)`, coefficient extraction gives

```text
sum_(ell+p+r=q, n=i-j+p-r)
 binom(i+j,ell) u^p (av)^r/(p!r!).                           (2.3)
```

For fixed `(i,j)`, the relation is a polynomial in `(u,v)` of degree at
most `T-1<B` in each variable.  It vanishes on the complete grid
`{0,...,B-1}^2`; tensor Vandermonde interpolation therefore makes every
coefficient of `u^p v^r` vanish.

Proceed downward in the radial index `Q=T-1,...,0`.  Assume all
`lambda_(q,n)` with `q>Q` vanish and choose `p+r=Q` in (2.3).  Terms with
`ell>0` have radial index greater than `Q`; only `ell=0` remains.  Hence

```text
lambda_(Q,i-j+p-r)=0.                                      (2.4)
```

The differences `i-j` fill every integer in `[-L,L-1]`, while `p-r`
fills `-Q,-Q+2,...,Q`.  Since the first interval contains consecutive
integers and has length at least two, their translates overlap and cover

```text
[-L-Q,L-1+Q].                                               (2.5)
```

Thus every order-`Q` coefficient vanishes.  Downward induction proves the
relation is zero, and summing the interval lengths gives (2.2).  QED.

This is the one-sided analogue of note 85 and is an all-degree
characteristic-zero theorem.

## 3. The reflected order is deep enough

Let `q_0=B-r_L-1` be the reflected first-block order of notes 208--209.

### THEOREM 3.1 -- REFLECTED AMPLITUDE DEPTH

For every `L>=3`,

```text
L<=q_0<B.                                                     (3.1)
```

The only positive degrees for which `q_0<L` are `L=1,2`.

### Proof

Using (3.4) of note 208 and writing `L=4k+s`,

```text
s=0: q_0-L=k-1,
s=1: q_0-L=k-1,
s=2: q_0-L=k-1,
s=3: q_0-L=k.                                                (3.2)
```

For `s=0`, admissibility gives `k>=1`; for `s=1,2`, the cases `k=0` are
exactly `L=1,2`; and for `s=3`, `k>=0`.  This proves the lower bound.  The
upper bound is already (3.5) of note 208.  QED.

Thus the reflected block contains the complete amplitude Wronskian range
`0,...,L` of note 82 whenever `L>=3`.  The two exceptional degrees are
exactly those in which the corner or central-interval behavior required a
separate finite certificate.

## 4. Consequence for the comparison cone

At order `q_0`, the frequency degrees are below `B`, so tensor Vandermonde
interpolation has no grid-annihilator relation.  Theorem 3.1 simultaneously
places the whole finite amplitude Wronskian inside the available radial
range.  Therefore both ingredients of the local fat-grid comparison are
actual isomorphisms at the reflected order:

1. frequency coordinates by the grid Vandermonde step in Theorem 2.1;
2. amplitude coordinates by note 82, or parity-locally by note 202.

### COROLLARY 4.1 -- NO LOCAL REFLECTED OBSTRUCTION

For `L>=3`, the reflected mapping cone of note 209 has no homology supported
on a single frequency chart or a single amplitude collision fibre at order
`q_0`.

### Proof

On either local piece the comparison matrix is the tensor product, after
unitriangular changes, of the two invertible matrices just listed.
Therefore its local mapping cone is contractible.  QED.

Any remaining reflected homology must consequently be a global gluing
class between frequency charts.  Since `q_0<B`, no product of the two grid
annihilators is present.  Closing the proof now requires showing that the
lower/upper cone-gauge Cech transition creates no such class in the
opposite-parity asymmetric sector.

