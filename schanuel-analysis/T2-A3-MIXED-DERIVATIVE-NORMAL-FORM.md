# A=3 mixed-derivative normal form for the endpoint minor

This note isolates the exact symbolic structure behind the fixed six-row
minor in `T2-A3-ENDPOINT-COMPATIBILITY.md`.  It replaces the informal
statement "polynomial times an exponential kernel" by an explicit
entrywise unit-triangular normal form.  It does **not** prove the global
determinant theorem or a global row-column equivalence.

Put

```text
 ell = log Q,                 K(j,m) = exp(ell*j*m),
 P_(s,e)(j,m) = m^s j^e.
```

For a bulk source `U^a t^h`, an output coefficient `U^k t^r`, and

```text
 s = k-a,    d = r-h,    e = s-d = (k-r)-(a-h),
```

the scalar multiplying `K(j,m)` is exactly

```text
 (-1)^e P_(s,e)(j,m)/(d! e!),                       (1)
```

when `s,d,e>=0`, and is zero otherwise.  Thus the natural local indices are
not `(k,r)` and `(a,h)`, but

```text
 row    (k, k-r),          column    (a, a-h).       (2)
```

The support condition is the two-dimensional incidence condition that both
coordinate differences in (2), together with their difference, are
nonnegative.

## 1. Exact conversion to mixed exponential derivatives

Define the normalized mixed derivative

```text
 D_(s,e) = ell^(-s-e) K^(-1) partial_j^s partial_m^e K.
```

Leibniz's rule gives

```text
 D_(s,e)
   = sum_(i=0)^min(s,e)
       binom(e,i) (s)_i ell^(-i) P_(s-i,e-i),        (3)
```

where `(s)_i=s(s-1)...(s-i+1)`.  Binomial inversion on each diagonal
`s-e=constant` gives the inverse formula

```text
 P_(s,e)
   = sum_(i=0)^min(s,e)
       (-1)^i binom(e,i) (s)_i ell^(-i) D_(s-i,e-i). (4)
```

Equations (3)--(4) are unit triangular.  In the A=3 complex only `s<=3`, so
the entrywise conversion has fixed depth, independently of `B`.  Therefore
every bulk entry in the determinant is exactly a fixed triangular linear
combination of mixed derivatives of `exp(ell*j*m)`, not merely an entry with
the same leading monomial.

There is a coherence caveat.  The coefficients in (3)--(4) depend on the
pairwise differences `(s,e)` of a row and a column.  The formulas alone do
not show that the conversion is induced by independent triangular changes
of the global row and column bases.  Establishing such an incidence-algebra
factorization is an additional lemma; without it, entrywise normal form does
not preserve the determinant.

The corresponding incidence-algebra symbol is nevertheless especially
simple.  If

```text
 P(X,Y)=sum_(s,e>=0) P_(s,e) X^s Y^e/(s!e!),
 D(X,Y)=sum_(s,e>=0) D_(s,e) X^s Y^e/(s!e!),
```

then (3) is equivalent to

```text
 D(X,Y)=exp(XY/ell) P(X,Y).                          (4a)
```

Thus on the complete two-dimensional difference lattice the conversion is
diagonal convolution by `1/(i!ell^i)`.  The remaining coherence issue is
precise: the determinant uses the divided coefficient
`P_(s,e)/((s-e)!e!)`, not `P_(s,e)/(s!e!)`, and its row set has the six-point
Ferrers deletion.  One must show that convolution (4a) survives these
normalizations and restrictions as determinant-preserving row/column
operations, or absorb it directly into an LGV network.

### Riordan and Mobius factorization of the normalization

The factorial mismatch can be treated more explicitly on the bulk support
`d=s-e>=0`.  Write

```text
 A_(d,e)=P_(d+e,e)/(d!e!),
 B_(d,e)=D_(d+e,e)/(d!e!),       z=ell^(-1).
```

For fixed `d`, (3) becomes

```text
 B_(d,e)=sum_(i=0)^e binom(d+e,i) z^i A_(d,e-i).     (4d)
```

On ordinary generating functions this is the unit Riordan operator

```text
 (R_d f)(x)=(1-zx)^(-d-1) f(x/(1-zx)).               (4e)
```

Its inverse is obtained by replacing `z` with `-z`.  Thus every finite
initial `e`-segment has determinant one.

The dependence on `d=r-h` also separates.  Let

