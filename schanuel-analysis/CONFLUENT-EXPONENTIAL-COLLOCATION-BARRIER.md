# Confluent exponential collocation determinant: exact scale barrier

## 1. The near-full short-basis proposal

Let

```text
V_(A,B)=span_Q {z^i exp(jz): 0<=i<=A, 0<=j<=B},
L=(A+1)(B+1).
```

The multivector Waldschmidt argument supplies a lattice of

```text
q=L-C,  C=N^(2u-1+o(1))
```

independent Roy-small coefficient vectors when the conventional coefficient
height `exp(N)` is used.  Complete these vectors by `C` integral vectors to a
full rational basis of the coefficient space.  Evaluate the resulting `L`
functions and their derivatives at nonnegative Roy grid points.

The determinant then has:

- `q` columns whose entries are `exp(-N^u+o(N^u))`-small;
- only `C` uncontrolled completion columns;
- a nonzero integral change-of-basis determinant;
- a confluent exponential collocation determinant for the monomial basis.

The archimedean upper budget looks favorable.  If

```text
g=max(s0,t0,s1+t1)<u,
```

then the small-column gain has exponent `t0+t1+u`, whereas the completion
cost has exponent `2u-1+g`.  Roy's upper inequality implies

```text
t0+t1+u > 2u-1+g.
```

The remaining question is the lower size of the monomial collocation
determinant.

## 2. Double confluence of the exponential determinant

Choose distinct real nodes

```text
0<=x_1<...<x_R<=X,
```

with row multiplicities `q_a>=1`, `sum q_a=L`.  The rows are the derivative
functionals of orders `0,...,q_a-1` at `x_a`.  The columns are
`z^i exp(jz)`.

This matrix is the double confluent limit of

```text
(exp(x_p y_q))_(p,q),
```

where the row variables coalesce in groups at the `x_a`, and the column
variables coalesce in groups of size `A+1` at

```text
y=0,1,...,B.
```

Its determinant is strictly positive after the standard ordering because
the functions form an extended complete Chebyshev system.  Positivity proves
nonvanishing but does not give a large determinant.

## 3. HCIZ scale

For distinct variables, the Harish--Chandra--Itzyk--Zuber identity gives

```text
det(exp(x_p y_q))
 = Delta(x) Delta(y) / product_(k=1)^(L-1) k!
   * integral_U(L) exp(Tr(X U Y U*)) dU.        (1)
```

Passing to the confluent limit adds the factorials associated with the
unnormalized row and column derivatives.  These are lower-order on the Roy
power scale:

```text
log(row factorials) <= O(L N^s0 log N),
log(column factorials) <= O(N^(2t0+t1) log N). (2)
```

Indeed `s0<t0+t1`: admissibility gives
`s0<u<(1+t0+t1)/2<t0+t1`, since `t0+t1>1`.

The superfactorial in `(1)` has

```text
log product_(k=1)^(L-1) k!
 = (1/2+o(1)) L^2 log L.                       (3)
```

The row confluent Vandermonde can recover at most

```text
log Delta_conf(x) <= (1/2+o(1)) L^2 log X,     (4)
```

and the column confluent Vandermonde at the integer exponents recovers at
most

```text
log Delta_conf(y) <= (1/2+o(1)) L^2 log B.     (5)
```

For the Roy box, `X=N^(s1+o(1))` and `B=N^(t1+o(1))`.  Combining
`(3)--(5)` leaves

```text
-(1/2)(t0-s1+o(1)) L^2 log N.                 (6)
```

The HCIZ integral cannot repair this power.  Its logarithm is at most

```text
L X B=N^(t0+2t1+s1+o(1)),                     (7)
```

which is lower order than `L^2=N^(2t0+2t1+o(1))` precisely when
`s1<t0`.

## 4. The inequality `s1<t0` is forced by Roy

Admissibility gives `t0+t1>1` as above, and

```text
s1+t1<u<(1+t0+t1)/2.
```

If `s1>=t0`, the latter inequalities would imply

```text
2t0+2t1 <= 2s1+2t1 < 1+t0+t1,
```

or `t0+t1<1`, a contradiction.  Hence

```text
s1<t0                                                   (8)
```

throughout the full parameter region.

Equations `(2)`, `(6)`, and `(7)` therefore give an actual upper estimate
for the positive monomial determinant of the form

```text
log det(E_monomial)
 <= -N^(2(t0+t1)-o(1)).                       (9)
```

This is not merely a failure to prove a lower bound: the canonical
collocation determinant is itself extremely small in the relevant scaling.

## 5. Comparison with the short-column gain

The best determinant upper bound furnished by the short columns has leading
negative exponent

```text
N^(t0+t1+u).
```

But `u<t0+t1`, again because `t0+t1>1` and
`u<(1+t0+t1)/2`.  Consequently

```text
2(t0+t1)>t0+t1+u.                              (10)
```

The unconditional lower information on the integral change-of-basis
determinant is only that its absolute value is at least one.  Multiplying it
by `(9)` leaves a lower scale too small to contradict the Roy upper bound.

Thus the attractive near-full-basis determinant does not close Schanuel.
Its failure is exactly the sub-Rayleigh/confluent conditioning loss measured
by `t0-s1>0`.

## 6. Remaining possible use

The argument rules out completing the short vectors to a full coefficient
basis and using the raw confluent exponential collocation determinant.  A
smaller exterior determinant could still work only if it selects a
well-conditioned minor without paying the auxiliary Plucker height.  That is
again the curve-specific primitive-Plucker problem, now in Chebyshev-system
language.

There is a sharp dimension obstruction to selecting such a minor by a
coordinate-subbox argument.  Take a smaller bidegree box with exponents

```text
A'=N^a,  B'=N^b,  L'=N^(a+b).
```

The same HCIZ estimate has the sub-Rayleigh deficit

```text
(a-s1)(L')^2 log N/2
```

when `a>s1`.  Thus avoiding the quadratic conditioning loss requires at
least

```text
a<=s1.                                          (11)
```

On the other hand, the short auxiliary space has exceptional codimension

```text
C=N^(2u-1+o(1)).
```

A dimension-only argument can force a short direction into the coordinate
subbox only if `a+b>2u-1`.  But `(11)` and `b<=t1` imply

```text
a+b<=s1+t1<u<2u-1,                             (12)
```

where the last inequality uses `u>1`.

Hence the two requirements are disjoint throughout the Roy region:

```text
well-conditioned coordinate minor
        versus
dimension-forced intersection with the short space.
```

Any smaller-minor proof must use non-coordinate structure of the short
space, not just its dimension or its block support.

## 7. Sources

- Harish-Chandra, *Differential operators on a semisimple Lie algebra*,
  Amer. J. Math. 79 (1957), 87--120.
- C. Itzykson and J.-B. Zuber, *The planar approximation. II*, J. Math.
  Phys. 21 (1980), 411--421.
- S. Karlin, *Total Positivity*, Vol. I, Stanford University Press, 1968.
