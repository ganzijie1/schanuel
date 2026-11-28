# Active adjacent primitive splitting: exact small-scale experiment

Date: 2026-11-28

## 0. Verdict

For the literal origin-jet lattices

```text
F_T(A,B)=ker_Z J_T,
J_T(P)=((D^kP)(0,1))_(0<=k<T),
D=partial_Z+W partial_W,
```

this audit computes the saturated kernel, the exact adjacent image

```text
L_[T,T+q)=J_[T,T+q)(F_T) subset Z^q,
```

its Smith factors, simultaneous integral HNF lifts, LLL/Babai reductions
modulo `F_(T+q)`, and the singular values of the corresponding real
Smith-normalized quotient map.

The exact certificates show that useful redundancy shortening is real but
not automatic or unlimited.  In the family `(B,T,q)=(3,8,3)`, a weighted
graph-LLL basis of the full primitive quotient has maximum coefficient

```text
A=2,3,4,5,6,... : 81,33,25,20,15,15,... .          (0.1)
```

Every displayed basis is an exact integral lift, and its quotient-coordinate
determinant is `+-1`.  Thus these are rigorous upper bounds for a basis of
the whole primitive quotient, not merely rationally independent vectors.
LLL does not prove that they are globally shortest.

There is also an exact visibility cutoff.  Once

```text
A>=T+q-1,                                                (0.2)
```

increasing `A` cannot improve even the true optimum: every new column has
`Z`-degree at least `T+q` and is killed by all rows of `J_(T+q)`.  It is a
common direct summand of both kernels and cancels from the adjacent quotient.
Consequently unrestricted `A`-redundancy by itself cannot prove the desired
small splitting.

This does not refute the active anisotropic claim.  There
`A=N^(6/5+o(1))<T=N^(27/20+o(1))`, while `B,q=N^(3/5+o(1))`; all available
`Z`-columns are still visible, and both dimensions grow.  The experiment
does rule out extrapolating a fixed-`B,T,q` redundancy heuristic to that
regime.

```text
SMALL_SCALE_REDUNDANCY_IMPROVES_LIFT_HEIGHT:         TRUE
EXACT_VISIBILITY_CUTOFF:                             A>=T+q-1
EXTRA_A_AFTER_VISIBILITY_CUTOFF_IMPROVES_OPTIMUM:    FALSE
UNIT_HEIGHT_FORCED_BY_REDUNDANCY:                    FALSE
EUCLIDEAN_SINGULAR_VALUES_DETERMINE_INTEGRAL_HEIGHT: FALSE
LLL_BABAI_CANDIDATES_GLOBALLY_MINIMAL:               NOT_CLAIMED
ACTIVE_RECTANGLE_REACHED_BY_THIS_FIXED_SCALE_SCAN:   FALSE
ACTIVE_ADJACENT_PRIMITIVE_SMALL_SPLITTING:           OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Exact construction

Let `K` be a saturated row basis of `F_T`.  Restricting the next `q` jet
rows to `K` gives an integer matrix

```text
R:J_[T,T+q)|F_T .                                    (1.1)
```

A row-HNF computation with transformation matrix gives

```text
H=U R^t.                                             (1.2)
```

The first `q` nonzero rows of `H` form an integral basis of the image lattice,
and the corresponding rows of `U K` are simultaneous ambient lifts.  This
keeps the image basis and its lifts attached to the same exact transform.

Two reductions are then tested.

1. LLL-reduce the deeper saturated kernel `F_(T+q)` and apply exact-rational
   Babai nearest-plane reduction to each HNF lift.
2. Form the graph lattice with rows

   ```text
   (deep-kernel row,0),       (HNF lift,M e_i),       (1.3)
   ```

   scan `M=1,2,...,1024`, and LLL-reduce.  Among the output rows, retain a
   `q`-tuple whose quotient-coordinate determinant is `+-1` and has smallest
   observed coefficient height.

For every retained vector, the checker verifies exactly that its first `T`
jets vanish and its next `q` jets equal the stated integral combination of
the HNF image basis.  The unit determinant proves that all primitive quotient
classes, rather than a proper finite-index sublattice, are generated.

## 2. Fixed-scale scans

For `(B,T,q)=(2,6,2)`:

| `A` | Smith factors | HNF lift max | Babai max | graph-LLL max |
|---:|---:|---:|---:|---:|
| 2 | `[4,16]` | 48 | 19 | 16 |
| 3 | `[2,2]` | 574595 | 27 | 23 |
| 4 | `[2,2]` | 574595 | 20 | 17 |
| 5 | `[2,2]` | 574595 | 20 | 17 |
| 6 | `[2,2]` | 574595 | 20 | 17 |
| 7 | `[2,2]` | 574595 | 20 | 17 |
| 8 | `[2,2]` | 574595 | 20 | 17 |

For `(B,T,q)=(3,8,3)`:

| `A` | Smith factors | Babai max | graph-LLL max |
|---:|---:|---:|---:|
| 2 | `[16,144,432]` | 495 | 81 |
| 3 | `[16,48,48]` | 120 | 33 |
| 4 | `[8,24,48]` | 75 | 25 |
| 5 | `[8,24,24]` | 42 | 20 |
| 6 | `[8,24,24]` | 42 | 15 |
| 7 | `[8,24,24]` | 42 | 15 |
| 8 | `[8,24,24]` | 42 | 15 |
| 9 | `[8,24,24]` | 42 | 15 |
| 10 | `[8,24,24]` | 42 | 15 |
| 11 | `[8,24,24]` | 42 | 15 |

The raw HNF lifts in the second family exceed `10^11` once the HNF chart
changes, while graph-LLL remains at most `25` and then `15`.  Therefore raw
HNF coefficient size is largely a chart artifact.  Conversely, the nonunit
plateau in (0.1) shows that deleting the chart artifact does not by itself
give unit lifts.

The first family is not monotonically improving from `A=2` to `A=3` because
the image lattice itself changes from Smith type `[4,16]` to `[2,2]`; heights
of bases of different target lattices are not directly monotone quantities.

## 3. Visibility-cutoff theorem

For a column `Z^iW^j`,

```text
(D^k Z^iW^j)(0,1)=0                    when i>k.      (3.1)
```

If `i>=T+q`, equation (3.1) vanishes for every `0<=k<T+q`.  Hence, with
`A_0=T+q-1`,

```text
V_(A,B)=V_(A_0,B) direct-sum U,
F_T(A,B)=F_T(A_0,B) direct-sum U,
F_(T+q)(A,B)=F_(T+q)(A_0,B) direct-sum U,            (3.2)
```

where `U` is generated by the columns with `i>A_0`.  Taking the quotient in
(3.2) gives a canonical isomorphism

```text
F_T(A,B)/F_(T+q)(A,B)
  ~=F_T(A_0,B)/F_(T+q)(A_0,B).                       (3.3)
