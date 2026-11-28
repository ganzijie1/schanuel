# Short-window 2D Prony and observability audit

Date: 2026-11-28

## 0. Verdict

The inequality

\[
(M+1)K>(A+1)(B+1)                              \tag{0.1}
\]

does produce relations after **fixed numerical evaluation**: the packet is
an orbit of two commuting operators on the `(A+1)(B+1)`-dimensional source
state of `P`.

It does not produce integer, coefficientwise relations among the curve
quotient polynomials.  Before evaluation, the exact two-dimensional feature
space has dimension

\[
D=(B+1)\binom{A+2}{2}.                            \tag{0.2}
\]

At the active scale,

\[
R=(A+1)(B+1)=N^{1.7+o(1)},\quad
S=(M+1)K=N^{1.95+o(1)},\quad
D=N^{2.9+o(1)}.                                   \tag{0.3}
\]

Thus `R<S<D`.  The numerical orbit is oversampled, but the coefficientwise
polynomial packet is not.  Exact small examples have fixed-evaluation rank
`R` and simultaneously full coefficientwise rank `S`.  Hence `S>R` alone
cannot yield an integral staircase, border-basis relation, or adjacent
primitive upper bound.

Relations over the function field of the curve do exist.  Their coefficients
depend on the curve coordinate, and generic minor/Cramer bounds cost degree
`O(AR)`, whose exponent is `2.9>u`.  A low-height approximant-basis theorem
would have to beat this generic bound by exploiting special common-source
structure; none is proved here.

```text
FIXED_EVALUATION_2D_STATE_DIMENSION:                (A+1)(B+1)
FULL_COEFFICIENT_FEATURE_DIMENSION:                 (B+1)binom(A+2,2)
MK_GREATER_THAN_SOURCE_STATE_RANK:                  YES
MK_GREATER_THAN_COEFFICIENT_FEATURE_RANK:           NO
INTEGER_SCALAR_RELATIONS_FORCED_BY_MK_GREATER_R:    FALSE
FUNCTION_FIELD_BORDER_RELATIONS:                    YES
LOW_HEIGHT_INTEGRAL_BORDER_BASIS:                   OPEN
INTRINSIC_ADJACENT_PRIMITIVE_UPPER_BOUND:           OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. Exact 2D feature factorization

For

\[
P=\sum_{i=0}^A\sum_{j=0}^B p_{ij}Z^iW^j,
\qquad D=\partial_Z+W\partial_W,
\]

the corrected packet is

\[
q_{m,k}=(D^kP)(mU+V,3\,2^m).
\]

Expanding gives

\[
q_{m,k}=\sum_{i,j,s}p_{ij}3^j2^{mj}
 \binom{k}{s}j^{k-s}(i)_s(mU+V)^{i-s}.            \tag{1.1}
\]

After expanding `(mU+V)^(i-s)`, every coefficient sequence belongs to the
span of

\[
f_{j,r,s}(m,k)
=3^j2^{mj}m^r\binom{k}{s}j^{k-s},
\quad 0\le j\le B,\quad r+s\le A.                \tag{1.2}
\]

There are exactly `D` displayed modes.  Reduction modulo a fixed `G` is
linear in the polynomial coefficients, so it cannot introduce modes outside
this space.

Let `F` be the rectangular feature matrix with rows `(m,k)` and columns
`(j,r,s)`.  It is a block confluent Khatri--Rao matrix: each column is the
Kronecker product of

\[
(2^{mj}m^r)_m
\quad\hbox{and}\quad
(\binom{k}{s}j^{k-s})_k.                          \tag{1.3}
\]

Its Gram matrix has the exact separated moment form

\[
(F^tF)_{(j,r,s),(j',r',s')}
=3^{j+j'}
 \left(\sum_m2^{m(j+j')}m^{r+r'}\right)
 \left(\sum_k\binom{k}{s}\binom{k}{s'}
             j^{k-s}{j'}^{k-s'}\right).          \tag{1.4}
\]

The first factor is Hankel in `r,r'`; the second is a confluent discrete
Christoffel kernel.  This is the precise Toeplitz--Hankel/Prony structure.

## 2. Three different relation levels

### 2.1 Fixed evaluation state

Fix `(u,v)`.  On the coefficient space of `P`, define

\[
T_k=D,
\qquad T_mP(Z,W)=P(Z+u,2W).                       \tag{2.1}
\]

These operators commute and preserve the `R`-dimensional bidegree box.
Therefore the numerical array `q_(m,k)(u,v)` has state dimension at most
`R`; whenever `S>R`, numerical relations exist.

Their coefficients depend on `u`.  At the hypothetical point, `u=log 2` is
not an integer parameter, so these are not source-lattice relations usable
in a primitive Smith or Pluecker bound.

### 2.2 Curve-function-field state

