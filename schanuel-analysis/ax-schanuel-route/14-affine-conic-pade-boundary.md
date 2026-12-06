# Affine-conic Hermite--Pade boundary at `log(2)log(3)`

## 1. Exact relevance

Put

```text
lambda_1(N)=log(1+1/N),
lambda_2(N)=log(1+2/N).
```

At `N=1` these are `log 2` and `log 3`. Krisman's 2026 preprint on
rational conics through two logarithms is therefore not merely analogous to
the test problem: its first excluded parameter is exactly the test problem.

The paper proves, modulo the stated use of Pituk's recurrence theorem,
irrationality of `lambda_1 lambda_2` for `N>=84` and for even `N>=52`.
It also proves absence of every rational conic relation for `N>=151`.
Some of the larger ranges have independent Lean certificates, but no human
expert refereeing is claimed. None of these ranges includes `N=1`.

## 2. The affine determinant it realizes

At `z=N+1` define

```text
f_1(t)=log(1+1/t),
f_2(t)=log(1-1/t),
L(t)=f_1(t)-f_2(t),
theta(t)=-f_2(t)L(t).
```

Then

```text
lambda_1=-f_2(z),
lambda_2=L(z),
lambda_1 lambda_2=theta(z).
```

Thus the four-term construction gives simultaneous rational linear forms in

```text
1, lambda_1, lambda_2, lambda_1 lambda_2.
```

The full conic construction gives forms in

```text
1, lambda_1, lambda_2,
lambda_1^2, lambda_1 lambda_2, lambda_2^2.
```

This is a concrete implementation of the affine-logarithm determinant sought
in `12-affine-logarithm-obstruction.md`. It retains the constant coordinate
instead of trying to disguise it as a logarithm, and it retains the symmetric
square instead of projecting to the Heisenberg commutator.

## 3. Why the construction works for large `N`

The two-level Rodrigues polynomial produces Hermite--Pade remainders with:

1. prescribed contact at infinity;
2. an explicit common denominator of exponential type;
3. a Poincare-type recurrence in the index;
4. a nonzero initial determinant;
5. small characteristic roots whose decay beats the denominator type.

For the six-term conic family the denominator exponent is `6`. At its first
certified point `z=152` the relevant margin is only about `-0.00105`; the
threshold is therefore a genuine arithmetic--analytic balance, not a formal
rank statement.

This explains why functional Ax--Schanuel, mixed-Hodge Ax--Schanuel, and the
integral Heisenberg return do not substitute for this construction: they do
not supply the strict numerical inequality between recurrence decay and
denominator growth.

## 4. Quantified failure at `N=1`

For a candidate with decay `a`, arithmetic cost `c`, and local divisibility
gain `g`, write

```text
varpi = a/(c-g).
```

The irrationality criterion needs `varpi>1`. The preprint reports a search
of roughly `1.1e5` two-level Rodrigues shapes, refined up to index `384`:

```text
standard four-term family:  varpi = 0.150
best searched shape:         varpi = 0.425
all known gains stacked:     varpi_eff approximately 0.57
speculative covering maps:   at most approximately 0.65
```

In the best searched shape, the decay, cost, and 2-adic gain are respectively
about `3.85`, `9.75`, and `0.695`. Even after stacking the known mechanisms,
the residual gap is at least a factor `1.75` in decay over cost, or about
`1.7` nats per index at cost `4`.

`BARRIER CONIC-TUNING.` Changing the multiplicities inside the tested
two-level Rodrigues class is not a plausible route to `N=1`. The numerical
screen is not an impossibility theorem, but its gap is too large to treat as
an optimization problem.

## 5. What kind of new input could cross the boundary

The comparison with `13-heisenberg-strictness-test.md` gives a sharper design
constraint. A successful construction must simultaneously retain

```text
constant coordinate  +  open Sym^2 coefficient  +  positive arithmetic gain.
```

Three mechanisms remain structurally compatible:

1. **Odd-prime point content.** At `N=1`, the evaluation point is `z=2`.
   A new 3-adic or genuinely mixed-prime divisibility lemma would reduce the
   cost without sacrificing the affine product coordinate. It must deliver
   a linear-in-index gain; bounded or `O(log n)` gains cannot close the gap.
2. **Cross-point or dilation packets.** Couple evaluations at several
   algebraic points, or at integer dilates of the logarithmic pair, so that
   the determinant sees more arithmetic congruences than a single-point
   recurrence. The extra rows must have sublinear clearing cost.