```

It preserves the coefficient `l_infinity` norm after setting the unused
coordinates to zero.  Thus not only Smith factors but the true minimum
possible maximum coefficient of any primitive quotient basis is constant
for all `A>=A_0`.

The equality between `A=7,8` in the first scan and between `A=10,11` in the
second is therefore structural, not a numerical LLL coincidence.

## 4. Euclidean comparison

Let `Q` be an orthonormal basis of the real kernel of `J_T`, and let the rows
of `H` be the fixed HNF basis of the integral image.  The checker computes
the singular values of

```text
(H^t)^(-1) J_[T,T+q) Q.                              (4.1)
```

In the second family, its least singular value rises approximately as

```text
0.00170, 0.0293, 1.73, 20.7, 113, ..., 8165,          (4.2)
```

while the certified graph-LLL heights are

```text
81, 33, 25, 20, 15, ..., 15.                         (4.3)
```

The real map becomes dramatically better conditioned, but the integral
height stops improving because the integral image type and its coset geometry
remain.  Singular values can contribute to a transference estimate only
together with Smith data and a covering-radius bound for the deeper kernel.
They cannot replace `ActiveAdjacentPrimitiveSmallSplitting`.

## 5. Consequence for the active gate

The experiment supports a narrower next target than generic LLL:

```text
AnisotropicAdjacentCovering:
  bound the covering radii of F_(T+q) inside the q affine HNF fibres,
  uniformly for A~N^(6/5), B,q~N^(3/5), T~N^(27/20),
  exploiting the visible confluent-Vandermonde columns i<T+q.   (5.1)
```

Any proof must use the simultaneous growth of `A,B,T,q`.  Fixed-scale
redundancy eventually becomes an exact zero direct summand and supplies no
further gain.

## 6. Reproduction

Run

```powershell
python computations/check_t4_active_adjacent_primitive_small_splitting_experiment.py
```

The checker reconstructs all lattices from the literal jet matrices, verifies
the HNF and unit-minor lift identities exactly, and prints the Smith factors,
raw/Babai/graph heights, and real singular-value intervals.
