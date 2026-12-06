# Exact grid unisolvence in the first radial block

## 1. Spectral form of the centered columns

Apply the unitriangular binomial changes

```text
(exp(sw)-1)^U       <-> exp(usw),
(exp(aw/s)-1)^V     <-> exp(avw/s),               (1.1)
```

with `0<=u,v<B`.  Up to nonzero column scalars, the centered columns become

```text
G_(i,j,u,v)(w,s)
 =s^(i-j)(1+w)^(i+j)
  exp(usw) exp(avw/s).                            (1.2)
```

Write

```text
e=i-j,       d=i+j.                               (1.3)
```

The coefficient of `w^q s^n` is

```text
sum_(ell+p+r=q, n=e+p-r)
 binom(d,ell) u^p (av)^r/(p!r!).                  (1.4)
```

This is the spectral version of the centered Stirling formula and is related
to it by invertible row/column triangular transformations.

## 2. No relation before the first annihilator block

### THEOREM 2.1 -- FIRST-BLOCK GRID UNISOLVENCE

For every `L>=0`, `B=2L+1`, and `1<=T<=B`, all coefficient rows

```text
[w^q s^n],       0<=q<T,       -L-q<=n<=L+q      (2.1)
```

are linearly independent on the centered source.  Consequently

```text
rank J_L(T)=sum_(q=0)^(T-1)(B+2q)=BT+T(T-1)       (2.2)
```

through the entire first block.

### Proof

Suppose a row relation has coefficients `lambda_(q,n)`.  Evaluate it on
the spectral columns (1.2).  For fixed `(i,j)`, equation (1.4) gives a
polynomial in `(u,v)` whose degree in each variable is at most `T-1<B`.
It vanishes on the full grid

```text
{0,...,B-1}^2.                                    (2.3)
```

The tensor Vandermonde matrix of this grid is invertible, so every
coefficient of `u^p v^r` vanishes.  After removing the nonzero scalar
`a^r/(p!r!)`, this says

```text
sum_(ell>=0, p+r+ell<T)
 binom(d,ell) lambda_(p+r+ell,e+p-r)=0            (2.4)
```

for every rectangle pair `(i,j)`.

Proceed downwards in `Q=T-1,T-2,...,0`.  Assume all coefficients with radial
index greater than `Q` have already vanished.  In (2.4) choose `p+r=Q`.
Every term with `ell>0` has radial index greater than `Q` and is zero by the
induction hypothesis, while the `ell=0` term has coefficient one.  Hence

```text
lambda_(Q,e+p-r)=0.                               (2.5)
```

As `e` ranges over every integer in `[-L,L]` and `p-r` ranges over
`-Q,-Q+2,...,Q`, the intervals overlap and cover every integer in

```text
[-L-Q,L+Q].                                       (2.6)
```

Thus every order-`Q` row coefficient vanishes.  Descending induction proves
that the original relation was zero.

## 3. Sharpness

At `T=B+1`, the four lower/upper annihilator recurrences of Theorem 3.1 in
note 56 appear.  Therefore Theorem 2.1 is sharp:

```text
no row relations for q<B,
first four chains begin at q=B.                   (3.1)
```

This proves the `r=0` case of `CENTRAL-INTERVAL-STRICTNESS` from note 84 in
all degrees and characteristic zero.

## 4. Induction template for later blocks

The proof used two ingredients:

1. grid unisolvence for frequency degrees below `B`;
2. downward elimination in the residual radial degree.

For block `r>=1`, divide the row module by the already constructed powers of
the frequency annihilator and by the lower/upper Veronese tail classes.  If
the residual block again has a spectral representative of degree `<B` on
the grid, the identical argument excludes every interior relation.  The
remaining task is therefore to construct that quotient representative
without introducing boundary denominators.  This is the blockwise form of
`ITERATED-MAHLER-CONE-TRANSFER`, now with the base block proved.
