# Roy--Waldschmidt low-rank lifts and the affine obstruction

## 1. The approximation exponent behind the quadratic theorem

Roy and Waldschmidt's 1997 simultaneous-approximation theorem starts with a
`d_1 x ell_1` matrix `M` whose entries are logarithms of algebraic numbers.
Let

```text
r = rank_C M,
kappa = 1/d_1 + 1/ell_1.
```

Subject to their rational quotient-dimension condition, Theorem 10.1 gives an
approximation measure whose leading degree exponent is

```text
D^(1+r kappa).
```

Their algebraic-independence criterion needs an exponent strictly below `2`,
or the boundary exponent `2` with the logarithmic saving retained in the
theorem.  Thus the useful rank condition is

```text
r(1/d_1+1/ell_1) <= 1.                    (RW-rank budget)
```

For a square `N x N` lift this is `rank M <= N/2`.

Reference: D. Roy and M. Waldschmidt, *Diophantine approximation and
algebraic independence of logarithms*, The Ramanujan Journal 1 (1997),
379--430, especially Theorem 10.1 and Corollary 10.2.

## 2. Why homogeneous quadratics close

For a homogeneous quadratic relation `Q(lambda)=0`, Roy--Waldschmidt use a
Clifford-type linear matrix `theta(lambda)` satisfying

```text
theta(lambda)^2 = Q(lambda)^2 I.
```

At a zero of `Q`, the matrix has rank at most half its size.  Their additional
lemma shows that a failure of the rational quotient-dimension condition would
put `lambda` in a rational linear subspace contained in the quadric.  Once
that degeneracy is excluded, the rank budget is exactly at the useful
boundary.  This yields their Theorem 2.8.

The mechanism is stronger than a generic determinantal representation.  If a
relation is represented only by

```text
det L(lambda)=0,
```

then a generic point of the hypersurface has `rank L=N-1`, giving
`r kappa` close to `2`, and hence a degree exponent close to `3`, not `2`.

## 3. The higher-degree rank barrier

A hypothetical generalized Clifford linearization

```text
Theta(lambda)^d=P(lambda) I
```

would give `Theta(lambda)^d=0` on `P=0`.  Nilpotence of order `d` alone only
implies

```text
rank Theta <= (d-1)N/d.
```

For a square lift, the corresponding Roy--Waldschmidt exponent is at best

```text
1 + 2(d-1)/d = 3-2/d,
```

which is greater than `2` for every `d>2`.  Therefore merely replacing a
quadratic Clifford algebra by a degree-`d` nilpotent linearization cannot
prove algebraic independence.  One needs a linear lift with a uniform
half-rank phenomenon, not just a degree-dependent nilpotence bound.

This is the matrix analogue of the symbolic-power and Hadamard degree
barriers found elsewhere in this project.

## 4. Why this does not already settle `log(2),log(3)`

Any homogeneous polynomial relation between two nonzero logarithms of
multiplicatively independent algebraic numbers would make their quotient
algebraic.  Gel'fond--Schneider excludes this.  Hence a hypothetical relation

```text
P(log(2),log(3))=0
```

must be nonhomogeneous.

Homogenization introduces the point

```text
(1,log(2),log(3)).
```

The first coordinate is not a logarithm of an algebraic number: `exp(1)=e`
is transcendental.  It therefore cannot be inserted into the logarithm matrix
of Theorem 10.1.  Treating `1` as an additive coordinate in the more general
group `Ga x Gm^2` does not give the same argument.  The additive factor
contains the algebraic coordinate outright, and a proper algebraic subgroup
can absorb that direction; this is exactly the rational expansion defect that
the pure logarithm theorem forbids.

Thus the open problem `log(2)log(3) notin Q` can be viewed as the first affine
case missing from the Roy--Waldschmidt half-rank mechanism.

The obstruction is already visible in the smallest possible matrix.  Under
the hypothetical relation

```text
log(2) log(3)=c,  c in Q,
```

the matrix

```text
M_c = [ log(2)   c      ]
      [ 1        log(3) ]
```

has determinant zero and rank one.  It exactly meets the square half-rank
budget: `N=2`, `r=1`, and `r(1/N+1/N)=1`.  No larger linearization is needed.
The sole failure is arithmetic: two entries are algebraic constants rather
than logarithms of algebraic numbers.  Exponentiating them introduces `e` and
`e^c`, so the matrix no longer maps to an algebraic point of a torus, which is
the input used by Theorem 10.1.

Any proposed affine extension should therefore be tested first on `M_c`.  If
it cannot retain the boundary `D^2` approximation exponent for this matrix,
it cannot prove even the irrationality of `log(2)log(3)`.

## 5. A finite new target

Define an **affine logarithmic half-rank lift** for a polynomial
`P in Q[X_1,...,X_n]` to be a rational linear matrix construction at

```text
(1,lambda_1,...,lambda_n)
```

which has all three properties:

1. `P(lambda)=0` forces rank at most half the matrix size;
2. every rational quotient-dimension defect forces a rational linear relation
   among `1,lambda_1,...,lambda_n`;
3. the additive coordinate contributes no extra `D`-exponent in the explicit
   algebraic-subgroup estimate.

For a quadratic relation among `log(2),log(3)`, such a lift would combine with
Baker's linear independence of `1,log(2),log(3)` over algebraic numbers and
the Roy--Waldschmidt approximation criterion to give a contradiction.  It
would in particular prove `log(2)log(3)` irrational.

Property 3 is the unresolved one.  The existing `Ga x Gm^2` subgroup theorem
does not supply it automatically.  This target is nevertheless sharper than
an unrestricted Khovanskii separation lemma: it specifies the exact rank
threshold and the exact affine coordinate responsible for failure.

In fact, the obstruction is structural inside the split commutative linear
group category.  Over characteristic zero, there are no nontrivial algebraic
homomorphisms between `Ga` and a torus.  A connected algebraic subgroup of
`Ga x Gm^n` therefore separates into an additive vector subgroup and a
subtorus (after the harmless base-field descent).  Once a subgroup has a
nonzero projection to the one-dimensional additive factor, that projection
is all of `Ga`; it can absorb the homogenizing coordinate `1` without imposing
any coupled relation on the logarithmic coordinates.

Consequently Property 3 cannot be obtained merely by a sharper choice of
parameters in the existing split-group theorem.  A viable affine lift must
leave this category, for example by using a genuinely coupled connection,
period extension, or D-module whose horizontal sections mix the constant and
logarithmic coordinates.  Invoking a generalized period conjecture would only
rename the Schanuel-strength input; an unconditional quantitative theorem is
still required.

## 6. Relation to the full Schanuel route

For an essential dimension-two counterexample, the algebraic locus is a
curve and its defining relation is generally affine.  A uniform affine
half-rank lift for every irreducible plane curve would give the simultaneous
approximation measure needed to contradict transcendence degree one.  The
current evidence shows why the obvious constructions fail:

```text
generic determinant: rank ratio -> 1;
degree-d nilpotence: rank ratio <= (d-1)/d;
required ratio:      rank ratio <= 1/2.
```

The remaining algebraic question is therefore whether the Khovanskii
certificate supplies additional linear structure capable of forcing the
uniform half-rank bound.  Without that extra structure, a general affine
hypersurface should not be expected to admit such a lift.
