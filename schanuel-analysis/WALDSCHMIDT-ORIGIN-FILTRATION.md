# The Waldschmidt auxiliary polynomial has a critical-scale exact zero

## 1. Source theorem

Waldschmidt's auxiliary-function theorem, in the specialization quoted as
Theorem 3 of Roy (2001), gives a nonzero

```text
P in Z[Z,W],  deg_Z P<=T0, deg_W P<=T1, H(P)<=exp(Delta),
```

such that

```text
f(z)=P(z,exp z),
sup_(|z|<=r)|f(z)|<=exp(-U),                   (1)
```

provided the displayed size conditions include

```text
(8U)^2<=Delta*T0*T1.
```

Primary source: M. Waldschmidt, *Transcendance et exponentielles en
plusieurs variables*, Invent. Math. 63 (1981), Theorem 3.1.  Roy's exact
specialization is in *An arithmetic criterion for the values of the
exponential function* (2001), Theorem 3.

## 2. Integrality upgrades smallness to an exact zero

For every `k>=0`,

```text
f^(k)(0)=(D^kP)(0,1) in Z,
D=partial_Z+W partial_W.                       (2)
```

By Cauchy's inequality and `(1)`,

```text
|f^(k)(0)| <= k! r^(-k) exp(-U).               (3)
```

Assume `r>=1` and `U` is sufficiently large.  A simple uniform choice is

```text
T=floor(U/(2 log U)).                           (4)
```

For `0<=k<=T`, use `k!<=k^k`, `k<=U`, and `r^(-k)<=1` to get

```text
log |f^(k)(0)|
 <= k log k-U
 <= -U/2.
```

The integer in `(2)` has absolute value below one, hence

```text
(D^kP)(0,1)=0 for 0<=k<=T.                     (5)
```

Thus `f` has an exact zero of order at least

```text
U/(2 log U)=U^(1-o(1)).                         (6)
```

Keeping the factor `r^(-k)` gives the sharper statement: for each fixed
`epsilon>0`, all derivatives vanish up to

```text
k <= (1-epsilon)U/log(U/r),                    (6a)
```

whenever `U/r` tends to infinity.  Indeed Stirling gives
`log(k!)-k log r-U<0` uniformly in this range.  At Roy scale this is

```text
(1-epsilon+o(1))N^u/((u-s1)log N).
```

## 3. Roy scale

In Roy's construction of the sequence used to deduce Schanuel, one takes

```text
Delta=N,
T0=N^t0,
T1=N^t1,
U=2N^u,
r=1+cN^s1.
```

Therefore the chosen auxiliary polynomial satisfies

```text
ord_(z=0) P_N(z,exp z) >= N^(u-o(1)),            (7)
```

with the explicit strengthened constant in `(6a)`.

This is stronger than the `N^s0` exact zeros forced merely by applying the
Roy-small grid hypothesis at `(m_1,...,m_l)=0`, because `s0<u`.

The same disk estimate controls derivatives at interior grid points up to
order `N^(u-o(1))` if a fixed Cauchy-radius margin is retained, though the
factorial and coefficient-height constants then live at the critical
`N^u` scale.  They cannot be discarded in a strict contradiction.

## 4. Strategic consequence

To prove Schanuel it is enough to use this particular Waldschmidt sequence;
one need not prove Roy's arithmetic criterion for every possible small
sequence.  Hence the curve-conditioned two-flow Macaulay problem may assume
the stronger origin filtration

```text
F_T={P:(D^kP)(0,1)=0 for k<T},
T=N^(u-o(1)).                                   (8)
```

This puts an exact algebraic constraint at the same power scale as the desired
contradiction.  It does not by itself prove a primitive-Plucker upper bound:
the derivation rank can still be as large as `N^(t0+t1)`, and
`u<t0+t1`.  The next valid target is to show that the filtration `(8)`, the
two discrete translations, and reduction modulo the hypothetical relation
`G` create a quotient-covolume saving proportional to `T`, with a leading
constant that survives all factorial and denominator costs.
