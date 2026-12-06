# Note 1597. Witt and prismatic linearizations move but do not remove the primitive exponential obstruction

## 1. Verdict

There is an exact local obstruction behind the last target of Note 1595.  Over
\(\mathbb Q\),

\[
             T\longmapsto \exp(T)-1                         \tag{1.1}
\]

is the unique homomorphism \(\widehat{\mathbb G}_a\to
\widehat{\mathbb G}_m\) with tangent one.  There is no such homomorphism over
\(\mathbb Z_{(p)}\), or over any mixed-characteristic DVR with residue
characteristic \(p\), if the tangent is required to remain primitive.  The
short proof compares the two \(p\)-series after reduction:

\[
 [p]_{\widehat{\mathbb G}_a}(T)=0,
 \qquad
 [p]_{\widehat{\mathbb G}_m}(U)=U^p.                         \tag{1.2}
\]

This does **not** prove that every nonsplit extension is useless.  It proves
that an extension cannot have, simultaneously, an integral inclusion and
integral retraction recovering (1.1) with primitive tangent.  A genuinely
nonsplit object can avoid the composition, but then its failure to split is
exactly new arithmetic data whose comparison norm and global descent still
have to be controlled.

The standard Witt constructions do not supply that missing control.  Their
ghost maps linearize multiplication only after inverting integers.  The
ghost vector \((T,0,0,\ldots)\), which represents the ordinary exponential,
has first p-typical Witt coordinates

\[
              x_0=T,\qquad x_1=-{T^p\over p}.                \tag{1.3}
\]

Thus the inverse ghost map contains precisely the transition already found
in Notes 1591 and 1595.  Verschiebung can make this coordinate integral only
after multiplying the primitive direction by \(p\); the identity \(FV=p\)
records rather than removes that loss.  De Rham--Witt makes the logarithmic
differential integral, but does not provide an integral primitive.  Displays
and prismatic \(F\)-crystals faithfully retain the resulting lattice/slope
datum; they do not turn the forbidden formal-group map into an integral one.

## 2. The primitive formal-group no-go theorem

Let \(R\) be a mixed-characteristic DVR with uniformizer over \(p\), residue
field \(k\), and suppose that \(k[[T]]\) is reduced (in particular, \(k\) may
be any field).  Write a formal-group homomorphism as

\[
       f:\widehat{\mathbb G}_{a,R}\longrightarrow
       \widehat{\mathbb G}_{m,R},\qquad U=g(T)=f(T)-1.
\]

Compatibility with multiplication by \(p\), reduced modulo the maximal
ideal, gives

\[
 \bar g([p]_a(T))=[p]_m(\bar g(T)),
 \qquad 0=\bar g(T)^p.                                      \tag{2.1}
\]

