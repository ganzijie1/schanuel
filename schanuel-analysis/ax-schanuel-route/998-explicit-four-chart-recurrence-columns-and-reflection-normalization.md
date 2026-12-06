# Explicit lower/upper recurrence columns for the chart map

## 1. Row conventions

Let

```text
ell_(r,n)(F)=[w^r s^n]F
```

be the ordinary coefficient row, and let

```text
ell^[_](r,n)=r! ell_(r,n)                                  (1.1)
```

be the divided-power row.  Put `B=2L+1` and

```text
P_(B,a)(X)=product_(v=0)^(B-1)(X-av)
           =sum_(m=0)^B d_m(a)X^m.                         (1.2)
```

Also write

```text
bar d_m=[X^m] product_(v=0)^(B-1)(X-v),
d_m(a)=a^(B-m) bar d_m.                                    (1.3)
```

The factor with `v=0` makes `d_0=bar d_0=0`, but retaining `m=0`
keeps the formulas uniform.

## 2. Exact lower-chart row labels

Note 56 defines

```text
H_-(s,z)=s^L F(sz,s)=sum_(h>=0)s^h H_h(z).
```

Since

```text
s^L w^r s^n=s^(L+r+n)z^r,
```

the first two chart layers are exactly

```text
[z^r]H_0=ell_(r,-L-r),
[z^r]H_1=ell_(r,1-L-r).                                    (2.1)
```

Moreover

```text
[z^r](zH_0)=ell_(r-1,1-L-r),                               (2.2)
```

with a negative radial index interpreted as zero.  The two lower recurrence
columns at base order `q>=0` are therefore

```text
kappa^-_(0,q)
 =sum_(m=0)^B d_m(a) (q+m)!/q!
    ell_(q+m,-L-q-m),                                      (2.3)

kappa^-_(1,q)
 =sum_(m=0)^B d_m(a) (q+m)!/q!
   [ell_(q+m,1-L-q-m)
    -L ell_(q+m-1,1-L-q-m)].                               (2.4)
```

Equivalently, in the divided-power row basis,

```text
q! kappa^-_(0,q)
 =sum_m d_m(a) ell^[_](q+m,-L-q-m),                        (2.5)

q! kappa^-_(1,q)
 =sum_m d_m(a)
   [ell^[_](q+m,1-L-q-m)
    -L(q+m)ell^[_](q+m-1,1-L-q-m)].                        (2.6)
```

The factor `q+m` in (2.6) is forced by multiplication by `z` in divided
powers.  Omitting it is an actual factorial error.

## 3. Upper-chart reflection and its powers of `a`

Let `sigma` interchange the two centered coordinates:

```text
(i,j,U,V)<->(j,i,V,U),
(sigma F)(w,s)=F(w,a/s).                                   (3.1)
```

On coefficient rows,

```text
sigma^* ell_(r,n)=a^(-n)ell_(r,-n).                        (3.2)
```

The upper blowup can also be computed directly with `s'=a/s`:

```text
s'^L F(s'z,a/s')
 =sum_(h,r) s'^h z^r a^(L+r-h)ell_(r,L+r-h).                (3.3)
```

For `h=0`, multiplying the reflected lower coefficient by `d_m(a)` gives

```text
d_m(a)a^(L+q+m)=a^(B+L+q)bar d_m,                          (3.4)
```

a common nonzero scalar.  For `h=1` the common scalar is
`a^(B+L+q-1)`.  After primitive normalization, the two upper columns are

```text
kappa^+_(0,q)
 =sum_(m=0)^B bar d_m (q+m)!/q!
    ell_(q+m,L+q+m),                                       (3.5)

kappa^+_(1,q)
 =sum_(m=0)^B bar d_m (q+m)!/q!
   [ell_(q+m,L+q+m-1)
    -L ell_(q+m-1,L+q+m-1)].                               (3.6)
```

The divided-power version again replaces the second bracket by

```text
ell^[_](q+m,L+q+m-1)
 -L(q+m)ell^[_](q+m-1,L+q+m-1).                            (3.7)
```

Thus `H_1-LzH_0` reflects with the same minus sign.  There is no geometric
sign change from swapping the two centered coordinates.

## 4. Appell reversal versus chart reflection

Note 62 uses a second, optional identification of frequency packets,

```text
(Rf)(z)=exp(a(B-1)z)f(-z).
```

It satisfies `QR=(-1)^B RQ`.  Here `B=2L+1` is odd, so an upper recurrence
written in the **lower Appell root ordering** acquires one global minus
sign.  This sign multiplies the whole upper column and has no effect on its
relation or primitive line.

To remove ambiguity, use the following convention for the finite chart
map:

```text
columns are ordered by increasing q, and within q by
(lower 0, lower 1, upper 0, upper 1);                       (4.1)

upper frequency nodes use their natural swapped order U=0,...,B-1.      (4.2)
```

With (4.2), formulas (3.5)--(3.6) have the displayed signs.  If all four
columns are instead transported to the lower Appell ordering by `R`,
multiply both upper columns by `-1`.  A Cech differential convention may
also multiply the upper summand by `-1`; that is a separate orientation
choice and must not be confused with the Appell sign.

Notes 56, 62, 73--75 do not state a finite column order or Cech orientation,
so they determine the columns only up to these harmless whole-column signs.

## 5. Candidate finite chart inclusion

For a radial cutoff `T` in the second block, `B<T<=2B`, put

```text
r=T-B.
```

Let `Row_(<T)` be the free row-label lattice on all `(p,n)` with `p<T`.
The canonical candidate extracted from the chart identities is

```text
kappa_L(T):K^(4r) -> Row_(<T),                              (5.1)
```

whose columns, in order (4.1), are

```text
kappa^-_(0,q), kappa^-_(1,q),
kappa^+_(0,q), kappa^+_(1,q),       0<=q<r.                 (5.2)
```

Every label in (5.2) has radial order at most `q+B<T`.  This is the precise
finite inclusion matrix absent from notes 87 and 225.  It is a candidate
for the chart component of the chain map requested in note 997; vertex and
proper-checkerboard Sylvester terms still have to be added before it is a
complete `kappa_L` on complexes.

## 6. Verification and rank

The checker

```text
tools/check-four-chart-recurrence-columns.py
```

constructs the actual centered source matrix, evaluates (2.3)--(3.6), and
verifies over several finite fields and nonunit values of `a` that every
column annihilates every source column.  It also verifies:

```text
rank kappa_L(T)=4(T-B)                                      (6.1)
```

for `L=1,...,5` and all `B<T<=2B`, matching note 87 exactly.  Finally it
checks coefficientwise that the ordinary and divided-power formulas agree,
including the factor `L(q+m)` in (2.6) and (3.7).

The remaining assembly problem is no longer the four recurrence columns;
it is extending (5.1) by the vertex Koszul and checkerboard-resolution
components so that the resulting map commutes with the native shifted
differentials.
