# Angular-deficit factorization of the missing-edge Appell map

## 1. Rows measured from the upper angular boundary

For the missing-edge rectangle use columns

```text
K_(i,j,k,ell)=z^(i-j)(1+t)^(i+j)
               exp(ktz+ell t/z),               (1.1)
1<=i<=L, 0<=j<=L, 0<=k,ell<=2L.
```

At radial order `q`, write a row near the upper angular boundary as

```text
n=L+q-delta.                                    (1.2)
```

In the Appell formula of note 152, let `h` be the amplitude order and let
`b` be the power contributed by `exp(ell t/z)`.  Then

```text
delta=L-i+j+h+2b,
s=h+b,
a=q-s.                                         (1.3)
```

### THEOREM 1.1 -- DEFICIT-CONFLUENT ENTRY FORMULA

After multiplying row `(q,L+q-delta)` by `q!`, its entry in column
`(i,j,k,ell)` is

```text
sum_(h,b satisfying (1.3))
  binom(i+j,h) (q)_s k^(q-s) ell^b/b!,          (1.4)
```

where `(q)_s=q!/(q-s)!`, and a term is zero when `q<s`.

### Proof

Substitute (1.2) in formula (1.2) of note 152.  Its second spectral power
is

```text
b=(q-h-n+i-j)/2
  =(delta-L+i-j-h)/2.                           (1.5)
```

The first is `a=q-h-b=q-s`.  Multiplication by `q!` gives (1.4).  QED.

For fixed `delta`, the `q`-dependence is therefore a confluent exponential
Vandermonde system on the nodes `k=0,...,2L`, with derivative orders `s`.

## 2. The residual transform

After formally separating the confluent `k`-sequences, the remaining
aggregate at `(delta,s,k)` is

```text
A_(delta,s,k)
 =sum_(i,j,ell)
   binom(i+j,h) ell^b/b! C_(i,j,k,ell),         (2.1)
```

where

```text
h=2s-delta+L-i+j,
b=delta-L+i-j-s,                               (2.2)
```

and invalid `h,b` contribute zero.

### THEOREM 2.1 -- RESIDUAL GENERATING FUNCTION

For fixed `k`,

```text
sum_(delta,s) A_(delta,s,k) x^delta y^s
 =sum_(i,j,ell) C_(i,j,k,ell)
   x^(L-i+j)(1+xy)^(i+j) exp(ell x^2 y).        (2.3)
```

### Proof

For one column, sum over `h,b`.  Equations (1.3) give

```text
x^(L-i+j)
 sum_h binom(i+j,h)(xy)^h
 sum_b (ell x^2 y)^b/b!,                       (2.4)
```

which is the corresponding summand of (2.3).  QED.

## 3. Infinite-level injectivity

### THEOREM 3.1 -- TWO-STAGE FORMAL INDEPENDENCE

If every coefficient row of a missing-edge combination (1.1) vanishes,
then every source coefficient `C_(i,j,k,ell)` is zero.

### Proof

For each fixed `delta`, the sequences

```text
(q)_s k^(q-s),       k=0,...,2L,               (3.1)
```

with the finitely occurring derivative orders `s`, are linearly
independent as sequences in `q`.  This is the standard confluent
Vandermonde theorem, so every aggregate (2.1) vanishes.

It remains to prove independence of the functions in (2.3).  Put `u=xy`.
They become

```text
x^(L-i+j)(1+u)^(i+j) exp(ell x u).              (3.2)
```

For fixed nonzero formal `x`, exponentials with the distinct nodes
`ell=0,...,2L` are independent over polynomials in `u`.  Hence each
`ell`-block vanishes separately.  Inside one block the pair

```text
(L-i+j, i+j)                                   (3.3)
```

determines `(i,j)` uniquely.  The monomials in `x` and `(1+u)` with these
distinct pairs are independent.  Thus all coefficients vanish.  QED.

This proves that no genuine functional relation exists; the missing-edge
problem is solely whether the finite lower set `q<Q_L` already sees the
whole independent family.

## 4. Why separate deficit inversion is too expensive

For fixed `delta`, the occurring `s` form a consecutive interval.  A
standalone confluent inversion would require roughly

```text
(2L+1) * number_of_s(delta)                    (4.1)
```

successive `q` rows.  Exact combinatorial counts give maximal interval
sizes

```text
L:                 1  2  3  4  5
max number of s:   2  3  5  6  8,              (4.2)
```

so the separate requirements are `6,15,35,54,88`, whereas

```text
Q_L=5,14,27,44,64.                              (4.3)
```

Thus the tempting proof which inverts every angular deficit independently
cannot work even in the first degrees.  The actual full ranks in note 169
must use coupling between neighboring deficits through the residual
generating function (2.3).

### TARGET COUPLED DEFICIT LOWER-SET UNISOLVENCE

Prove that the coefficient functionals with `0<=q<Q_L`, taken jointly over
all angular deficits, are injective on the family (1.1).  Equivalently,
truncate the two-stage transform (1.4)--(2.3) by total radial order rather
than separately in `delta`, and prove that its standard monomials contain
the complete missing-edge rectangle.

This target is exactly `MISSING-EDGE RECTANGLE SATURATION` in a form built
only from confluent Vandermonde sequences and the elementary family (3.2).

## 5. Boundary

Theorems 1.1--3.1 are exact all-degree statements.  They do not prove that
the finite cutoff `Q_L` is sufficient.  They identify the required source
of the saving: a bivariate lower-set elimination across angular deficits,
not a stronger one-variable zero estimate.

### Later collision-symbol refinement

Note 199 passes to the normalized double cover, classifies every
missing-edge lowest-exponent collision fibre as a parity diagonal band,
and proves that its higher coefficients generate the full polynomial
symbol ring `Q[s,r]`.  Thus local fibre unisolvence is closed.  The coupled
lower-set target is reduced further to choosing these local polynomial
lower sets with pairwise disjoint translated output rows below `Q_L`.
