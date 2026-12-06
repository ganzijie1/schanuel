# The first endpoint jump has a uniform transpose--Smith proof

Status: an all-`L` proof that the four rows at the first boundary jump have
rank four modulo all earlier rows.  This replaces the finite `L<=5`
evidence in Notes 1044 and 1046 for the first jump.  It does **not** yet
iterate through the later endpoint bands.

## 1. The positive fan is a fixed eight-generator module

Put

```text
B=2L+1,       q*=B+1,       t=xy,       w=1/y,
T=exp(t)-1.
```

For a Newton column write `e=L-a` and retain the columns of upper source
depth

```text
D_+=L-e+r+2v=a+r+2v <= 3.                         (1.1)
```

The restrictions `0<=r<=a` and `v>=0` leave exactly eight triples

```text
(a,r,v)= (0,0,0), (0,0,1), (1,0,0), (1,0,1),
          (1,1,0), (2,0,0), (2,1,0), (3,0,0).    (1.2)
```

For every triple in (1.2), the conditions `r+u+v<=B` and `u<=B-1`
give the same range

```text
0<=u<=B-1.                                        (1.3)
```

All these columns belong to the total-degree staircase: Note 1039 already
shows that every column of valuation at most `B` is retained.  Thus this is
an honest `8B`-column submodule of the chosen central minor, not an enlarged
auxiliary source space.

Divide the source series by the common factor

```text
y^L(1+x)^L=w^(-L)(1+tw)^L.                        (1.4)
```

Apart from the harmless shift `w^(-L)`, the eight normalized generators are

```text
g_(a,r,v)(t,w)
 =t^r w^(a+r)(2+tw)^r(1+tw)^(-a)(exp(tw^2)-1)^v. (1.5)
```

The actual columns are `T^u g_(a,r,v)`.  Formula (1.5) is the desired
transpose description: row deficit is the `w`-degree and radial degree is
the `t`-degree.

## 2. One fixed `8 x 8` matrix controls every `L`

Let `G(t)` be the matrix whose `(d,j)` entry is `[w^d]g_j`, for
`0<=d<=7` and the eight generators in the order (1.2).  Direct expansion
gives

```text
det G(t)=t^12(3t-1)^2/36.                          (2.1)
```

Its Smith factors over the local DVR `Q[[t]]` have valuations

```text
0,0,0,0,2,2,3,5.                                  (2.2)
```

The change `T=exp(t)-1` is an isomorphism of DVRs, so (2.1)--(2.2) are
unchanged with `T` as uniformizer.  It follows that, on polynomials of
degree `<B`, the first eight deficit rows through degree `<B` have rank

```text
sum_i (B-s_i)=8B-12,                               (2.3)
```

and their kernel has dimension `12`.  More strongly, because the largest
Smith exponent is `5`, every vector in that kernel is divisible by
`T^(B-5)`.  Division by this power identifies it canonically with the
single five-jet kernel

```text
K_5=ker(G: (Q[T]/T^5)^8 -> (Q[T]/T^5)^8).         (2.4)
```

This is why the apparent growing endpoint problem is actually fixed size.

There is no hidden condition in deficits `d>=8`.  If `h_d` denotes the row
of the eight coefficients `[w^d]g_j`, then for every `d>=8`

```text
h_d G^(-1)=(0,0,0,c_3(t),...,c_7(t)),
c_i(t) in Q[[t]].                                  (2.5)
```

The three initial zeroes follow from the exact identities

```text
1  = g_(0,0,0),
w  = g_(1,0,0)+g_(1,1,0)-t g_(2,0,0)-t g_(2,1,0),
w^2= g_(2,0,0)+g_(2,1,0).                         (2.6)
```

For integrality, the nonexponential coefficients of `h_d` have valuation
at least `d-3`, and the exponential coefficients at least
`ceil((d-1)/2)`.  Every entry of `G^(-1)` has pole order at most `5` by
(2.2), so (2.5) is integral for `d>=10`; the two cases `d=8,9` follow by
direct expansion.  Hence all higher old rows are consequences of the
first eight, including at the truncated boundary.

## 3. The boundary symbol has a constant nonzero minor

At degree `q=B`, the central band omits positive deficits `0,1` and retains
`d>=2`.  On `K_5`, the six rows

```text
[T^B w^d],       d=2,...,7                         (3.1)
```

have rank `6`.  By (2.5), all `d>=8` rows are already in their span.
Thus the restriction of **all** old rows to the positive fan has rank

```text
(8B-12)+6=8B-6.                                   (3.2)
```

Multiplication back by `(1+tw)^L` is triangular.  Earlier coefficients
vanish, so it does not alter (3.1).  At degree `B+1`, modulo old rows, the
two new positive endpoint functionals become

```text
E_2=[T^(B+1)w^2] + L[T^B w^1],
E_3=[T^(B+1)w^3].                                 (3.3)
```

The second summand in `E_2` is precisely the one omitted old boundary
coefficient; the apparent corrections in `E_3` are old rows.  Changing
between `t` and `T` only adds old degree-`B` rows and hence does not change
the quotient.

Now use (2.4) and shift by `T^(B-5)`.  Equations (3.1)--(3.3) reduce for
every `B>=5` to one rational `8 x 12` map on `K_5`.  In the exact nullspace
basis used by the checker, its first eight columns have determinant

```text
-13/2640.                                          (3.4)
```

Importantly, (3.4) is independent of the symbolic coefficient `L` in
(3.3), not merely nonzero for generic `L`.  Therefore the six old boundary
rows together with `E_2,E_3` have rank `8`, and

```text
rank(E_2,E_3 modulo all old rows)=2                (3.5)
```

for every `L>=2` at the level of the positive fan.

## 4. Reflection gives all four endpoints

For an upper-depth-at-most-three column, `e>=L-3`.  At `q*=2L+2` every
exponent in that column satisfies

```text
n >= e-q*+r >= -L-5.                              (4.1)
```

If `L>=4`, (4.1) is strictly greater than the two negative endpoints
`-3L,-3L+1`.  Thus the positive fan vanishes columnwise on the reflected
endpoint pair.  Reflection supplies a lower fan with the reverse property.
The two rank-two blocks are therefore block diagonal, proving

```text
rank(E_L | ker A_<)=4                              (4.2)
```

for all `L>=4`.  The exceptional overlap degrees `L=2,3` are checked
exactly over the integers: the old/augmented ranks are respectively
`56/60` and `108/112`.  Consequently (4.2) holds for every `L>=2`.

This is the first genuine all-degree coupled-page theorem in the present
filtration.  It proves the first jump, but the later bands have width
`4,8,12,...`; their analogue requires a growing boundary symbol rather than
reusing the fixed matrix `G` unchanged.

## 5. Verification

Run

```text
python tools/check-first-endpoint-transpose-smith.py
```

The checker derives (2.1), computes the Smith factors (2.2), verifies the
high-deficit recurrence and its valuations, constructs `K_5`, proves the
rank `6 -> 8` boundary jump and the exact minor (3.4), audits the eight fan
families through `L=8`, and verifies `L=2,3` by exact integer ranks.
