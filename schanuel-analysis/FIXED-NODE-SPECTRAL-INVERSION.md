# Fixed-node spectral inversion and the transverse-derivative interface

## 1. Exact inversion at `W=2`

Write

```text
P(Z,W)=sum_(j=0)^B P_j(Z) W^j,
D=partial_Z+E,  E=W partial_W,
q_k(Z)=(D^k P)(Z,2).
```

The operators `D`, `E` and `partial_Z` commute. Therefore

```text
r_k(Z):=(E^kP)(Z,2)
       =sum_(a=0)^k (-1)^a binom(k,a)
          partial_Z^a q_(k-a)(Z).                 (1)
```

On the other hand,

```text
r_k(Z)=sum_(j=0)^B j^k 2^j P_j(Z).               (2)
```

Let

```text
L_j(T)=product_(0<=h<=B,h!=j) (T-h)/(j-h)
      =sum_(k=0)^B lambda_(j,k) T^k.
```

Vandermonde inversion of (2) gives the exact identity

```text
2^j P_j(Z)=sum_(k=0)^B lambda_(j,k) r_k(Z).       (3)
```

Combining (1) and (3) reconstructs every spectral component `P_j` from the
first `B+1` fixed-node `D`-jet polynomials and their ordinary `Z`
derivatives.

## 2. Arithmetic cost is subcritical

The denominator of `L_j` is

```text
(-1)^(B-j) j! (B-j)!,
```

which divides `B!`. Thus `2^B B!` clears every denominator in (3).
On polynomials of `Z`-degree at most `A`, the derivative coefficients in (1)
are bounded by `A^a`. The complete integral transform consequently has
logarithmic coefficient height

```text
O(B log A+B log B+B).                            (4)
```

At Roy scale this is `N^(t_1+o(1))`, far below `N^u`. More generally the
node `W=c` costs only `B log|c|` in place of `B log 2`.

This is substantially cheaper than a generic degree-times-height
Nullstellensatz. It explains algebraically why the spectral part of the
two-flow matrix should be handled in an integer-valued/Vandermonde basis
rather than by monomial-coordinate determinants.

## 3. Why it does not yet yield a contradiction

Roy smallness at `(log 2,2)` controls

```text
q_k(log 2)=(D^kP)(log 2,2),
```

but (1) also contains

```text
partial_Z^a q_(k-a)(log 2),  a>0.                (5)
```

These are transverse derivatives at fixed `W=2`. The Roy grid supplies
small values along the exponential orbit

```text
(Z,W)=(m log 2+n log 3,2^m3^n),
```

whose tangent is `D`; it does not give a fixed-`W` neighbourhood from which
(5) can be bounded. A polynomial can be tiny at one point while its
ordinary derivatives there are large, so differentiating the small
generators is not legitimate.

Signed near returns also remain on the same exponential orbit. They control
derivatives of `P(z,e^z)`, not the horizontal derivatives in (5).

## 4. New precise bridge

The inversion reduces the missing analytic input to a transverse jet
estimate:

> Under `G(log 2,log 3)=0`, control the horizontal jets (5), or a combination
> with the same spectral inversion effect, by the Roy-small `D`-jets with
> total logarithmic loss `o(N^u)`.

Such a bridge would immediately place all `W`-spectral components in a basis
of height (4), after which the curve Hilbert reduction has only `O_G(A)`
rows. The resulting candidate cost is maximum-like,

```text
N^1+N^t0+N^(2t1),
```

rather than `N^(t0+h)`. No existing argument in the project proves this
transverse bridge; formulae (1)--(4) isolate it exactly.

There is also a strict dimensional restriction. The first `K=N^s0` tangent
jets at one node cannot recover the `R=N^(t0+t1)` coefficient directions,
because Roy admissibility forces `s0<t0+t1`. Using enough translated nodes
to make the interpolation square leads to a double-confluent HCIZ determinant
with loss `N^(2(t0+t1)) log N`, larger than all available smallness. Thus the
bridge must be quotient-specific rather than a full reconstruction of `P`;
see `BLOCK-HERMITE-TRANSVERSE-BRIDGE-BARRIER.md`.

