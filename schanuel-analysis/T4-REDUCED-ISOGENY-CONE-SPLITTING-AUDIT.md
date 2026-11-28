# Reduced B/R isogeny-cone splitting audit

Date: 2026-11-26

## Verdict

The free `H1/H2` in the cleared B/R cones is not an artifact of merely
retaining zero tail coordinates.  At `q=1,2` an explicit rational homology
splitting separates three sources:

1. `ker(H0(L)->H0(A))`, contributing free `H1`;
2. `coker(H1(L)->H1(A))`, contributing the remaining free `H1`;
3. `ker(H1(L)->H1(A))`, contributing free `H2`.

The coordinate zero tails account for all of item 1 on B, but only three of
its four dimensions on R.  After recording every H0-kernel direction, the
remaining cone still has

```text
q=1: B (H0,H1,H2)=(0,Q^60,Q^17), R=(0,Q^60,Q^15);
q=2: B (H0,H1,H2)=(0,Q^90,Q^31), R=(0,Q^90,Q^29).
```

Therefore the reduced cone is **not rationally acyclic**.  It has no finite
total homology order or exponent.  The torsion subgroup still has exponent
`24`, and its order grows between the two audited windows.  No all-`q`
extrapolation is made.

## What may and may not be removed

For a literal target basis vector `e_i`, call it a pure zero tail when

```text
d_L has zero row i, J0(e_i)=0, and epsilon_L(e_i)=0.
```

In the cone this is a literal direct summand `Z[1]`.  It is free homology,
not a contractible pair.  Splitting it is legitimate; deleting it changes
homology and is not a quasi-isomorphism.

The exact coordinate tails are:

| face | q=1 | q=2 |
|---|---|---|
| B | `(2,2,0)` | `(3,2,0)` |
| R | `(3,0,1),(3,1,0),(3,1,1)` | `(4,0,1),(4,1,0),(4,1,1)` |

The induced H0 kernel has dimension `1` on B and `4` on R.  Thus the listed
B tail is the whole kernel.  On R there is one further noncoordinate class.
The checker constructs an integral representative supported on
`(q+2,0,2)` together with its actual-boundary lift; its cone-cycle
denominator is one.  This fourth class can be split at homology level, but it
is not a zero coordinate and cannot be removed by a based zero-row deletion.

## Explicit rational splitting

Let

```text
K_L = ker(d_L), K_A = ker(d_A), f1=J1|K_L.
```

The checker computes exact nullspace bases, chooses pivot lifts for
`im(f1)`, and extends them deterministically to a basis of `K_A`.  This gives

```text
K_L = ker(f1) direct-sum V,
K_A = f1(V) direct-sum coker(f1)
```

over `Q`, with every equality checked by exact rank.  The resulting data are:

| face,q | dim K_L | dim K_A | rank f1 | ker f1 | coker f1 |
|---|---:|---:|---:|---:|---:|
| B,1 | 19 | 62 | 2 | 17 | 60 |
| R,1 | 17 | 62 | 2 | 15 | 60 |
| B,2 | 35 | 94 | 4 | 31 | 90 |
| R,2 | 33 | 94 | 4 | 29 | 90 |

This is the precise origin of the surviving free groups.  One may obtain an
acyclic *matched core* by keeping only `V -> f1(V)` and the corresponding
surjective H0 core, but doing so discards the displayed kernel and cokernel.
It is not a contraction of the emitted cone and has no right to inherit its
determinant line or integral evaluation lattice.

The exact basis digests emitted by the checker make the chosen splittings
reproducible without writing large matrices into this report.

## Integral torsion after coordinate-tail splitting

Removing the literal zero-tail `Z[1]` summands changes only the free `H1`.
The Smith torsion is unchanged:

| face,q | coordinate-reduced free `(H0,H1,H2)` | `H0_tor` | `H1_tor` |
|---|---:|---|---|
| B,1 | `(0,60,17)` | `(Z/3)^12` | `(Z/8)^2` |
| R,1 | `(0,61,15)` | `(Z/3)^13` | `(Z/2)^5 + Z/4 + Z/8` |
| B,2 | `(0,90,31)` | `(Z/3)^16` | `(Z/8)^2` |
| R,2 | `(0,91,29)` | `(Z/3)^17` | `(Z/2)^7 + Z/4 + Z/8` |

After separately recording R's residual H0-kernel class, its free H1 drops
from `61/91` to `60/90`; the table's integral Smith statement does not claim
an integral based quotient by that noncoordinate cycle.

For the two faces together, the torsion subgroup has

```text
q=1: order 2^16 3^25, exponent 24;
q=2: order 2^18 3^33, exponent 24.
```

Since free homology remains, these are not the order or exponent of the whole
reduced homology.

## Evaluation kernel

Evaluation still induces a surjection `H0 -> Z/3`.  It is far from
injective:

| face,q | kernel on H0 torsion |
|---|---|
| B,1 | `(Z/3)^11` |
| R,1 | `(Z/3)^12` |
| B,2 | `(Z/3)^15` |
| R,2 | `(Z/3)^16` |

For B and R summed into the same cyclic consumer, the kernel is
`(Z/3)^24` at `q=1` and `(Z/3)^32` at `q=2`.  The positive-degree free
homology and 2-primary torsion are invisible to this consumer.

## Minimal audited obstruction

Already at `q=1`, after every H0-kernel direction is split and recorded, B
contains `Q^17` in `H2` and `Q^60` in `H1`; R contains `Q^15` and `Q^60`.
Any one nonzero vector in the exact kernel/cokernel bases emitted by the
checker is a counterexample to rational acyclicity.  Hence no torsion-only
isogeny replacement can be inferred from the current B/R maps.

## Checker

Run

```text
python computations/t4_reduced_isogeny_cone_splitting.py
```

It uses exact rational ranks and integral Smith forms only for `q=1,2`, and
emits `T4_REDUCED_ISOGENY_CONE_SPLITTING=PASS`.  On the current workspace the
run is deliberately memory-conscious and takes about fifty seconds.
