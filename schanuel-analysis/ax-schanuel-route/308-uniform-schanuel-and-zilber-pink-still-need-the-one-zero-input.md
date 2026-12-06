# Uniform Schanuel and Zilber--Pink still need the one-zero input

## Status

- `LITERATURE AUDIT` analyzes D'Aquino--Eterovic, arXiv:2611.11404
  (November 2026), against the final common-zero cylinder.
- `THEOREM` records why integer multiples of the isolated zero cannot
  create the infinite zero set required by their argument.
- `BARRIER` separates multiplicative Zilber--Pink uniformity from the
  numerical Schanuel inequality that their theorem assumes.

## 1. What the new theorem proves

D'Aquino and Eterovic consider exponential polynomials with polynomial
coefficients over an exponential field.  Their Theorem 1.4 says, for the
complex exponential field and assuming Schanuel, that if two nonzero
exponential polynomials have infinitely many common zeros, then an
exponential polynomial has exactly their common zero set.

The proof combines:

```text
Schanuel predimension,
Skolem--Mahler--Lech,
weak/multiplicative Zilber--Pink,
a Mordell--Lang type decomposition,
factorization of exponential polynomials.
```

This extends earlier Shapiro-type results from exponential sums to
polynomial-coefficient exponential polynomials.  It is not an unconditional
one-common-zero theorem.

## 2. Their uniform Schanuel statement

The appendix defines a uniform Schanuel property.  For an algebraic
subvariety

```text
V subset G_a^n x G_m^n,       dim V<n,
```

all exponential-graph points of `V` should lie in finitely many rational
additive subspaces or in finitely many multiplicative torsion cosets of
codimension at least two.

They cite the implication

```text
numerical Schanuel + multiplicative Zilber--Pink
       => uniform Schanuel.                              (2.1)
```

They also show how multiplicative Zilber--Pink yields the
Skolem--Mahler--Lech ingredient used for infinite zero sets.

The direction (2.1) is important: Zilber--Pink supplies uniform exceptional
loci only after the numerical predimension inequality is assumed.  The
paper does not derive numerical Schanuel from Ax--Schanuel or from
Zilber--Pink.

## 3. Application to the cylinder would be circular

For the final cylinder take

```text
V=L_a x C subset G_a^m x G_m^m,
dim V=1+(m-2)=m-1<m.                                   (3.1)
```

The point

```text
(alpha a, exp(alpha a)) in V                            (3.2)
```

does not lie in a proper rational additive subspace because the `a_i` are
`Q`-linearly independent.  Minimality and Note 281 exclude the relevant
positive-dimensional torus cosets; the generic point of `C` is not in a
codimension-two torsion coset.

Therefore the uniform Schanuel conclusion would indeed exclude (3.2).
But invoking it through (2.1) assumes exactly the numerical Schanuel
inequality being proved.  Replacing the rational additive exceptions by
the `Qbar`-line `L_a` would not help: that coefficient strengthening is the
known equivalent form of the Schanuel obstruction.

## 4. Integer multiples do not create infinitely many zeros

Let the coprime constant-coefficient pair from Note 293 be

```text
f(z)=P(exp(a_1z),...,exp(a_mz)),
g(z)=Q(exp(a_1z),...,exp(a_mz)),
f(alpha)=g(alpha)=0.
```

Put `y=exp(alpha a)`.  For integers `n`,

```text
f(n alpha)=P(y_1^n,...,y_m^n).                          (4.1)
```

Let

```text
Z=V(P,Q) subset G_m^m.
```

Because `P,Q` are coprime, every irreducible component of `Z` has
dimension at most `m-2`.  On the other hand, every positive power map of
the torus is finite, so

```text
trdeg_Qbar Qbar(y^n)=trdeg_Qbar Qbar(y)=m-2.             (4.2)
```

If `y^n` belongs to `Z`, it must therefore be the generic point of a
top-dimensional irreducible component `D_n` of `Z`.  Since `y` is generic
in `C`, the same point is generic in `[n]C`; hence

```text
D_n=[n]C.                                                (4.3)
```

The fixed variety `Z` has only finitely many irreducible components.  If
infinitely many positive integers `n` gave common zeros, two distinct
integers would satisfy `[n]C=[n']C`.  The no-coincident-dilation theorem of
Note 179 excludes this for a minimal counterexample support.  Hence

```text
{n in Z : f(n alpha)=g(n alpha)=0}
```

is finite.  Geometrically, infinitely many powers `y^n` on a fixed proper
complete intersection would force repeated dilation images (and,
ultimately, a toric stabilizer).  This argument does not assume that the
coordinates of `y` are multiplicatively independent.  Skolem--Mahler--Lech
gives a compatible recurrence-theoretic description, but is not needed for
the finiteness conclusion here.

So the single common zero cannot be amplified into the infinite set needed
by the 2026 Shapiro theorem through power maps.

## 5. Relation to translation deformation

Note 307 creates a positive-dimensional analytic family by allowing a
two-dimensional translation parameter.  D'Aquino--Eterovic instead start
with infinitely many numerical zeros and use Zilber--Pink to organize them.
These are complementary but neither closes the gap:

```text
translation family -> positive-dimensional but expected, parameters vary;
integer multiples  -> fixed coefficients but only finitely many zeros;
one cylinder point -> arithmetic defect with no orbit to count.
```

The missing input remains a one-point height-one theorem for the evaluation
kernel, or an arithmetic specialization theorem that turns the identity
translation in Note 307 into a weakly special explanation.

## Sources

- Paola D'Aquino and Sebastian Eterovic, *Revisiting the conjectures of
  Shapiro and Schanuel*, arXiv:2611.11404 (2026), Theorem 1.4 and Appendix A.
- Skolem--Mahler--Lech for zero sets of linear recurrences.
- Laurent's Mordell--Lang theorem for algebraic tori.
- Notes 179, 293, and 307.