```text
 (M f)(x)=(1-zx)^(-1)f(x),
 (S f)(x)=f(x/(1-zx)),       R_0=MS,
 (C_h f)(x)=(1+zx)^(-h)f(x).
```

Then direct substitution gives

```text
 R_(r-h)=M^r R_0 C_h.                                (4f)
```

The remaining core `R_0` has an independent row-column Mobius
factorization on the ambient integer lattice.  With

```text
 q=k-r,       b=a-h,       e=q-b,
```

generalized Vandermonde convolution gives

```text
 (R_0 A)_(q-b)
  = sum_(u,v>=0) binom(q,u)binom(-b,v) z^(u+v)
      A_((q-u)-(b+v)).                                (4g)
```

Indeed the terms with `u+v=i` sum to `binom(q-b,i)`.  Formula (4g) is an
independent row lowering `q -> q-u` and column raising `b -> b+v`.

On the actual jet rectangle these moves are

```text
 k -> k-u,                 a -> a+v.                 (4h)
```

The apparent two-boundary description can be sharpened by combining (4f)
and (4g) before restriction.  Since `d+e=k-a`, generalized Vandermonde gives
the direct identity

```text
 binom(k-a,i)
   =sum_(u+v=i) binom(k,u)binom(-a,v).                (4i)
```

Now `binom(k,u)=0` for `u>k`, so the apparent `k<0` commutator cancels
identically.  Only the virtual columns `a+v>1` remain.  For `a=0` they also
vanish because `binom(0,v)=0` for `v>0`.  For `a=1`, the exact difference
between the ambient transform and the transform restricted to `a<=1` is

```text
 Delta_(d,e;k)
   =-sum_(i=1)^e binom(k-1,i-1) z^i A_(d,e-i),       (4j)
```

using `binom(k-1,i)-binom(k,i)=-binom(k-1,i-1)`.
This is the minimal boundary commutator.  It is independent of `B`, is
strictly lower triangular in `e`, and is supported only on

```text
 a=1,       d=r-h>=0,       e>=1.                    (4k)
```

The six deleted rows at color zero create no additional leakage: their
complement is downward closed under `k -> k-u`.

The commutator (4j) is **not** the endpoint defect (5)--(8).  The endpoint
source has `h=3` and nonzero rows `r=0,1,2,3`; its first three rows have
`d=r-h<0`, disjoint from (4k).  Even on the common row `r=h=3`, putting
`a=1`, `s=e=k-1` in (4j) gives a polynomial of degree at most `s-1` in
`mj`, with positive powers of `z=ell^(-1)`, whereas the endpoint entry is

```text
 c_(s,3) (mj)^s/s!,       c_(s,3)=4,2,2              (4l)
```

for `s=1,2,3`.  Hence equality fails coefficient by coefficient.  The
Riordan-Mobius coherence defect and the finite-translation endpoint defect
are two distinct fixed local boundary operators.  The latter belongs to the
upper `t`-jet boundary `h=3`, not to the multiplier boundary `a=1`.

This also explains the Ferrers deletion.  At color zero the six deleted rows

```text
 (k,r)=(2,0),(3,0),(3,1),(4,0),(4,1),(4,2)
```

are precisely `k-r>=2`, an upper boundary in the second coordinate of (2).

## 2. The endpoint defect stays in an extended derivative flag

Here `L` is truncated multiplication by `t`, not differentiation.  For the
only endpoint source jet `h=3`, direct expansion of
`Tau_j^(-1)L^sTau_j-(L-j)^s` shows that the coefficient of output `t^r` is

```text
 c_(s,r) j^(3+s-r),                                  (5)
```

where `0<=r<=3`, `0<=s<=3`.  The coefficient rows `(c_(s,0),...,c_(s,3))`
are

```text
 s=0:   ( 0, 0,  0, 0),
 s=1:   (-1, 4, -6, 4),
 s=2:   (-2, 7, -8, 2),
 s=3:   (-1, 3, -3, 2).                              (6)
```

Equivalently,

```text
 c_(s,r) =
   sum_(q=0)^(3-s) binom(3,q)binom(q+s,r)(-1)^(q+s-r)
   - 1_(r=3)(-1)^s.                                  (7)
```

After multiplication by `m^s/s!`, (5) is again a constant multiple of
`P_(s,e)`, now with

```text
 e=3+s-r,       1<=e<=6                              (8)
```

