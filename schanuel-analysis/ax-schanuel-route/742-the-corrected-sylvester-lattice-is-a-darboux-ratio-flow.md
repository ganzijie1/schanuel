# 742. The corrected Sylvester lattice is a Darboux ratio flow

Notes 739--741 restore the actual reciprocal kernel through degree four.  The
corrected gauge convention also turns the adjacent-minor recurrence into an
exact Darboux monotonicity criterion along each invariant leaf.  This note
derives that criterion; it is the structural target for arbitrary Ferrers
shapes.

## 1. Correct covariant identity

Let `F` be an ordered common prefix, and let `g=(i,j)`, `h=(k,l)` be two new
columns.  Write `A,B,C,D` for the normalized Euler Wronskians of

```text
F,  (F,g),  (F,h),  (F,g,h).
```

With

```text
delta=x partial_x-y partial_y,
rho_(u,v)=u x-v y,                                                (1.1)
```

the ordinary two-by-two Wronskian identity, after removal of the positive
exponential gauges, is

```text
A D = B delta(C)-C delta(B)
      +((k-i)x-(l-j)y) B C.                                      (1.2)
```

The minus sign before `(l-j)y` is forced by the actual kernel derivative in
Note 739.  `tools/check_corrected_covariant_sylvester.py` verifies (1.2)
against a directly computed target determinant, coefficient by coefficient,
for an independent eight-column example.

## 2. Restriction to an invariant leaf

Put

```text
c=xy.
```

Since `delta(c)=0`, in coordinates `(x,c)` one has

```text
delta=x partial_x |_c.                                           (2.1)
```

Assume `g,h` lie on the same diagonal, so

```text
k-i=s,  l-j=-s.                                                  (2.2)
```

Then the correction in (1.2) becomes

```text
s(x+y)=s(x+c/x).                                                  (2.3)
```

Where `B` is nonzero, set `R=C/B`.  Equations (1.2)--(2.3) give

```text
A D = B^2 [x partial_x R+s(x+c/x)R].                             (2.4)
```

## 3. The integrating factor is the actual column ratio

Define

```text
mu_s(x,c)=exp(s(x-c/x)).                                         (3.1)
```

Then

```text
x partial_x log(mu_s)=s(x+c/x),                                  (3.2)
```

and hence

```text
A D = B^2 x mu_s^(-1) partial_x(mu_s R).                         (3.3)
```

This integrating factor is not artificial.  On the reciprocal leaf,

```text
f_h/f_g=exp((k-i)x+(l-j)y)=exp(s(x-y))=mu_s.                      (3.4)
```

If `B_tilde,C_tilde` denote the unnormalized adjacent Wronskians, their common
prefix gauges cancel and

```text
C_tilde/B_tilde=mu_s C/B=mu_s R.                                 (3.5)
```

Therefore, when `A>0`, the next determinant `D` is positive exactly when the
ratio of the two unnormalized adjacent Wronskians in (3.5) is strictly
increasing in `x`.

## 4. Exact Crum-operator form

There is also a literal differential-operator interpretation, not merely an
analogy with Darboux theory.  For a prefix `F=(f_1,...,f_m)` with nonzero
Euler Wronskian, define its monic annihilator by

```text
T_F[u]=Wr_delta(F,u)/Wr_delta(F).                                (4.1)
```

Expansion in the last column shows that `T_F` is monic of order `m` and
annihilates every member of `F`.  For two candidate columns `g,h`,

```text
Wr_delta(F,h)/Wr_delta(F,g)=T_F[h]/T_F[g].                       (4.2)
```

Thus the ratio in (3.5) is exactly a ratio of two columns after the same
Crum transformation.  Adjoining `g` gives the usual first-order Darboux
factorization

```text
T_(F,g)[u]
  =(delta-delta(log(T_F[g]))) T_F[u].                            (4.3)
```

Equation (4.3) follows directly from the two-by-two Wronskian identity and
is valid wherever the displayed denominators are nonzero.  Consequently a
whole diagonal is added by an iterated Crum chain: at each step one must
choose a remaining transformed column whose ratio to the pivot is strictly
monotone.  This also explains why ordering the *original* logarithmic slopes
does not suffice: after degree two the relevant objects are the transformed
columns `T_F[f_(i,j)]`, not the raw exponentials.

For the complete lower triangle `F={f_(i,j):i+j<d}`, the spectral target is
therefore concrete:

```text
prove that the transformed degree-d family
  {T_F[f_(i,d-i)]:0<=i<=d}
admits a sign-regular Crum pivot order on the reciprocal chamber.           (4.4)
```

This is the precise point at which a Jacobi operator, continued fraction,
oscillation theorem, or totally positive flag could provide an all-degree
proof.

## 5. All-degree target

The standard Darboux characterization of extended complete Chebyshev systems
expresses their leading Wronskians as products of positive successive pivots.
Equation (3.3) identifies the required pivot in the reciprocal Ferrers
lattice explicitly.  Thus an arbitrary-diagonal proof can be organized as:

```text
choose a diagonal order so that every adjacent unnormalized Wronskian ratio
is strictly increasing on log(2)<=x<=(6/5)log(2).                 (5.1)
```

This is equivalent to the desired signed adjacent-minor propagation; it is
not yet a proof of (4.1).  It does, however, remove the misleading
wrong-kernel correction and makes clear what spectral/Toda methods would need
to establish: a variation-diminishing or interlacing theorem for these
specific Darboux ratios.

Bernstein certificates remain useful finite witnesses for (4.1).  The
all-degree problem is now to prove ratio monotonicity structurally, ideally
from a continued-fraction, Jacobi-operator, or totally-positive flag model,
and then quantify the resulting determinants arithmetically.

## Status

- `THEOREM`: the corrected normalized Sylvester identity is (1.2).
- `THEOREM`: on a fixed invariant leaf it is exactly the Darboux ratio
  derivative (3.3)--(3.5).
- `THEOREM`: the adjacent ratios are exactly ratios of common
  Crum-transformed columns, with the update law (4.3).
- `REDUCTION`: uniform Ferrers nonvanishing reduces to a compatible ordering
  with strict adjacent-ratio monotonicity.
- `TARGET`: construct the required totally positive/interlacing model and
  extract denominator/content growth strong enough for Note 729.
