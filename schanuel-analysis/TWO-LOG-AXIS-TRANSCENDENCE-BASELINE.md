# Two-logarithm axis transcendence baseline

## Statement

Let `N` be large and let `P in Z[Z,W]` be nonzero with

```text
deg_Z P <= A = floor(N^1.2),
deg_W P <= B = floor(N^0.5),
log H(P) <= N.
```

Then there is an integer `m` with

```text
1 <= m <= B+1 <= N^0.7
```

such that

```text
|P(m log 2, 2^m)|
  >= exp(-C N^3.6)                           (Axis-LB)
```

for an effective absolute constant `C` and all sufficiently large `N`.
Consequently the full Roy grid-jet maximum for `(log 2,log 3)` satisfies the
same lower bound, already at jet order zero and on the `log 2` axis.

## Proof

Write

```text
P(Z,W)=sum_(i=0)^A q_i(W) Z^i
```

and choose a nonzero coefficient polynomial `q_i`, whose degree is at most
`B`.  The `B+1` rational integers

```text
2,2^2,...,2^(B+1)
```

are distinct, so `q_i` cannot vanish at all of them.  Hence for some
`1<=m<=B+1`, the polynomial `P(Z,2^m)` is nonzero.  Substitution by the
nonzero scalar `m` is injective, and therefore

```text
R_m(T)=P(mT,2^m)
```

is a nonzero integer polynomial.  It has degree at most `A`, and the elementary
coefficient estimate gives

```text
log H(R_m)
 <= N + log(B+1) + m B log 2 + A log m
 = O(N^1.2 log N).                           (1)
```

The sharpened Cijsouw--Feldman measure recorded by Waldschmidt says that, for
the fixed value `log 2`, every nonzero nonconstant integer polynomial `R` of
degree `D` and height `H` satisfies

```text
|R(log 2)|
 > exp(-C_2 D^2 (log H+D log D)/(1+log D)).  (2)
```

If `R_m` is constant, its nonzero integer value has absolute value at least
one.  Otherwise apply (2) with `D<=A` and (1).  The exponent is

```text
O(A^2 * (N^1.2 log N)/(log N))
 = O(N^3.6),
```

which proves `(Axis-LB)`.

Primary source: M. Waldschmidt, *Transcendence measures for exponentials and
logarithms*, J. Austral. Math. Soc. Ser. A 25 (1978), Corollary 3.7,
<https://doi.org/10.1017/S1446788700021431>.  That corollary records the
Cijsouw measure and derives it from a linear-form estimate.

## Exact-zero handling

No multiplicity theorem is needed for this baseline.  The `B+1` distinct
specializations eliminate the possibility that every `P(Z,2^m)` is the zero
polynomial, and transcendence of `log 2` then makes `R_m(log 2)` nonzero.
The selected point lies inside the existing Roy grid because `B+1<=N^0.7`.

## Budget verdict

The former D1-EAJLB target asked for an exponent strictly below `N^1.3`, but
that universal target is false by Waldschmidt's auxiliary construction.  The
unconditional axis argument remains correct and compatible with Roy-small
polynomials: its exponent `N^3.6` is much weaker.  It is now a regression
baseline for factors of the corrected determinant/intersection object, not a
route to contradict the Roy auxiliary family.

This is not a constants problem.  Even replacing (2) by a hypothetical bound
linear in `D` but retaining `D+log H(R_m)` would have exponent about `N^2.4`,
still too large.  To reach `N^1.3`, an argument must exploit the simultaneous
grid and jet structure instead of reducing to one arbitrary polynomial value
of one logarithm.

## Toolchain role

`Axis-LB` is a rigorous floor for the two-logarithm test and a useful
regression theorem for future constructions.  Any claimed anchored method
should:

1. reproduce this nonvanishing without assuming algebraic independence;
2. improve the exponent by using many grid points or jets collectively;
3. explain where the usual quadratic dependence on polynomial degree is
   removed or amortized;
4. retain separate additive and multiplicative degrees.

The branch is therefore retained as a verified baseline, not as a closing
route.