3. **Second-fiber evaluation filtration.** Encode the algebraic assumption
   `lambda_1 lambda_2 in Qbar` as a growing vanishing condition at a second
   fiber. Ordinary rank/monodromy invariants ignore subtraction of a
   constant, so the filtration must grow with the interpolation index.

The first mechanism can already be excluded for the standard four-term
Rodrigues family at the prime `3`.

## 6. A 3-adic no-go theorem for the standard family

Let

```text
V_1(t)=t(t-1)^2(t+1),  W(t)=t(t-1)(t+1),
S_n=partial^[2n](V_1^n),
Q_n=partial^[n](W^n S_n),
```

where `partial^[k]=(1/k!)(d/dt)^k`. These are the standard four-term
polynomials in the preprint.

`THEOREM STANDARD-3-UNIT.` For every `n>=0`,

```text
Q_n(2) is not congruent to 0 modulo 3.
```

Proof. Write `t=2+x`. Modulo `3`,

```text
W(2+x) = x(x^2-1),
V_1(2+x) = W(2+x)(1+x).
```

In the divided-power Leibniz expansion of `Q_n(2)`, the derivative order
falling on `W^n` is at most `n`. Since `W(2+x)^n` is divisible by `x^n`
modulo `3`, only the order-`n` boundary term survives. Consequently

```text
Q_n(2) = [x^n](1-x)^n(1+x)^(2n)  (mod 3).
```

Write `n` in base `3`. The freshman's-dream factorization reduces this
coefficient to a two-carry automaton. For input digits `0,1,2`, its matrices
over `F_3` are

```text
M_0 = [[1,0],[0,0]],
M_1 = [[1,0],[1,2]],
M_2 = [[2,2],[2,2]].
```

Starting at `(1,0)`, the complete reachable set is

```text
{(1,0), (2,0), (1,1), (2,2)}.
```

Every state has nonzero first coordinate, which is the required central
coefficient. This proves the theorem.

`COROLLARY STANDARD-3-NOGO.` The common 3-adic point content of the
standard integral linear form at `z=2` is at most the 3-part already inserted
by the common denominator, hence `O(log n)`. It cannot supply a positive
linear-in-`n` gain. Thus a 3-adic rescue must change the forms or the packet;
it cannot be a sharper valuation estimate for the existing `Q_n`.

The coordinate change mentioned in the preprint does not evade this
obstruction. It represents

```text
log 2 log 3 = (f_1-f_2)(f_1-2f_2) at z=3
```

and therefore uses the full six-term conic family. In that family
`V=W^(2n)`. Since `W(3+x)=x(x^2-1)` modulo `3`, the same boundary-term
argument is even simpler and gives

```text
Q_n(3) = (-1)^n  (mod 3).
```

Thus the standard full-conic family at the transformed point also has no
linear 3-adic point-content gain.

The exact polynomial check and finite-state closure are reproduced by

```text
python ax-schanuel-route/tools/check-affine-conic-3adic.py
```

`TARGET SYM2-AFFINE-GAIN.` Construct integral linear forms in

```text
1, log 2, log 3, log 2 log 3
```

with a nonzero determinant and a proved asymptotic gain that raises
`varpi` above `1`. The gain must survive all common-denominator, evaluation,
and determinant-height costs.

This target is strictly weaker than Schanuel but is now the best local test of
the missing arithmetic-specialization theorem: it contains exactly the
affine constant and symmetric product that the homogeneous-logarithm and
Heisenberg routes respectively lose.

## 7. Consequence for the broader route

The conic construction validates the architecture of
`AFF-LOG-DET`: affine quadratic logarithmic relations can be attacked by an
explicit finite-rank Hermite--Pade determinant. Its failure at `N=1` also
locates the missing theorem precisely. The current obstruction is not a
lack of geometric monodromy or a lack of nonzero determinants; it is the
lack of a strict arithmetic gain at a small evaluation point.

Accordingly, modular forms or symplectic geometry are useful here only if
they produce such a gain (for example, a congruence, a unit-root splitting,
or a second-fiber height term). A new period interpretation without a
linear-in-index gain does not advance the `N=1` boundary.

## 8. Source status

Primary source: Shawn Krisman, *The product `log(1+1/N)log(1+2/N)` and
rational conics through two logarithms*, Hexagon 2611.00807v1 (2026),
<https://hexagonmath.org/pdf/2611.00807v1>.

The paper is computer-assisted and substantially AI-derived. Several
certificate chains are exact and selected theorems are Lean-checked, but the
author explicitly states that no human expert has read the proofs. All
claims from it should therefore remain labelled as preprint results until
independently audited.