# Two-frequency subpacket and parameter audit

## 1. Why the full tangent packet is unnecessary

Let `W` be the minimal-envelope locus in the noncharacteristic branch.
Choose one nonconstant Noether coordinate `xi` on `W`.  At the generic
counterexample point, noncharacteristicity says that the radial covector and
at least one tangent covector are independent.  Hence some two coordinate
directions of the integer frequency lattice give a nonzero `2 x 2` minor of
the radial/tangent frame.

Restrict the source to:

```text
0<=b<=U,
(nu_1,nu_2) in {-V,...,V}^2,
nu_3=...=nu_m=0,                                          (1.1)
```

and restrict the tangent section packet to

```text
1,xi,...,xi^(n-1),             n=2V+1.                    (1.2)
```

The associated graded local jet matrix is exactly the two-dimensional
matrix of notes 256 and 265.  Full rank of this principal matrix implies
full rank of the filtered differential-jet map on this subpacket.

Thus no higher-dimensional universal Birkhoff theorem is needed for the
noncharacteristic branch.  The characteristic branch remains the additive
cylinder treated in note 246.

## 2. Compatible parameter choice

Use `n` as the base scale and choose

```text
U=ceil(kappa n),          kappa>=2,
T=floor(x n),             x fixed first,                  (2.1)
```

then let `n` tend to infinity.  Theorem 1.1 of note 265 gives

```text
minimal relation degree >=(kappa-1+o(1))n^2.              (2.2)
```

For every fixed `x`, equation (2.2) is larger than `T` once `n` is large.
Hence all

```text
M=nT                                                     (2.3)
```

rows of the subpacket are independent.  The source has dimension

```text
(U+1)n^2 asymp kappa n^3,                                 (2.4)
```

so there is a power margin between rows and columns.

The exponential type and algebraic source degree are both `O_kappa(n)`;
changing `U/n` from one fixed positive constant to `kappa>=2` changes only
fixed constants in the analytic and arithmetic estimates.

## 3. Collision size after slicing

There are now only

```text
D=n                                                       (3.1)
```

tangent groups.  This is sufficient.  Cauchy--Schwarz in the collision
lemma gives

```text
sum_a n_a^2 >= M^2/D=nT^2.                                (3.2)
```

With analytic radius `R asymp T/n asymp x`,

```text
log|Delta|
 <=-c nT^2 log x+O_kappa(nT^2+nTn).                       (3.3)
```

The bounded global-to-local frame costs `O(nTn)`.  For `T=xn`, the main
terms in (3.3) are

```text
-c x^2 n^3 log x,
 O_kappa(x^2 n^3)+O_kappa(x n^3).                         (3.4)
```

Therefore the same order of choices as note 254 works: fix a sufficiently
large `x`, then take `n` sufficiently large.  Finally let `x` run through a
sequence tending to infinity.

## 4. What is now proved and what is not

The geometric rank part of Target 4.1 in note 254 is proved for the
two-frequency subpacket in the noncharacteristic branch, with `delta_x=1`,
provided the principal-symbol identification of note 255 is used.

The remaining essential statement is arithmetic:

```text
log|Delta| >=-C_x nT^2-O_x(nTn),                           (4.1)
```

with `C_x=o(log x)` or bounded independently of `x` after normalization.
Notes 261--264 give an explicit congruence module and determinant line for
this task, but do not yet prove (4.1).

Consequently the interpolation bottleneck has narrowed from
"rank plus arithmetic minor in every tangent dimension" to the primitive
height of one two-dimensional Hermite congruence determinant.
