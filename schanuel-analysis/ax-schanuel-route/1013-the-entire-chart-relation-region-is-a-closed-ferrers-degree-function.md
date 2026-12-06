# The entire chart relation region is a closed Ferrers degree function

Status: theorem for all one-chart relation identities and their minimal
corners.  Notes 1014--1016 subsequently construct and contract the complete
noncommutative Weyl edge map; Note 1017 identifies the branch-change corners
as the exact `P`-saturation jumps.

## 1. The two-parameter chart coefficients

For integers `c,H>=0`, put

```text
F_(c,H)(z)=[s^H](1+sz)^c T(s,z).                  (1.1)
```

The neighboring coefficients satisfy the literal Pascal identity

```text
F_(c+1,H)=F_(c,H)+zF_(c,H-1).                    (1.2)
```

Let `mu(c,H)` be the largest polynomial degree in `z` multiplying any
frequency `exp(vz)` in (1.1), over the full lower-chart source rectangle.

### Theorem 1.1 -- chart Ferrers degree

For `0<=c<L`,

```text
mu(c,H)
 =min {H, max {H-c-1, floor((H+c)/2)}}.           (1.3)
```

Consequently

```text
P(D)^(mu(c,H)+1) F_(c,H)=0.                       (1.4)
```

Reflection supplies the upper-chart copy.

## 2. Proof of the upper bound

On a spectral source component, write its boundary degree as `beta`, its
angular exponent as `e`, and choose `(sz)^k(s^2z)^p`.  Then

```text
beta+k+2p=H,       d=k+p,                         (2.1)
```

where `d` is the polynomial degree in `z`.

If `beta>=c+1`, equation (2.1) gives

```text
d=H-beta-p<=H-c-1.                               (2.2)
```

If `beta<=c`, then `e+c>=c-beta>=0`.  Nonvanishing of the binomial
coefficient forces

```text
k<=e+c<=beta+c.                                  (2.3)
```

Using (2.1),

```text
2d=H-beta+k<=H+c,                                (2.4)
```

so `d<=floor((H+c)/2)`.  The trivial bound `d<=H` completes the upper bound
in (1.3).

## 3. Sharpness

Each active branch has an explicit source witness.

1. For the branch `H-c-1`, take

```text
beta=c+1,       e=-(c+1),       p=0.             (3.1)
```

Then the effective exponent is `-1`, so the coefficient at
`k=H-c-1` is nonzero and has degree `H-c-1`.

2. For the branch `floor((H+c)/2)`, take `beta=e=0` and choose the largest
   `k<=min(c,H)` of the same parity as `H`; put `p=(H-k)/2`.  The resulting
   degree is the second branch, capped by `H` when `H<c`.

These witnesses prove equality in (1.3).  Since every second frequency is
one of the roots of `P`, equation (1.4) follows.

## 4. All earlier formulas are boundary points

The main families are specializations of (1.4).

### Layerwise strand

For `c=0` and `H=h`,

```text
mu(0,h)=max(0,h-1),                               (4.1)
```

giving `P^max(1,h)T_h=0`, exactly Note 1002.

### First coupling strand

For `c=1` and `H=h+1`, `h>=3`,

```text
mu(1,h+1)=h-1,                                   (4.2)
```

giving

```text
P^h(T_(h+1)+zT_h)=0.                             (4.3)
```

### Every odd-tail corner

Put `c=m+1` and `H=3m+4=3c+1`.  The two nontrivial branches in (1.3) meet:

```text
H-c-1=floor((H+c)/2)=2m+2.                       (4.4)
```

Equation (1.4) is precisely the uniform odd-tail formula of Note 1012.

## 5. Why the profile is `4,2`

Away from

```text
H=3c+1,                                          (5.1)
```

one of the two affine branches in (1.3) strictly controls the Ferrers
boundary.  Its relation is propagated from an adjacent lattice point by
the Pascal identity (1.2) and multiplication by `P`.  At (5.1) the active
branch changes, producing one new lower-chart corner and, by reflection,
one upper-chart corner.

Since `c=1,2,3,...` corresponds to boundary degrees

```text
b=2c-1=1,3,5,...,                                (5.2)
```

only odd boundary tails are minimal corners.  Even tails lie on edges
between consecutive corners and must be boundaries in the Ferrers
presentation.  This is the combinatorial origin of the two extra generators
in every odd relation block and none in the even blocks.

Together with the two baseline chart layers, this recovers the abstract
minimal profile `4,2,4,2,...` without invoking the transition logarithm or
the old circular proof in Note 94.

## 6. Exact verification

Run

```text
python tools/check-chart-ferrers-degree.py
```

It enumerates every source monomial and verifies (1.3) in 1185 exact cases:

```text
1<=L<=9,
0<=c<L,
0<=H<=4L.                                        (6.1)
```

The proof above is uniform; the computation checks the finite-rectangle
endpoints and the low-layer cap in (1.3).

## 7. Subsequent chain-level closure

Formula (1.2) gives the commutative Ferrers incidence, but applying powers
of `P(D)` across the factor `z` produces the Weyl correction

```text
P^r z=zP^r+rP'P^(r-1).                           (7.1)
```

Note 1006 is the first instance.  Note 1014 writes (7.1) on every elementary
Ferrers edge.  Notes 1015--1016 correct the initially proposed square step:
the one-Pascal-family edge map is injective, so it has no signed-square
second syzygies, and its strictly lower-layer terms admit a finite unit
Schur contraction.  Note 1017 then proves that its diagonal `P`-index jumps
exactly at (5.1).  The remaining work lies in the terminal and global
Koszul comparison, not in an unknown local Ferrers differential.
