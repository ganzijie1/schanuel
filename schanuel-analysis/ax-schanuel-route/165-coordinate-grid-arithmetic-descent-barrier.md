# Coordinate-grid arithmetic descent and its dimension barrier

## 1. Why the coordinate grid is arithmetically attractive

For an algebraic-coefficient source polynomial `P`, define

```text
F(u_1,...,u_m)=P(u_1,...,u_m,exp(u_1),...,exp(u_m)). (1.1)
```

Every Taylor coefficient at the rational identity is algebraic:

```text
[u^alpha]F=D^alpha P(o)/alpha!.                 (1.2)
```

This removes the transcendental factor `c^alpha` that occurs after the
scalar substitution `u=tc`.

For `k=(k_1,...,k_m)` put

```text
[k](x,y)=(k_i x_i,y_i^(k_i))_(i=1)^m.          (1.3)
```

If `p=(c,exp(c))` belongs to `W`, then

```text
[k]p=(k_i c_i,exp(k_i c_i))_(i=1)^m            (1.4)
```

belongs to `[k]W`.  Thus relative vanishing on the coordinatewise images
produces zeros of `F` on the Cartesian grid `k_i c_i` while retaining the
algebraic coefficients (1.2).

## 2. The exact rectangular grid ideal

Take `1<=k_i<=N` and impose

```text
D^beta P vanishes on [k]W
for every 0<=beta_i<T.                          (2.1)
```

At the distinguished point this says that all rectangular jets of `F`
vanish at every grid point.  Put

```text
Q_i(u_i)=product_(k=1)^N (u_i-k c_i).           (2.2)
```

### THEOREM 2.1 -- CARTESIAN FAT-GRID IDEAL

In the ring of germs on any neighborhood of the finite grid, the ideal of
the conditions (2.1) is

```text
(Q_1(u_1)^T,...,Q_m(u_m)^T).                    (2.3)
```

### Proof

In one variable, Chinese remaindering identifies the quotient by `Q_i^T`
with the direct sum of the length-`T` jets at the `N` distinct nodes.
Tensor the `m` one-variable quotient isomorphisms.  Its kernel in the
multivariable ring is the sum of the extended one-variable ideals, which
is exactly (2.3).  QED.

This makes a multivariate Hardy-space or Blaschke division approach
possible in principle.  It does not, however, make it dimensionally
viable at the generic anchor-detection order.

## 3. Constraint ledger

The source box has dimension

```text
dim A_L asymp L^(2m).                            (3.1)
```

There are `N^m` coordinatewise images.  The rectangular jet packet has at
most `T^m` components, and a degree-`O(NL)` section space on the
`(m-1)`-dimensional variety `[k]W` has rank `O((NL)^(m-1))`.  Hence the
target rank is bounded at the natural leading scale by

```text
C_W N^m T^m (NL)^(m-1)
 =C_W N^(2m-1) T^m L^(m-1).                    (3.2)
```

Leaving a fixed kernel margin therefore requires

```text
N^(2m-1) T^m << L^(m+1).                        (3.3)
```

This is only an upper-bound ledger; tangencies can lower the actual rank.
It is nevertheless the scale on which the unrestricted rectangular
construction must operate.

## 4. Collision with generic anchor detection

The one-coordinate source dimension is

```text
d=(L+1)(2L+1)=2L^2+O(L).                        (4.1)
```

Theorem 2.1 of note 163 is sharp: a one-coordinate exponential polynomial
can have its first `d-1` Taylor coefficients equal to zero.  Thus a
construction which has no pointed terminal-rank input must allow the first
detectable algebraic coordinate jet to occur at order comparable to
`L^2`.

The polynomial `Q_i^T` and the corresponding finite Blaschke product have
total zero order `NT` in the `i`-th coordinate.  Above this interpolation
range, high Taylor coefficients need not carry the small constant term
`Q_i(0)^T`; the leading coefficient of `Q_i^T`, for example, is one.
Consequently uniform control of the worst-case detected jet requires at
least

```text
NT >= c L^2.                                    (4.2)
```

Combining (4.2) with (3.3) gives

```text
L^(2m)/N^m
  <= T^m
  << L^(m+1)/N^(2m-1),                          (4.3)
```

and hence

```text
(LN)^(m-1)<<1.                                  (4.4)
```

For every `m>1` this is impossible in the asymptotic regime.

### BARRIER FULL-RECTANGULAR-GRID DESCENT

The naive coordinatewise fat grid cannot simultaneously

1. leave a nonzero auxiliary kernel;
2. reach the worst-case algebraic anchor jet guaranteed by confluent
   unisolvence; and
3. obtain its smallness from the same grid divisor.

## 5. What survives from the idea

The grid calculation identifies the exact missing improvement.  If a
pointed terminal theorem forces a surviving algebraic jet of coordinate
order `O(T)` rather than merely `O(L^2)`, the contradiction (4.3)
disappears and multivariate Blaschke division becomes relevant again.
This is precisely the role of the pointed Wronskian/Jacobi endpoint
problem in notes 155--156.

Thus coordinatewise dilation does not bypass the terminal filtered
comparison.  It supplies an arithmetic interpretation of it:

```text
pointed terminal rank
  = early algebraic anchor jet
  = coefficient still inside the zero-divisor interpolation range. (5.1)
```

Any future grid refinement must reduce the jet packet (for example by a
Koszul or sparse staircase resolution) while retaining the early pointed
coefficient.  Counting the full rectangular packet cannot prove the
required descent.
