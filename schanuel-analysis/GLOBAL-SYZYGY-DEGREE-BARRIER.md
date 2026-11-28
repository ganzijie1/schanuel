# Global polynomial-syzygy degree barrier

## 1. The low-degree success and its exact limit

For the quadratic curve, `B=1`, three nodes, `A+1` jets, and multipliers
`{1,V}`, let `n=2(A+1)` be the coefficient dimension of `P`. The Macaulay
matrix has shape

```text
n by 3n.
```

For `A=1`, coefficient-linear global syzygies produce quadratic certificate
constants spanning all `10` quadratics in four variables. For `A=2`, the same
calculation gives `29` active linear syzygies whose constants span all `21`
quadratics in six variables. Thus linear certificates cover every nonzero
`P` in these two degrees.

At `A=3` the behavior changes:

```text
matrix shape                         8 by 24
global coefficient-linear syzygies  18
span of quadratic constants         18 of 36
common-zero ideal                   positive-dimensional
```

Hence there are nonzero coefficient directions not covered by any global
certificate whose coordinates are linear homogeneous forms in the
coefficients of `P`.

These are exact rational computations in
`computations/symbolic_boundary_certificate_a2.py`; the `A=3` run also checks
the common-zero ideal by a Groebner basis.

## 2. Dimension forecast

Suppose the coordinates of a global certificate are homogeneous of degree
`r` in the `n` coefficients. Ignoring special orbit syzygies, the number of
unknown scalar coefficients and the number of equations in `Bx=0` are

```text
unknowns    = 3n * binom(n+r-1,r),
constraints = (n-1) * binom(n+r,r+1).
```

Their ratio is

```text
3n(r+1)/((n-1)(n+r)).
```

For large `n`, a generic kernel is not expected until

```text
r roughly >= n/3 = 2(A+1)/3.
```

Orbit structure can improve this count, but the exact `A=3` transition shows
that uniformly bounded coefficient degree cannot be assumed.

## 3. Why this is fatal for a global-formula proof

A degree-`r` polynomial formula for `x(P)` normally gives

```text
log ||x(P)|| <= r h(P)+structural terms.
```

With `h(P)<=N` and `A=N^1.2`, any `r` proportional to `A` costs
`N^2.2`, far above `u=1.3`. Therefore `(DCN)` cannot be proved by merely
writing a finite cover of coefficient projective space with global
polynomial syzygies of the expected degree.

## 4. Arithmetic escape that remains viable

The obstruction concerns algebraic dependence of the chosen certificate on
the coefficient vector. It does not rule out a short certificate for each
primitive **integer** vector. Extended gcd, Smith primitive normalization,
LLL, and closest-vector selection are discontinuous arithmetic operations and
can pay one `h(P)` even when every global polynomial selection has high
degree.

This is consistent with the determinant-line decomposition: adjacent
Plucker maps have large common coefficient degree, but primitive finite-place
content cancels all except one copy of the height. It is also consistent with
the exact LLL/Babai scans, where high Fibonacci coefficients have very small
specialized certificates.

The live `(APB)` theorem must therefore be adelic and arithmetic:

```text
for each primitive integral P, the primitive shifted-Popov boundary coset
contains a short integral representative,
```

without requiring those representatives to form a bounded-degree algebraic
section over coefficient projective space.

There is also a less restrictive escape. A degree-`r` certificate vector
produces a degree-`r+1` constant, and the exact bound is
`covol(Q)<=a||x||/|E|`. Hence the `r h(P)` terms cancel projectively if a
finite syzygy family has no common projective zero. The barrier rules out a
bounded-degree formula, but it does not rule out the growing-degree
projective cover formulated in `PROJECTIVE-SYZYGY-RATIO-LEMMA.md`.

Exact modular ranks locate the next steps more sharply. Coefficient-quadratic
boundary directions exist for `A=4` (at least 67 rational directions) and
`A=5` (exactly 80), but no quadratic syzygy exists at `A=6`. Thus degree
growth is real, while the projective degree-one gap remains the invariant to
preserve.

This arithmetic escape survives the first tests beyond the barrier. For
`A=3`, 20 primitive random inputs at each of heights `10,100,1000` have
largest exact LLL/Babai certificate norms `24,72,176`. Thus failure of the
global linear cover does not cause a comparable failure of short specialized
integer representatives. These samples do not prove the fiberwise theorem,
but they rule out identifying the positive-dimensional global base locus with
an immediate counterexample to `(APB)`.
