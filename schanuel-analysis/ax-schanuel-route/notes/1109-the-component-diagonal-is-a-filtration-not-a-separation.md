# The component diagonal is a filtration, not a separation

Status: the actual level-`m` row matrix has a natural filtration which
makes the parallel half components homogeneous.  If

\[
 \omega(q,d)=d-q+m,
 \qquad
 \kappa(u,a,r,v)=a+v-u,
\]

then every nonzero matrix entry satisfies `kappa<=omega`, and the component
indexed by `b` has the page-independent degree `1+2b-B`.  This gives a
genuine block-triangular organization of the actual row image.  It does
not separate the half component from the old image: the old deficit-zero
rows already span a unit source column in every half degree.  A minimal
actual counterexample at `s=2,m=1` also shows that the original physical
row labels are not a strict generating set for this filtration.  Thus PCL
reduces to a same-grade matrix problem, not to a support inequality between
parallel diagonals.

## 1. Actual coefficient support

For a chart type `c=(a,r,v)`, its source series is

\[
 g_c=t^rw^{a+r}(2+x)^r(1+x)^{-a}(e^y-1)^v,
 \qquad x=tw,\quad y=tw^2.                     \tag{1}
\]

At Newton/Stirling level `m`, the actual row entry at `(q,d)` and source
column `(u,c)` is

\[
 M_m[(q,d),(u,c)]
 =\sum_{0\le h\le m}s_{u,h}
 [t^{q-u-h}w^d]g_c,                            \tag{2}
\]

where

\[
 s_{u,h}=[t^h]\left({e^t-1\over t}\right)^u.  \tag{3}
\]

In a nonzero summand, let `ell>=v` be the exponent selected from
`(e^y-1)^v`.  Powers of `x` add equally to the radial and deficit degrees,
so direct subtraction gives

\[
 d-q=a+\ell-u-h.                               \tag{4}
\]

Since `ell>=v` and `h<=m`, (4) proves

\[
 \boxed{M_m[(q,d),(u,a,r,v)]\ne0
 \Longrightarrow
 a+v-u\le d-q+m.}                              \tag{5}
\]

This is a statement about every entry of the actual matrix (2), not about
deleting labels.  Ordering row blocks by

\[
 \omega=d-q+m
\]

and source-column blocks by

\[
 \kappa=a+v-u
\]

makes `M_m` block triangular.

The associated diagonal `omega=kappa` comes from `ell=v` and `h=m`
(or `h=0` when `u=0`).  Its remaining `x` dependence is the causal
Toeplitz series

\[
 (2+x)^r(1+x)^{-a},                            \tag{6}
\]

with nonzero constant `2^r`.  Thus the diagonal blocks are themselves
triangularly invertible in the untruncated `x` direction.

## 2. The half components are homogeneous

Note 1091 gives the constant diagonal of component `b` as

\[
 d-q=n+1+2b-J.                                 \tag{7}
\]

At level `m=s-n`, its filtered degree is therefore

\[
\begin{aligned}
 \omega_b
 &=n+1+2b-J+m\\
 &=s+1+2b-J\\
 &=\boxed{1+2b-B}.                              \tag{8}
\end{aligned}
\]

In particular the degree is independent of the page `n`.  Multiplication
by `x` preserves it, while multiplication by `y` raises it by one.  The
quadratic paths of Note 1091, whose edges are powers of `x`, remain in one
associated-graded block exactly as their parallel support suggests.

This is the useful part of the diagonal observation: any filtered Schur
elimination can be organized grade by grade, and a PCL proof may be reduced
to the induced map in degree (8).

## 3. Every half grade is already occupied by old rows

Let `c_0=(0,0,0)`.  At deficit zero, (1) implies that no other chart type
can contribute and that

\[
 M_m[(q,0),(u,c_0)]=s_{u,q-u}.                 \tag{9}
\]

For `0<=q,u<B`, this is lower triangular in `(q,u)` with diagonal

\[
 s_{u,0}=1.                                    \tag{10}
\]

Consequently the actual old lower rows `(q,0)`, `0<=q<B`, span every
source-coordinate unit

\[
 e_{(u,c_0)},\qquad0\le u<B.                  \tag{11}
\]

For every admissible half index `b`, put

\[
 u_b=B-1-2b.
\]

Then `0<=u_b<B` and

\[
 \kappa(u_b,c_0)=-u_b=1+2b-B=\omega_b.         \tag{12}
\]

Equations (11)--(12) prove:

> **Same-grade old-unit lemma.**  The associated grade of every half
> component already contains a nonzero vector of the actual old-row image.

Therefore no argument based only on `d-q`, or on the corrected scalar
weight (5), can prove that the component misses the old image.  The desired
half class must be distinguished inside the degree-`omega_b` type block.

This does not show that the half class is killed.  The old unit in (12)
has chart type `c_0`; the half vector has a structured combination of
types.  It shows that PCL is a same-grade linear independence statement,
not an empty-grade statement.

## 4. Physical row labels do not generate the filtration strictly

For a filtered source space

\[
 F_kV=\operatorname {span}\{e_{(u,c)}:\kappa(u,c)\le k\},
\]

let `O_m` be the actual old-row image.  The tempting strictness assertion
is

\[
 O_m\cap F_kV
 =\operatorname {span}\{M_m(q,d): (q,d)\text{ old},\
 d-q+m\le k\}.                                 \tag{13}
\]

It is false.  Take `s=2,m=1`, so `B=11,J=13`, and the `n=1,b=0`
half degree is

\[
 k=1-B=-10.                                    \tag{14}
\]

No physical old row of nonzero rank has `d-q+1<=-10`.  Nevertheless the
deficit-zero rows `q=1,...,10` form the triangular system

\[
 M_1(q,0)=e_{(q,c_0)}+{q-1\over2}e_{(q-1,c_0)}.               \tag{15}
\]

Back substitution gives

\[
 e_{(10,c_0)}\in O_1\cap F_{-10}V,             \tag{16}
\]

and this intersection has dimension one.  The right side of (13) has
dimension zero.  Hence the strictness gap is already one on the second
page.

This is an actual row-image cancellation, not a synthetic label example.
It explains why ordinary RREF can appear to cross the parallel diagonals:
higher physical row labels cancel their higher-grade tails and leave the
lower-grade unit (16).

## 5. What the filtration does reduce

Choose an adapted basis of the *subspace* filtration

\[
 O_m\cap F_kV.
\]

With that basis, quotienting by `O_m` is filtered and its associated graded
is well defined.  For the component `b`, PCL is reduced to

\[
 \boxed{
 [H_{n,b}]\ne0\quad\text{in}quad
 \operatorname {gr}_{\omega_b}V/
 \operatorname {gr}_{\omega_b}O_m,}            \tag{17}
\]

after also quotienting the triangular block in the same grade/order.

Formula (17) is smaller than the full Schur problem because all different
`omega` blocks have been separated.  It is not solved by the filtration:
the denominator in (17) contains at least the old unit (12), and generally
contains further vectors obtained by cancellations like (15).

The next noncircular target is therefore a matrix description of
`gr_(omega_b) O_m` by chart type.  If the quotient of the half vectors by
that same-grade matrix is the reciprocal-factorial Ferrers kernel of Note
1106, strict sign regularity finishes PCL.  Merely citing the parallel
diagonals omits this same-grade calculation.

## 6. Verification

Run

```text
python tools/check-component-diagonal-filtration.py --max-s 3
```

The checker verifies (5) entry by entry in the actual finite matrices,
checks the deficit-zero triangular block (9)--(11), confirms the old unit
in every half grade (12), and computes the strictness gap (13)--(16).