Since \(k[[T]]\) is reduced, \(\bar g=0\).  Every coefficient of \(g\), and
in particular \(g'(0)\), therefore lies in the maximal ideal.  Hence:

**Primitive no-go theorem.**  No integral homomorphism from the additive to
the multiplicative formal group has unit tangent in residue characteristic
\(p\).

Over the fraction field of characteristic zero the functional equation and
the tangent \(c=g'(0)\) force

\[
                         1+g(T)=\exp(cT).                    \tag{2.2}
\]

The obstruction is not the absence of all integral homomorphisms.  For
example, \(\exp(pT)-1\) is integral over \(\mathbb Z_p\), but its tangent is
\(p\) and its reduction is zero.  This distinction is essential: the theorem
forbids a *primitive* standard-exponential direction, not every divided or
Frobenius-shifted exponential.

The same proof yields the precise extension consequence.  Suppose an
integral arithmetic extension \(\mathcal E\) comes with integral maps

\[
 \widehat{\mathbb G}_a\xrightarrow{i}\mathcal E
 \xrightarrow{r}\widehat{\mathbb G}_m                         \tag{2.3}
\]

whose generic-fibre composition is the standard exponential and whose
tangent composition is a unit.  Then \(r\circ i\) contradicts the theorem.
Consequently a candidate extension must lose at least one of: integral
inclusion, integral retraction, primitive tangent, or realization by an
actual formal-group morphism.  Calling the anchored line an ``integral
subquotient'' is therefore insufficient unless the maps and the primitive
tangent are exhibited.

## 3. The p-typical ghost inverse reproduces \(-T^p/p\)

For a p-typical Witt vector \(x=(x_0,x_1,\ldots)\), the first ghost
coordinates are

\[
 w_0=x_0,
 \qquad
 w_1=x_0^p+p x_1,
 \qquad
 w_2=x_0^{p^2}+p x_1^p+p^2x_2.                              \tag{3.1}
\]

The ordinary exponential \(\exp(Tt)\) has logarithmic ghost vector
\((T,0,0,\ldots)\).  Solving (3.1) gives

\[
 x_0=T,
 \qquad x_1=-{T^p\over p},
 \qquad
 x_2=-{T^{p^2}+p(-T^p/p)^p\over p^2}.                       \tag{3.2}
\]

Already \(x_1\) is nonintegral.  In the big Witt ring the same fact appears
from

\[
 w_n=\sum_{d\mid n}d\,x_d^{n/d}.                            \tag{3.3}
\]

putting \(w_1=T\) and \(w_n=0\) for \(n>1\) yields
\(x_p=-T^p/p\).  The ghost map is triangular, but its inverse divides by the
diagonal entries \(n\).  It is an isomorphism over \(\mathbb Q\), not an
integral escape from (2.1).

The Artin--Hasse factorization

\[
 \prod_{j\ge0}E_p(x_jt^{p^j})                                \tag{3.4}
\]

gives integral multiplicative coordinates when the \(x_j\) are integral.
Equation (3.2) says that the ordinary exponential is not such an integral
Witt point with primitive first ghost coordinate and zero higher ghosts.
Replacing the ghost vector by one in the image of Verschiebung, or applying
the exact theta identity, multiplies the first surviving tangent by \(p\).
On the covariant convention this is the familiar relation \(FV=p\); changing
conventions exchanges the order, not the factor \(p\).

## 4. De Rham--Witt controls the differential, not its anchored primitive

The integrality of the Artin--Hasse logarithmic derivative is exact:

\[
 d\log E_p(U)
   =\left(1+U^{p-1}+U^{p^2-1}+\cdots\right)dU.               \tag{4.1}
\]

This is the natural de Rham--Witt/Cartier object.  Recovering its primitive
requires

\[
 U+{U^p\over p}+{U^{p^2}\over p^2}+\cdots,                  \tag{4.2}
\]

so the anchored value coordinate again leaves the integral lattice.  The
distinction is categorical: logarithmic differentials forget multiplicative
constants, while the selected condition \(b=\exp(a)\), not merely
\(db=b\,da\), fixes exactly such a constant.  Thus de Rham--Witt explains why
the connection can be integral without solving the anchored primitive
problem.

## 5. What displays and prismatic F-crystals can and cannot imply

Displays are designed for p-divisible/formal p-divisible groups.  The
special-fibre additive formal group has \([p]=0\) and is not itself a
p-divisible group of finite height, whereas the multiplicative formal group
has height one.  Therefore one cannot invoke display classification as a
black-box integral equivalence directly between the two objects in (1.1).
One must first enlarge or replace the additive object, and that replacement
is part of the descent problem.

After such a replacement, a display or prismatic \(F\)-crystal can encode a
nonsplit lattice extension and can make its Frobenius structure canonical.
It does not erase the relative position of lattices.  If the rational
comparison recovers the primitive exponential direction, then either:

1. that direction is integrally split, in which case composition gives the
   forbidden map of Section 2; or
2. it is only a rational subquotient, in which case the denominator is an
   elementary divisor/extension index that must enter the local norm.

The second alternative is not a theorem of impossibility.  A nontrivial
extension may distribute the defect among infinitely many Witt levels, and
prismatic Frobenius may impose relations unavailable to a finite matrix.
But neither determinant cancellation nor slope-zero total degree suffices:
one needs a norm controlling every negative elementary divisor and an
integral boundary map selecting the anchored value.  In the standard Witt
model the first such divisor is already \(p^{-1}\) in degree \(p\), giving
the nonsummable local radius charge \(\log p/p\).

## 6. Exact boundary for the remaining candidate

The following claim is now rigorous:

> No Witt, de Rham--Witt, display, or prismatic construction can solve the
> anchor problem merely by providing an integral linearization whose
> inclusion and projection recover the standard exponential with unit
> tangent.  Such maps would compose to a prohibited integral formal-group
> homomorphism.  In the usual ghost linearization the missing integrality is
> explicitly \(-T^p/p\).

The following stronger claim is **not** proved and should not be used:

> Every nonsplit arithmetic or prismatic extension is impossible.

A surviving construction must instead provide all of the following:

1. a fixed global arithmetic object, rather than unrelated p-adic objects;
2. an anchor as an integral boundary/extension class, not an integrally
   split additive-to-multiplicative map;
3. a comparison estimate for every negative lattice slope whose
   degree-normalized sum over primes converges; and
4. an algebraic specialization mechanism retaining the selected standard
   complex exponential value.

The first Witt ghost step proves that the standard candidates do not meet
item 3.  An infinite-level nonsplit extension with a genuinely different
norm remains a logically open exception, but it would require a new
integral period theorem, not just the existing \(F/V\), Cartier, display, or
prismatic formalism.

The checker `tools/check-witt-prismatic-primitive-obstruction.py` verifies
the two p-series, the primitive-tangent contradiction, the p-typical and big
Witt ghost inversions, the Artin--Hasse derivative/primitive, and the
degree-normalized first slope.
