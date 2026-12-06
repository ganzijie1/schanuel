# Joint filtered slope complex: the correction forced by the s=2 obstruction

## Status

The bounded-displacement criterion of Note 1162 is false already at
`s=2`. The failure is local to one primary-slope forcing; the full mixed
Hermite--Popov map still represents the forcing. The correct replacement is
a statement about the whole slope complex.

## 1. Notation

Let `P_lambda` denote the diagonal (`j=0`) Padé block at primary slope
`lambda`, and let `E_j` be the `j`-th Hermite-excess map. The mixed map is
lower triangular in slope, with `E_j` sending slope `lambda` to
`lambda-j`.

## 2. Correct joint condition

Because of this strict slope shift, terms from different slopes cannot be
added as if they had the same target. Given a diagonal kernel vector
`x_lambda`, seek source vectors `y_(lambda-1), y_(lambda-2), ...` satisfying

```text
P_(lambda-1) y_(lambda-1) = -E_1 x_lambda,

P_(lambda-2) y_(lambda-2) = -E_2 x_lambda - E_1 y_(lambda-1),

P_(lambda-3) y_(lambda-3) = -E_3 x_lambda
                           - E_2 y_(lambda-1)
                           - E_1 y_(lambda-2),
```

and, in general,

```text
P_mu y_mu = - sum_(h>=1) E_h y_(mu+h),
```

where `y_lambda=x_lambda` and only finitely many terms occur. The source
vectors obey the total source window `0 <= mu+a+v < B`; one must not impose
an independent activation cap on every individual forcing vector. A valid
filtered theorem may impose a staircase bound on the entire collection
`(y_mu)`, but that bound has to be checked on the total recursion.

## 3. Exact reason the old condition fails

For `s=2`, `lambda=2`, `j=1`, the diagonal kernel vector

```text
(-1,+1,-2,-2,+1,+1)
```

has forcing

```text
(0,0,0,0,1/2,-1,0,0,0,0).
```

The cap `activation <=3` has target rank `8`, while the augmented rank is
`9`; hence a one-step capped solve for `y_(lambda-1)` is insufficient. The
unrestricted target block represents the forcing, so the missing
representation must be incorporated into the subsequent equations of the
total recursion. This is a failure of the local cap, not an RSB
counterexample.

The computation is reproducible with

```text
python tools/check-bounded-displacement-s2.py
```

which reports `PASS` for the rank jump `8 -> 9`.

The two-step total recursion is also checked exactly over `Q` by

```text
python tools/check-joint-filtered-s2.py
```

It reports

```text
PASS: s=2 joint recursion closes through j=2
first_step_max_activation= 5
second_step_rank= 10
```

Thus the first correction genuinely leaves the local activation-3 cap, but
the next slope equation is still solvable inside the total source window.

The first genuinely mixed test at `s=3` also closes through two steps. The
kernel support is

```text
((6,0,0),-2), ((6,1,0),-2), ((5,1,0),1), ((5,0,1),1),
```

and the two augmented rank pairs are `(14,14)` and `(14,14)`, with maximum
activation `6`. It is checked by

```text
python tools/check-joint-filtered-s3.py
```

This is finite evidence for the total recursion only; it is not an
all-order staircase theorem.

## 4a. A stable four-term seed

For every tested `s=3,4,5`, the same mixed diagonal kernel seed at
`lambda=2` is present:

```text
 -2(2s,0,0) -2(2s,1,0) +(2s-1,1,0) +(2s-1,0,1).
```

Its two-step recursion closes with ranks

```text
s=3: (14,14), (14,14),   max activation 6
s=4: (18,18), (18,18),   max activation 8
s=5: (22,22), (22,22),   max activation 10.
```

The exact checker is

```text
python tools/check-universal-mixed-seed.py
```

The page `s=2` is exceptional: the same four-term seed closes at the first
step but its second step has rank jump `10 -> 11`. Thus the stable formula
must include a finite low-page correction.

The generating-function proof of this seed and its first two lifts is given
in [Note 1165](1165-universal-four-term-chain.md). It is an all-`s` result
for this particular chain, not yet an all-kernel injection theorem.

## 4. Geometric interpretation

The total filtered complex is the algebraic shadow of the evaluation kernel
of an exponential graph along an isolated intersection. A local Hermite jet
is not attached to one slope: changing jet order creates a chain of
neighbouring old-row equations. Therefore the cokernel lift must be made
after taking the total complex.

In the Ax--Schanuel reduction, this is the object whose zero-dimensional
specialization must be controlled. A proof of the recursive lift, together
with a uniform nonzero terminal minor, would give a fixed-field determinant
family to which the arithmetic norm gate of Note 1152 applies.

## 5. Remaining theorem

> Every class in the total mixed kernel has a representative in a uniformly
> bounded staircase source complex solving the recursive lift, and the
> resulting terminal quotient has a nonzero pointed minor.

This is strictly weaker than Note 1162's per-slope bounded-displacement
condition and survives the exact `s=2` obstruction. It is still unproved;
finite rank checks alone do not establish it for all `s`.

## 6. Consequence for the Ax--Schanuel route

If this joint filtered injection and the fixed-field norm estimates are
proved, a hypothetical transcendence-degree defect forces the determinant to
vanish, while the pointed terminal minor and the norm product force it to be
nonzero. This would contradict the minimal counterexample and prove
Schanuel.

At present the positive-dimensional Ax--Schanuel part is a reduction only;
the arithmetic zero-dimensional input remains the decisive unproved step.
