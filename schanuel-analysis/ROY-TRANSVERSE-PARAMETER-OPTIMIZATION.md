# Universal parameter limits for transverse J-control

## 1. Available transverse exponent

The simultaneous construction in `TRANSVERSE-J-MULTIVECTOR.md` permits

```text
H=N^h,  h< h_J:=1+t0+t1-2u.                       (1)
```

Roy's admissible region is

```text
max{1,t0,2t1}<min{s0,2s1},
max{s0,s1+t1}<u<(1+t0+t1)/2.                      (2)
```

The strict upper bound in `(2)` says `h_J>0`; it is exactly the entropy slack
that makes a growing number of transverse constraints possible.

## 2. Global optimum

Put `M=max{1,t0,2t1}`.  Since `u>M`, `t0<=M`, and `t1<=M/2`,

```text
h_J < 1+t0+t1-2M
    <= 1-M/2
    <= 1/2.                                       (3)
```

The supremum `1/2` is approached by taking

```text
t0 -> 1, t1 -> 1/2, s0 -> 1, s1 -> 1/2, u -> 1
```

from within the strict admissible region.  Thus the standard tuple's value
`h_J=0.1` is not optimal, but no Roy tuple gives `h_J>=1/2`.

## 3. It never covers the full W-spectrum

Full interpolation of the `J`-eigenvalues `0,...,N^t1` would require
`h_J>=t1`.  This is impossible.  Indeed it would imply

```text
2u<=1+t0.                                         (4)
```

If `t0<=1`, Roy gives `u>1`, hence `2u>2>=1+t0`.  If `t0>=1`, Roy gives
`u>t0`, hence `2u>2t0>=1+t0`.  Both contradict `(4)`.  Therefore

```text
h_J<t1                                            (5)
```

for every admissible tuple.

## 4. It never fills the curve jet rank

Roy also gives `u>s1+t1` and `2s1>1`.  Consequently

```text
2u>1+2t1,
h_J=1+t0+t1-2u<t0-t1<t0.                         (6)
```

Thus the number `N^h_J` of controlled ordinary Taylor orders is always a
vanishing fraction of the order `N^t0` curve-section rank.

## 5. Consequence

Vector-valued Waldschmidt selection rigorously breaks the old rank-one
functional barrier, but cannot by itself make a full curve Wronskian small
or reconstruct all `J`-modes.  Any closing proof must additionally compress
the uncontrolled complementary jets, exploit blockwise cancellation, or use
a non-determinantal maximum principle whose cost is not proportional to the
full curve rank.