for a nonzero defect.  Thus endpoint columns introduce no new analytic
kernel, although they enlarge the bulk range `0<=e<=s`; they are an outer
boundary layer of the same mixed-derivative flag.  Formulas (3)--(4) apply
unchanged, with the sum ending at `min(s,e)`.

### Minimal signed boundary state

Remove the alternating output sign in (6), take absolute values, and order
the nonzero shifts as `s=3,2,1`.  The fixed endpoint table becomes

```text
 H = [ 1 3 3 2
       2 7 8 2
       1 4 6 4 ].                                    (8a)
```

Its first three columns form the strictly totally positive matrix

```text
 H_0 = [ 1 3 3
         2 7 8
         1 4 6 ],          det H_0=1.                (8b)
```

However, `H` is not totally nonnegative: the minor on its first two rows and
columns `0,3` equals `-2`.  Exact checking of all `3!4!` row and column
orders finds no order in which every minor is nonnegative.  Hence no
unsigned planar LGV network can have the endpoint table as its path matrix.

There is a minimal signed extension.  The fourth column has coordinates

```text
 H_0^(-1) H[:,3] = (20,-10,4)^T.                    (8c)
```

Thus a TP three-state boundary core plus one negative transition of weight
`-10` represents the complete endpoint table.  At least one signed state is
necessary by the negative `2x2` minor, and one is sufficient algebraically
by (8c).  This statement concerns the fixed local endpoint map; turning it
into a global row operation coherent with all bulk columns remains part of
the determinant problem.

## 3. Why scalar extended total positivity is still insufficient

Formula (4) is not yet a reduction to a standard one-variable confluent
minor.  The derivative orders are differences of row and column indices:

```text
 (s,e) = (k-a, (k-r)-(a-h)).                         (7)
```

In a standard confluent minor of a scalar kernel, the `j` derivative order
is attached only to the row jet and the `m` derivative order only to the
column jet.  In (7), each order depends on both.  Therefore extended total
positivity of `exp(xy)` cannot be invoked after (3)--(4) alone.

There is, however, an exact higher-dimensional lift.  Let `H` be the
anchored antiderivative

```text
 partial_j partial_m^4 H(j,m) = K(j,m),
 H(j,m) = sum_(n>=0)
   ell^n j^(n+1)m^(n+4) / ((n+1)(n+4)!).             (8)
```

Reverse the two local source indices by assigning

```text
 row jet       alpha=(k, k-r+3),
 column jet    beta =(1-a, h-a+1).                   (9)
```

All entries of (9) are nonnegative.  Moreover

```text
 partial_j^(alpha_1+beta_1)
 partial_m^(alpha_2+beta_2) H
   = partial_j^(k-a) partial_m^((k-r)-(a-h)) K.       (10)
```

Equivalently, with the two-dimensional translation kernel

```text
 G(x_1,x_2;y_1,y_2)=H(x_1+y_1,x_2+y_2),             (11)
```

the right side of (10) is a standard mixed jet of `G`, evaluated at
`x=(j,0)`, `y=(0,m)`.  This converts the row-column difference in (7) into a
sum of nonnegative row and column multiindices.

The coefficients of `H`, and hence of `G`, are positive.  This makes a
flag-Schur/Lindstrom-Gessel-Viennot proof plausible: (8) supplies a positive
moment expansion and the six deleted rows give a Ferrers boundary.  What is
still missing is a theorem or an explicit path model showing that the
particular multijet minor, including the endpoint boundary layer in
(5)--(8), is a single nonzero positive flag minor.  Positivity of the Taylor
coefficients by itself does not imply total positivity of this multivariate
jet matrix.

## 4. Sharpened remaining target

The global determinant problem can now be stated without heuristic kernel
language.  One must take one of two routes:

1. prove that (4) has a coherent global incidence-algebra factorization into
   independent row and column triangular operators, then realize the result
   as the multijets (9)--(11); or
2. bypass global basis conversion and construct an LGV/flag-Schur expansion
   directly from the monomials (1), with the endpoint outer layer (5)--(8).

Either route must exhibit one provably nonzero flag shape for the six-row
Ferrers minor.

This is strictly sharper than seeking an unspecified equivalence to a
confluent `exp(xy)` minor.  It also identifies the exact obstruction to a
direct use of Burbea's theorem: the required positivity is multivariate and
includes an outer boundary layer.