Before evaluation, replace `u` by `U` in (2.1).  The same commuting state
description has rank `R` over `Frac(Z[U,V]/(G))`.  Thus `S>R` gives
function-field border relations.

Clearing them by generic minors is expensive.  The shift matrices have
entries of degree at most `A` in the curve coordinate.  An `R` by `R`
minor can therefore have degree `O(AR)`.  With the active parameters,

\[
AR=N^{2t_0+t_1+o(1)}=N^{2.9+o(1)},               \tag{2.2}
\]

which is above `u=1.3`.  Standard Cramer, generic approximant-basis, and
unstructured Smith estimates therefore do not give a usable integral
relation basis.

### 2.3 Full coefficientwise polynomial state

A scalar relation with integer coefficients, valid before evaluation, must
annihilate every mode (1.2).  It lies in the left kernel of `F`, not merely
in the kernel of the `R`-dimensional evaluated contraction.  Dimension
count forces such a relation only after `S>D`, not after `S>R`.

The active box has `S<D`.  Therefore the two-dimensional area surplus over
`R` is consumed by the extra `(r,s)` coefficient modes created when the
translation and the jet expansion are required to hold coefficientwise.

## 3. Exact rank audit

The checker obtains:

| `(A,B,M,K)` | points `S` | `R` | `D` | fixed evaluation rank | curve-universal rank | feature rank |
|---|---:|---:|---:|---:|---:|---:|
| `(1,1,1,3)` | 6 | 4 | 6 | 4 | 6 | 6 |
| `(2,1,1,3)` | 6 | 6 | 12 | 6 | 6 | 6 |
| `(2,1,2,3)` | 9 | 6 | 12 | 6 | 9 | 9 |
| `(2,1,2,4)` | 12 | 6 | 12 | 6 | 12 | 12 |

Here "curve-universal" stacks every coefficient of every reduced packet
arising from every source monomial `Z^iW^j`, for the test curve
`V^2-U-1`.  The row `(2,1,2,3)` is the decisive counterexample to the naive
area argument:

\[
S=9>R=6,
\]

so there are three fixed-evaluation relations, while the coefficientwise
matrix has rank nine and hence no scalar relation at all.

## 4. Why the Christoffel Gram is insufficient

At a fixed point the evaluated observability matrix factors schematically as

\[
E(u,v)=C(u,v)F^t,                                  \tag{4.1}
\]

where `C(u,v)` contracts the `D` coefficient modes to the `R` source-state
directions.  The numerical relations created by `S>R` come from this
point-dependent contraction.

The moment factorization (1.4) can control singular values of `F`.  It does
not control the small singular directions of `C(u,v)`, and it does not turn
their real/function-field kernel into an integral saturated kernel.  On
exterior powers,

\[
\bigwedge^rE=(\bigwedge^rC)(\bigwedge^rF^t),       \tag{4.2}
\]

but the adjacent primitive quotient contains consecutive exterior degrees;
the `C` factors do not cancel without an additional semistability or
primitive-content theorem.  Thus a Christoffel estimate for `F^tF` alone is
not the missing intrinsic upper bound.

## 5. Finite intrinsic counterexample

The obstruction is also visible without dimension asymptotics.  Take

\[
P=16WZ^2-8WZ+10W+11Z^2-6Z,
\]

`G=V^2-U-1`, nodes `m=0,1`, and multipliers `{1,V}`.  Exact primitive data
are:

| jet count `K` | adjacent Smith index | log intrinsic covolume |
|---:|---:|---:|
| 2 | 1684 | 2.79401948 |
| 3 | 2 | -4.58460561 |
| 4 | 2 | -5.00554365 |

Thus a short partial Gram can have a large finite-place obstruction even in
the same-source curve quotient.  One additional jet removes it in this
example, which is evidence for two-dimensional saturation, but not a
uniform theorem.  Any proposed inequality must control both the
archimedean Christoffel factor and this adjacent Smith factor.

## 6. Remaining viable statement

The 2D route remains viable only in the following strengthened form:

> Construct a border/approximant basis over the curve coordinate ring for
> the commuting `(T_m,T_k)` state whose coefficient degree and height are
> controlled by the staircase boundary, rather than by `AR`, and prove that
> its saturation index and adjacent condition number are subcritical.

The desired gain cannot follow from `MK>R`, generic multivariate Prony, or
the Gram factorization alone.  A successful theorem must use the special
joint functional calculus

\[
T_k=j+N,
\qquad T_m=2^j\exp(UN)
\]

on each `W`-spectral block and show cancellation when the blocks are glued
integrally.  That block-gluing estimate is open.

## 7. Reproduction

Run

```text
python computations/check_t4_h3_short_window_2d_prony.py
```

The checker verifies the three rank levels exactly, reconstructs the
confluent feature ranks, and reproduces the finite primitive counterexample.
