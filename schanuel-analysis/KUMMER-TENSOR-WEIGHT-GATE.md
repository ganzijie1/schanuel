# Kummer tensor powers and the weight-stability gate

## 1. Polynomial relations are linear relations in tensor powers

Put

```text
x = log 2,   y = log 3.
```

Let `M_2` and `M_3` be the Kummer 1-motives attached to the units `2` and
`3`. Their period matrices contain `x` and `y`, respectively. For every
`i,j >= 0`, the product `x^i y^j` is a matrix coefficient of

```text
M_2^(tensor i) tensor M_3^(tensor j).
```

Consequently, if `P(x,y)=0` has total degree at most `d`, it is a linear
relation among periods of the single finite direct sum

```text
T_d = direct_sum_(i+j<=d)
        M_2^(tensor i) tensor M_3^(tensor j).
```

This elementary linearization does not lose the degree. It also pinpoints
why the known period theorem for 1-motives does not settle the problem.

## 2. Why the Huber--Wustholz theorem stops at degree one

Huber and Wustholz determine all algebraic linear relations among periods of
1-motives. In particular, their theorem recovers the Baker-type linear
independence of

```text
1, log 2, log 3.
```

However, the category of Deligne 1-motives is not closed under tensor
products. A Kummer 1-motive has Tate weights `0` and `-2`; its tensor square
has a weight `-4` piece. That piece cannot occur in a 1-motive, whose Hodge
realization has weights only `0,-1,-2`.

Thus `T_1` is controlled by the 1-motive period theorem, while already
`T_2` is outside its scope. The first missing period includes
`(log 2)(log 3)`, whose irrationality is not presently known.

References:

- A. Huber and G. Wustholz, *Transcendence and linear relations of
  1-periods*: <https://arxiv.org/abs/1805.10104>.
- A. Huber, *Galois theory of periods*, especially the observation that
  `1-Mot` is not tensor closed:
  <https://home.mathematik.uni-freiburg.de/arithgeom/preprints/huber-galois.pdf>.

## 3. A degree-by-degree exact target

After fixing the nonzero Tate period, let

```text
V_d = span_Qbar { X^i Y^j : i+j <= d }
```

inside the formal Kummer period algebra. Multiplicative independence of `2`
and `3` makes `X,Y` independent formal Kummer coordinates. Hence the formal
space above has dimension

```text
dim V_d = (d+1)(d+2)/2.
```

Let

```text
per_d : V_d -> C,
X^i Y^j |-> x^i y^j.
```

Then:

```text
per_d is injective
  <=> there is no nonzero relation of degree <= d between x and y.
```

Therefore algebraic independence of `log 2,log 3` is equivalent to
injectivity of every `per_d`. This is strictly less than the full
Grothendieck--Andre period conjecture: only the polynomial-coordinate
subspaces of the two Kummer tensor powers are needed. It is nevertheless
beyond the linear 1-period theorem from `d=2` onward.

The 2026 description of the mixed-Tate motivic Lie coalgebra verifies the
formal dimension of `V_d`; it does not prove injectivity of `per_d`.

## 4. Homogeneous relations are already impossible

The quotient

```text
r = x/y = log 2 / log 3
```

is transcendental. If it were rational, multiplicative independence of `2`
and `3` would be contradicted. If it were algebraic irrational, then
Gelfond--Schneider applied to `3^r=2` would be contradicted.

Now let `H(X,Y)` be a nonzero homogeneous polynomial over `Qbar`. If
`H(x,y)=0`, then

```text
0 = H(x,y)/y^deg(H) = H(r,1),
```

which makes `r` algebraic. Therefore no nonzero homogeneous polynomial can
vanish at `(x,y)`.

Every hypothetical relation between `log 2` and `log 3` must consequently
mix at least two different total degrees. In motivic language, it must be an
unexpected numerical cancellation between different Tate weights.

## 5. A weaker exact equivalent of the two-logarithm test

Define the numerical relation ideal

```text
I = ker(Qbar[X,Y] -> C),
X |-> x,  Y |-> y.
```

Then the following are equivalent:

1. `x,y` are algebraically independent;
2. `I` is a graded ideal for total degree;
3. `I` is stable under simultaneous scaling `(X,Y) -> (tX,tY)`.

The implication `1 => 2 => 3` is immediate. For `3 => 2`, the characters
`t^k` separate the homogeneous components of every polynomial. If `I` is
stable, each homogeneous component of a relation lies in `I`. Section 4
then forces every component to vanish, so `I=0`.

This is substantially weaker than the independent-translation stability in
`KUMMER-MOTIVIC-COACTION-GAP.md`. To close `T2`, it is enough to prove that
the numerical Kummer period kernel respects the one-dimensional **weight
torus**. No independent unipotent translations are required.

The missing assertion remains a numerical period statement. The formal
motivic weight action grades `Qbar[X,Y]`, but it is not known to descend to
the image inside `C`; asserting that it does is exactly the stability of
`I` above.

## 6. Audit of the 2026 compact exponential-period theorem

A November 2026 preprint claims a polynomial Kontsevich--Zagier theorem for
compact exponential periods on the affine line of the form

```text
integral_Gamma r(u) exp(q(u)) du,
q,r in Qbar[u],
```

with algebraic compact boundary. Even accepting the claimed theorem, it
does not contain the Kummer periods here:

```text
log 2 = integral_[1,2] du/u,
log 3 = integral_[1,3] du/u.
```

The logarithmic differential `du/u` is rational, not polynomial. The
Frullani representation is noncompact and again has a `1/u` amplitude. This
exclusion is structural: allowing rational amplitudes with nontrivial
residues makes the Taylor data contain G-values/logarithms rather than the
algebraic coefficients needed for Beukers' E-function lifting theorem.

The preprint's tensor-separable corollary therefore handles products only
when every one-dimensional factor is already a compact polynomial-phase
E-period. It does not handle products of Kummer logarithms.

Reference (recent, AI-assisted and not used as an established theorem here):
C. Long and A.-A. Le Blanc, *A Polynomial Kontsevich--Zagier Theorem for
Compact Exponential Periods on the Affine Line*:
<https://hexagonmath.org/2611.00738v1>.

## 7. Narrowest new target

The smallest unresolved statement exposed by this audit is:

> **Kummer weight stability.** The kernel of numerical evaluation on the
> polynomial formal period algebra generated by the Kummer classes of `2`
> and `3` is stable under the motivic weight torus.

By Section 5 this statement is not merely sufficient; for this pair it is
equivalent to algebraic independence. It is a cleaner target than the full
period conjecture and a weaker target than full motivic coaction stability,
but it is not supplied by current 1-motive, E-function, Stokes, or
mixed-Tate structure theorems.
